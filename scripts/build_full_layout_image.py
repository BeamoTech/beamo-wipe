#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the full-layout USB image from the verified system image (Notion Ref 185, D185-1).

Partition 1 is the system image's FAT32 partition, byte for byte. Behind it
come two empty ext4 file systems: the journey-state area and the OS cache.
The image ends at 14 000 MiB. Regular files only: no device, loop or mount.

    build_full_layout_image.py SYSTEM.img OUTPUT.img

Writes OUTPUT.img, OUTPUT.img.sha256 and OUTPUT.img.json, and refuses to
overwrite anything. Every byte region is read back before success.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Optional, Sequence

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from beamo_wipe import usb_layout as L  # noqa: E402

CHUNK = L.MIB
# Fixed identities so a rebuild of the same system image is reproducible.
STATE_UUID = "b5a0e1d4-5a7e-4b1e-9e0a-000000000002"
CACHE_UUID = "b5a0e1d4-ca5e-4b1e-9e0a-000000000003"
FAKE_TIME = "1735689600"  # 2025-01-01T00:00:00Z
EXT4_FEATURES = (
    "none,has_journal,ext_attr,resize_inode,dir_index,filetype,extent,flex_bg,"
    "sparse_super,large_file,huge_file,dir_nlink,extra_isize,64bit,metadata_csum"
)
LAYOUT_TEXT = (
    "MBR: active FAT32 system partition 1 at sector 2048; ext4 BEAMO_STATE partition 2; "
    "ext4 BEAMO_CACHE partition 3; ends at 14000 MiB"
)


class BuildError(SystemExit):
    pass


def _sha256(path: Path, start: int = 0, length: Optional[int] = None) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        stream.seek(start)
        remaining = length
        while remaining is None or remaining > 0:
            size = CHUNK if remaining is None else min(CHUNK, remaining)
            chunk = stream.read(size)
            if not chunk:
                break
            digest.update(chunk)
            if remaining is not None:
                remaining -= len(chunk)
        if remaining not in (None, 0):
            raise BuildError("Image region is shorter than expected")
    return digest.hexdigest()


def _entry(mbr: bytes, index: int) -> tuple[int, int, int, int]:
    """(status, type, start sector, sector count) of MBR entry 1..4."""
    offset = 446 + 16 * (index - 1)
    status, partition_type = mbr[offset], mbr[offset + 4]
    start, sectors = struct.unpack_from("<II", mbr, offset + 8)
    return status, partition_type, start, sectors


def _pack_entry(status: int, partition_type: int, start: int, size: int) -> bytes:
    return struct.pack(
        "<B3sB3sII", status, b"\xfe\xff\xff", partition_type, b"\xfe\xff\xff",
        start // L.SECTOR, size // L.SECTOR,
    )


def check_system_image(system: Path, *, system_image_bytes: int = L.SYSTEM_IMAGE_BYTES) -> bytes:
    """The system image must be exactly the builder's one-partition layout."""
    info = system.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size != system_image_bytes:
        raise BuildError("System image is not a regular file of the expected size")
    with system.open("rb") as stream:
        mbr = stream.read(512)
    if len(mbr) != 512 or mbr[510:512] != b"\x55\xaa":
        raise BuildError("System image has no MBR signature")
    if struct.unpack_from("<I", mbr, 440)[0] == 0:
        raise BuildError("System image has no disk signature")
    expected = (0x80, L.TYPE_FAT32_LBA, L.SYSTEM_START // L.SECTOR,
                (system_image_bytes - L.SYSTEM_START) // L.SECTOR)
    if _entry(mbr, 1) != expected or any(mbr[462:510]):
        raise BuildError("System image MBR is not the one-partition system layout")
    return mbr


def make_ext4(path: Path, *, size: int, label: str, uuid: str, largefile: bool) -> None:
    with path.open("xb") as stream:
        stream.truncate(size)
    command = [
        "mkfs.ext4", "-q", "-F", "-b", "4096", "-I", "256", "-m", "0",
        "-L", label, "-U", uuid, "-O", EXT4_FEATURES,
        "-E", f"lazy_itable_init=0,lazy_journal_init=0,root_owner=0:0,hash_seed={uuid}",
    ]
    if largefile:
        command += ["-i", str(4 * L.MIB)]
    command.append(str(path))
    env = dict(os.environ, MKE2FS_CONFIG="/dev/null", E2FSPROGS_FAKE_TIME=FAKE_TIME)
    subprocess.run(command, check=True, env=env, stdout=subprocess.DEVNULL)  # noqa: S603
    # Journal file data by default (usb-16gb-layout.md §5.3).
    subprocess.run(["tune2fs", "-o", "journal_data", str(path)],  # noqa: S603, S607
                   check=True, env=env, stdout=subprocess.DEVNULL)
    result = subprocess.run(["e2fsck", "-f", "-n", str(path)],  # noqa: S603, S607
                            env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if result.returncode != 0:
        raise BuildError(f"Fresh {label} file system did not check clean")


def _copy_sparse(source: Path, dest, offset: int) -> None:
    """Copy at an offset, leaving all-zero chunks as holes in the sparse output."""
    zero = bytes(CHUNK)
    with source.open("rb") as stream:
        position = offset
        while chunk := stream.read(CHUNK):
            if chunk != zero[: len(chunk)]:
                dest.seek(position)
                dest.write(chunk)
            position += len(chunk)


def _private_copy(source: Path, dest: Path) -> None:
    """Read the input once into a private file that no other build can replace.

    Every later check, copy and hash uses this copy, so the image and its
    receipt always describe the same bytes.
    """
    fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    with os.fdopen(fd, "rb") as stream, dest.open("xb") as out:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise BuildError("System image is not a regular file of the expected size")
        zero = bytes(CHUNK)
        position = 0
        while chunk := stream.read(CHUNK):
            if chunk != zero[: len(chunk)]:
                out.seek(position)
                out.write(chunk)
            position += len(chunk)
        out.truncate(position)
        out.flush()
        os.fsync(out.fileno())


def build(
    system: Path,
    output: Path,
    *,
    layout: Sequence[L.PartitionSpec] = L.FULL_LAYOUT,
    layout_end: int = L.LAYOUT_END,
    system_image_bytes: int = L.SYSTEM_IMAGE_BYTES,
    system_json: Optional[Path] = None,
) -> dict:
    system_spec, state_spec, cache_spec = layout
    if (system_spec.start + system_spec.size != system_image_bytes
            or state_spec.start != system_image_bytes
            or cache_spec.start != state_spec.start + state_spec.size
            or cache_spec.start + cache_spec.size != layout_end):
        raise BuildError("Layout constants are inconsistent")
    for path in (output, Path(f"{output}.sha256"), Path(f"{output}.json")):
        if os.path.lexists(path):
            raise BuildError("Output paths must not exist")
    check_system_image(system, system_image_bytes=system_image_bytes)

    # Stage on the output file system: a cross-device move would copy every
    # hole of the 14 000 MiB sparse image as real bytes.
    with tempfile.TemporaryDirectory(prefix=".beamo-full-layout.", dir=output.parent) as tmp:
        work = Path(tmp)
        private = work / "system.img"
        _private_copy(system, private)
        system_mbr = check_system_image(private, system_image_bytes=system_image_bytes)
        system_sha = _sha256(private)
        system_receipt = {}
        if system_json is not None:
            system_receipt = json.loads(system_json.read_bytes())
            if system_receipt.get("sha256") != system_sha or system_receipt.get("schema_version") != 2:
                raise BuildError("System image receipt does not match the system image")
        state = work / "state.ext4"
        cache = work / "cache.ext4"
        make_ext4(state, size=state_spec.size, label=state_spec.label, uuid=STATE_UUID, largefile=False)
        make_ext4(cache, size=cache_spec.size, label=cache_spec.label, uuid=CACHE_UUID, largefile=True)
        state_sha, cache_sha = _sha256(state), _sha256(cache)

        staged = work / "full.img"
        mbr = bytearray(system_mbr)
        mbr[462:478] = _pack_entry(0x00, L.TYPE_LINUX, state_spec.start, state_spec.size)
        mbr[478:494] = _pack_entry(0x00, L.TYPE_LINUX, cache_spec.start, cache_spec.size)
        with staged.open("xb") as image:
            image.truncate(layout_end)
            _copy_sparse(private, image, 0)
            _copy_sparse(state, image, state_spec.start)
            _copy_sparse(cache, image, cache_spec.start)
            image.seek(0)
            image.write(bytes(mbr))
            image.flush()
            os.fsync(image.fileno())

        # Read back every region before anything is published.
        with staged.open("rb") as stream:
            final_mbr = stream.read(512)
        if staged.stat().st_size != layout_end:
            raise BuildError("Full-layout image size readback mismatch")
        if final_mbr[:446] != system_mbr[:446] or final_mbr[494:] != system_mbr[494:]:
            raise BuildError("Boot code, disk signature or MBR tail changed")
        expected_entries = {
            1: (0x80, system_spec.mbr_type, system_spec.start // L.SECTOR, system_spec.size // L.SECTOR),
            2: (0x00, state_spec.mbr_type, state_spec.start // L.SECTOR, state_spec.size // L.SECTOR),
            3: (0x00, cache_spec.mbr_type, cache_spec.start // L.SECTOR, cache_spec.size // L.SECTOR),
        }
        for index, expected in expected_entries.items():
            if _entry(final_mbr, index) != expected:
                raise BuildError(f"MBR entry {index} readback mismatch")
        if any(final_mbr[494:510]):
            raise BuildError("MBR entry 4 must stay empty")
        if _sha256(staged, 512, system_image_bytes - 512) != _sha256(private, 512, system_image_bytes - 512):
            raise BuildError("System partition bytes changed")
        if _sha256(staged, state_spec.start, state_spec.size) != state_sha:
            raise BuildError("State area readback mismatch")
        if _sha256(staged, cache_spec.start, cache_spec.size) != cache_sha:
            raise BuildError("Cache area readback mismatch")

        full_sha = _sha256(staged)
        receipt = {
            "schema_version": 3,
            "image": output.name,
            "sha256": full_sha,
            "size": layout_end,
            "layout": LAYOUT_TEXT,
            "partitions": [
                {"number": spec.number, "label": spec.label, "mbr_type": f"0x{spec.mbr_type:02x}",
                 "start": spec.start, "bytes": spec.size, "filesystem": spec.fstype,
                 "sha256": sha}
                for spec, sha in ((system_spec, None), (state_spec, state_sha), (cache_spec, cache_sha))
            ],
            "system_image": system.name,
            "system_image_sha256": system_sha,
        }
        for key in ("iso", "iso_sha256", "files"):
            if key in system_receipt:
                receipt[key] = system_receipt[key]
        del receipt["partitions"][0]["sha256"]
        staged_sha = work / "full.img.sha256"
        staged_sha.write_text(f"{full_sha}  {output.name}\n", encoding="ascii")
        staged_json = work / "full.img.json"
        staged_json.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        # os.link refuses any existing destination, so nothing is overwritten.
        published = []
        try:
            for source, dest in ((staged, output), (staged_sha, Path(f"{output}.sha256")),
                                 (staged_json, Path(f"{output}.json"))):
                os.link(source, dest, follow_symlinks=False)
                published.append((source, dest))
        except OSError as exc:
            for source, dest in published:
                if os.path.samefile(source, dest):
                    os.unlink(dest)
            raise BuildError("Output path appeared during the build") from exc
    return receipt


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2:
        print("usage: build_full_layout_image.py SYSTEM.img OUTPUT.img", file=sys.stderr)
        return 2
    system, output = map(Path, args)
    receipt = build(system, output, system_json=Path(f"{system}.json"))
    print(f"Built full-layout USB image: {output} ({receipt['sha256']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
