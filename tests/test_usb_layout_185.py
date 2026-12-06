# SPDX-License-Identifier: GPL-3.0-or-later
"""Notion Ref 185: the full-layout USB image and its reserved areas (D185-1..4, L3)."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import re
import shutil
import struct
import subprocess
from pathlib import Path

import pytest

from beamo_wipe import usb_layout as L
from beamo_wipe.diagnostics import SERIAL_MARKER_RE
from beamo_wipe.discover import discover

ROOT = Path(__file__).resolve().parents[1]
SIG = "a1b2c3d4"


STARTS = {spec.number: spec.start for spec in L.FULL_LAYOUT}


def part(number: int, *, label: str, fstype: str, mbr_type: str, size: int, sig: str = SIG,
         name: str = "sda") -> dict:
    return {
        "name": f"{name}{number}", "path": f"/dev/{name}{number}", "type": "part",
        "label": label, "fstype": fstype, "parttype": mbr_type, "size": size,
        "partuuid": f"{sig}-{number:02d}", "start": STARTS.get(number, 0) // L.SECTOR,
    }


def system_part(**kw) -> dict:
    return part(1, label=L.SYSTEM_LABEL, fstype="vfat", mbr_type="0x0c", size=L.SYSTEM_BYTES, **kw)


def state_part(**kw) -> dict:
    return part(2, label=L.STATE_LABEL, fstype="ext4", mbr_type="0x83", size=L.STATE_BYTES, **kw)


def cache_part(**kw) -> dict:
    return part(3, label=L.CACHE_LABEL, fstype="ext4", mbr_type="0x83", size=L.CACHE_BYTES, **kw)


def boot_disk(children: list[dict]) -> dict:
    return {
        "name": "sda", "path": "/dev/sda", "size": 16_000_000_000, "type": "disk",
        "tran": "usb", "rota": True, "model": "Beamo Wipe", "serial": "BEAMOUSB001",
        "children": children,
    }


def internal_disk(children: list[dict] | None = None) -> dict:
    node = {
        "name": "nvme0n1", "path": "/dev/nvme0n1", "size": 512_000_000_000, "type": "disk",
        "tran": "nvme", "rota": False, "model": "Internal SSD", "serial": "NVME001",
    }
    if children:
        node["children"] = children
    return node


def full_layout() -> list[dict]:
    return [system_part(), state_part(), cache_part()]


# --- layout constants ---------------------------------------------------------


def test_layout_matches_the_record():
    assert L.SYSTEM_IMAGE_BYTES == 2 * 1024**3
    assert (L.STATE.start, L.STATE.size) == (2048 * L.MIB, 256 * L.MIB)
    assert (L.CACHE.start, L.CACHE.size) == (2304 * L.MIB, 11696 * L.MIB)
    assert L.CACHE.start + L.CACHE.size == L.LAYOUT_END == 14000 * L.MIB
    for spec in L.FULL_LAYOUT:
        assert spec.start % L.MIB == 0 and spec.size % L.MIB == 0
    # The smallest common "16 GB" stick still holds the layout (D185-2).
    assert L.LAYOUT_END < 14_800 * L.MIB


def test_markers_fit_the_serial_marker_rule():
    for marker in L.MARKERS.values():
        assert SERIAL_MARKER_RE.fullmatch(marker)


# --- resolver ------------------------------------------------------------------


def test_full_layout_resolves_to_the_boot_disk_partitions():
    areas = L.resolve([boot_disk(full_layout()), internal_disk()], "/dev/sda")
    assert areas == L.Areas(L.LAYOUT_FULL, state="/dev/sda2", cache="/dev/sda3", signature=SIG)
    assert L.table_signature([boot_disk(full_layout())], "/dev/sda") == SIG
    assert L.table_signature([boot_disk(full_layout())], "/dev/sdz") is None
    assert areas.usable


def test_system_only_stick_is_recognised_and_unusable_for_areas():
    areas = L.resolve([boot_disk([system_part()])], "/dev/sda")
    assert areas.layout == L.LAYOUT_SYSTEM_ONLY and not areas.usable


def test_areas_are_never_found_by_label_on_another_disk():
    lookalike = [
        part(1, label=L.STATE_LABEL, fstype="ext4", mbr_type="0x83", size=L.STATE_BYTES,
             sig="deadbeef", name="nvme0n1p"),
        part(2, label=L.CACHE_LABEL, fstype="ext4", mbr_type="0x83", size=L.CACHE_BYTES,
             sig="deadbeef", name="nvme0n1p"),
    ]
    areas = L.resolve([boot_disk([system_part()]), internal_disk(lookalike)], "/dev/sda")
    assert areas.layout == L.LAYOUT_SYSTEM_ONLY and areas.state is None and areas.cache is None
    assert L.resolve([boot_disk([system_part()]), internal_disk(lookalike)], "/dev/nvme0n1").layout == (
        L.LAYOUT_UNKNOWN)


@pytest.mark.parametrize("boot_path", [None, "", "/dev/sdz"])
def test_unknown_boot_disk_means_no_areas(boot_path):
    areas = L.resolve([boot_disk(full_layout())], boot_path)
    assert areas.layout == L.LAYOUT_UNKNOWN and not areas.usable


@pytest.mark.parametrize(
    ("mutate", "layout", "reason"),
    [
        (lambda c: c[1].update(fstype="ntfs"), L.LAYOUT_DAMAGED, L.REASON_STATE),
        (lambda c: c[2].update(fstype=""), L.LAYOUT_DAMAGED, L.REASON_CACHE),
        (lambda c: c[1].update(label="NEW VOLUME"), L.LAYOUT_DAMAGED, L.REASON_STATE),
        (lambda c: c[2].update(size=L.CACHE_BYTES - L.MIB), L.LAYOUT_UNKNOWN, L.REASON_CACHE),
        (lambda c: c[1].update(parttype="0x07"), L.LAYOUT_UNKNOWN, L.REASON_STATE),
        # Not provably this disk's own partition: never "damaged" (D185-4 repair).
        (lambda c: c[1].update(partuuid="ffffffff-02"), L.LAYOUT_UNKNOWN, L.REASON_STATE),
        (lambda c: c[2].update(partuuid="ffffffff-03"), L.LAYOUT_UNKNOWN, L.REASON_CACHE),
        (lambda c: c[1].update(type="disk"), L.LAYOUT_UNKNOWN, L.REASON_STATE),
        (lambda c: c[2].update(type=""), L.LAYOUT_UNKNOWN, L.REASON_CACHE),
        # Damaged in one area, foreign in the other: still unknown as a whole.
        (lambda c: (c[1].update(fstype=""), c[2].update(partuuid="ffffffff-03")), L.LAYOUT_UNKNOWN, L.REASON_CACHE),
        # Moved with its contents, size and entry number intact: not ours.
        (lambda c: c[2].update(start=c[2]["start"] + 2048), L.LAYOUT_UNKNOWN, L.REASON_CACHE),
        (lambda c: c[1].update(start=None), L.LAYOUT_UNKNOWN, L.REASON_STATE),
    ],
)
def test_changed_areas_are_not_usable(mutate, layout, reason):
    children = full_layout()
    mutate(children)
    areas = L.resolve([boot_disk(children)], "/dev/sda")
    assert areas.layout == layout and reason in areas.reasons and not areas.usable


@pytest.mark.parametrize(
    "children",
    [
        [system_part(), state_part()],
        [system_part(), state_part(), cache_part(), part(4, label="X", fstype="ext4", mbr_type="0x83", size=1)],
        [state_part(), cache_part()],
        [system_part(), state_part(), state_part()],
        [dict(system_part(), partuuid="not-a-partuuid")],
        [dict(system_part(), parttype="c12a7328-f81f-11d2-ba4b-00a0c93ec93b")],
        [dict(system_part(), size=L.SYSTEM_BYTES + L.MIB)],
        [dict(system_part(), start=4096), state_part(), cache_part()],
        # The system partition is checked as fully as the areas.
        [dict(system_part(), label="EVIL"), state_part(), cache_part()],
        [dict(system_part(), label="EVIL")],
        [dict(system_part(), type="disk"), state_part(), cache_part()],
        [dict(system_part(), fstype="exfat")],
    ],
)
def test_unexpected_partition_sets_are_unknown(children):
    assert L.resolve([boot_disk(children)], "/dev/sda").layout == L.LAYOUT_UNKNOWN


def test_starts_come_from_lsblk_or_read_only_sysfs(tmp_path):
    (tmp_path / "sda3").mkdir()
    (tmp_path / "sda3" / "start").write_text(f"{L.CACHE_START // L.SECTOR}\n", encoding="ascii")
    (tmp_path / "sda2").mkdir()
    (tmp_path / "sda2" / "start").write_text("junk\n", encoding="ascii")
    assert L.sysfs_start({"start": "4096"}, sys_block=tmp_path) == 4096 * L.SECTOR
    assert L.sysfs_start({"name": "sda3"}, sys_block=tmp_path) == L.CACHE_START
    for node in ({"name": "sda2"}, {"name": "sda9"}, {"name": "../sda3"}, {"name": ""}, {"start": True}):
        assert L.sysfs_start(node, sys_block=tmp_path) is None, node
    children = full_layout()
    del children[2]["start"]
    starts = {"sda3": L.CACHE_START + L.MIB}
    moved = L.resolve([boot_disk(children)], "/dev/sda",
                      start_of=lambda n: L.sysfs_start(n) if "start" in n else starts[n["name"]])
    assert moved.layout == L.LAYOUT_UNKNOWN and L.REASON_CACHE in moved.reasons


def test_resolver_never_mutates_discovery_data():
    devices = [boot_disk(full_layout()), internal_disk()]
    before = copy.deepcopy(devices)
    L.resolve(devices, "/dev/sda")
    assert devices == before


def test_module_never_mounts_or_writes():
    source = (ROOT / "src/beamo_wipe/usb_layout.py").read_text(encoding="utf-8")
    for forbidden in ("subprocess", "os.open", "mount(", "mkfs", "write_bytes", "write_text", "O_WRONLY"):
        assert forbidden not in source, forbidden


# --- discovery with a full-layout boot stick (usb-16gb-layout.md §5.2) ----------


def payload(devices: list[dict]) -> dict:
    return {"blockdevices": devices}


def test_three_partition_boot_stick_stays_one_hidden_disk():
    result = discover(
        lsblk_payload=payload([boot_disk(full_layout()), internal_disk()]),
        boot_path="/dev/sda",
        mount_sources=[],
        cmdline="boot=live",
        env={"BEAMO_WIPE_DRY_RUN": "1"},
    )
    assert result.boot is not None and result.boot.path == "/dev/sda"
    assert [d.path for d in result.selectable] == ["/dev/nvme0n1"]
    assert not any(d.path.startswith("/dev/sda") for d in result.selectable)


def test_lookalike_cache_label_on_an_internal_disk_does_not_change_eligibility():
    lookalike = [part(1, label=L.CACHE_LABEL, fstype="ext4", mbr_type="0x83", size=L.CACHE_BYTES,
                      sig="deadbeef", name="nvme0n1p")]
    plain = discover(
        lsblk_payload=payload([boot_disk(full_layout()), internal_disk()]),
        boot_path="/dev/sda", mount_sources=[], cmdline="boot=live",
        env={"BEAMO_WIPE_DRY_RUN": "1"},
    )
    labelled = discover(
        lsblk_payload=payload([boot_disk(full_layout()), internal_disk(lookalike)]),
        boot_path="/dev/sda", mount_sources=[], cmdline="boot=live",
        env={"BEAMO_WIPE_DRY_RUN": "1"},
    )
    assert [d.path for d in labelled.selectable] == [d.path for d in plain.selectable]


# --- the image builder ---------------------------------------------------------

builder_spec = importlib.util.spec_from_file_location(
    "build_full_layout_image", ROOT / "scripts/build_full_layout_image.py")
B = importlib.util.module_from_spec(builder_spec)
builder_spec.loader.exec_module(B)

needs_e2fs = pytest.mark.skipif(
    not (shutil.which("mkfs.ext4") and shutil.which("e2fsck") and shutil.which("tune2fs")),
    reason="needs e2fsprogs",
)

# A small layout with the real shape: 1 MiB MBR gap, system, state, cache.
SMALL_SYSTEM_IMAGE = 8 * L.MIB
SMALL = (
    L.PartitionSpec(1, L.SYSTEM_LABEL, L.TYPE_FAT32_LBA, L.MIB, SMALL_SYSTEM_IMAGE - L.MIB, "vfat"),
    L.PartitionSpec(2, L.STATE_LABEL, L.TYPE_LINUX, SMALL_SYSTEM_IMAGE, 8 * L.MIB, "ext4"),
    L.PartitionSpec(3, L.CACHE_LABEL, L.TYPE_LINUX, 16 * L.MIB, 64 * L.MIB, "ext4"),
)
SMALL_END = 80 * L.MIB


def fake_system_image(path: Path, size: int = SMALL_SYSTEM_IMAGE) -> Path:
    mbr = bytearray(512)
    mbr[:4] = b"\xfa\x31\xc0\x8e"  # boot code stand-in
    mbr[440:444] = bytes.fromhex(SIG)
    mbr[446:462] = struct.pack("<B3sB3sII", 0x80, b"\xfe\xff\xff", 0x0C, b"\xfe\xff\xff",
                               2048, (size - L.MIB) // 512)
    mbr[510:512] = b"\x55\xaa"
    with path.open("wb") as stream:
        stream.truncate(size)
        stream.write(mbr)
        stream.seek(L.MIB)
        stream.write(b"FAT32 system partition stand-in" * 1000)
    return path


def build_small(tmp_path: Path, **kw):
    system = fake_system_image(tmp_path / "system.img")
    out = tmp_path / "full.img"
    receipt = B.build(system, out, layout=SMALL, layout_end=SMALL_END,
                      system_image_bytes=SMALL_SYSTEM_IMAGE, **kw)
    return system, out, receipt


def entry(mbr: bytes, index: int):
    return B._entry(mbr, index)


@needs_e2fs
def test_builder_keeps_partition_one_and_adds_two_ext4_areas(tmp_path):
    system, out, receipt = build_small(tmp_path)
    data = out.read_bytes()
    original = system.read_bytes()
    assert len(data) == SMALL_END
    assert data[:446] == original[:446] and data[510:512] == b"\x55\xaa"
    assert data[512:SMALL_SYSTEM_IMAGE] == original[512:]
    assert entry(data, 1) == entry(original, 1)
    assert entry(data, 2) == (0x00, 0x83, SMALL[1].start // 512, SMALL[1].size // 512)
    assert entry(data, 3) == (0x00, 0x83, SMALL[2].start // 512, SMALL[2].size // 512)
    assert not any(data[494:510])
    for spec in SMALL[1:]:
        region = tmp_path / f"p{spec.number}.ext4"
        region.write_bytes(data[spec.start:spec.start + spec.size])
        assert subprocess.run(["e2fsck", "-f", "-n", str(region)], capture_output=True).returncode == 0  # noqa: S603, S607
        info = subprocess.run(["dumpe2fs", "-h", str(region)], capture_output=True, text=True).stdout  # noqa: S603, S607
        assert f"Filesystem volume name:   {spec.label}" in info
        assert "journal_data" in info
    assert receipt["schema_version"] == 3
    assert receipt["sha256"] == hashlib.sha256(data).hexdigest()
    assert [p["number"] for p in receipt["partitions"]] == [1, 2, 3]
    assert receipt["system_image_sha256"] == hashlib.sha256(original).hexdigest()
    assert (tmp_path / "full.img.sha256").read_text() == f"{receipt['sha256']}  full.img\n"
    assert json.loads((tmp_path / "full.img.json").read_text()) == receipt


@needs_e2fs
def test_a_system_image_replaced_during_the_build_never_reaches_the_output(tmp_path, monkeypatch):
    system = fake_system_image(tmp_path / "system.img")
    original = system.read_bytes()
    real = B.make_ext4

    def swap_then_make(path, **kw):
        replacement = bytearray(original)
        replacement[L.MIB:L.MIB + 7] = b"REPLACE"
        system.write_bytes(bytes(replacement))
        real(path, **kw)

    monkeypatch.setattr(B, "make_ext4", swap_then_make)
    out = tmp_path / "full.img"
    receipt = B.build(system, out, layout=SMALL, layout_end=SMALL_END, system_image_bytes=SMALL_SYSTEM_IMAGE)
    data = out.read_bytes()
    assert data[512:SMALL_SYSTEM_IMAGE] == original[512:]
    assert receipt["system_image_sha256"] == hashlib.sha256(original).hexdigest()
    assert receipt["sha256"] == hashlib.sha256(data).hexdigest()


@needs_e2fs
def test_builder_output_is_sparse_and_reproducible(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    _, first, receipt = build_small(tmp_path / "a")
    _, _second, again = build_small(tmp_path / "b")
    assert receipt["sha256"] == again["sha256"]
    assert first.stat().st_blocks * 512 < SMALL_END


@needs_e2fs
def test_builder_refuses_existing_outputs(tmp_path):
    system = fake_system_image(tmp_path / "system.img")
    for name in ("full.img", "full.img.sha256", "full.img.json"):
        (tmp_path / name).write_text("old")
        with pytest.raises(SystemExit):
            B.build(system, tmp_path / "full.img", layout=SMALL, layout_end=SMALL_END,
                    system_image_bytes=SMALL_SYSTEM_IMAGE)
        assert (tmp_path / name).read_text() == "old"
        (tmp_path / name).unlink()


@pytest.mark.parametrize(
    "corrupt",
    [
        lambda b: b.__setitem__(slice(510, 512), b"\x00\x00"),
        lambda b: b.__setitem__(slice(440, 444), b"\x00\x00\x00\x00"),
        lambda b: b.__setitem__(462, 0x80),
        lambda b: b.__setitem__(450, 0x07),
        lambda b: b.__setitem__(446, 0x00),
    ],
)
def test_builder_refuses_a_system_image_that_is_not_the_one_partition_layout(tmp_path, corrupt):
    system = fake_system_image(tmp_path / "system.img")
    data = bytearray(system.read_bytes())
    corrupt(data)
    system.write_bytes(bytes(data))
    with pytest.raises(SystemExit):
        B.check_system_image(system, system_image_bytes=SMALL_SYSTEM_IMAGE)


def test_builder_refuses_a_wrong_size_or_mismatched_receipt(tmp_path):
    system = fake_system_image(tmp_path / "system.img", size=SMALL_SYSTEM_IMAGE + L.MIB)
    with pytest.raises(SystemExit):
        B.check_system_image(system, system_image_bytes=SMALL_SYSTEM_IMAGE)
    system = fake_system_image(tmp_path / "system2.img")
    receipt = tmp_path / "system2.img.json"
    receipt.write_text(json.dumps({"schema_version": 2, "sha256": "0" * 64}))
    with pytest.raises(SystemExit):
        B.build(system, tmp_path / "full.img", layout=SMALL, layout_end=SMALL_END,
                system_image_bytes=SMALL_SYSTEM_IMAGE, system_json=receipt)
    assert not (tmp_path / "full.img").exists()


def test_builder_refuses_inconsistent_layout(tmp_path):
    system = fake_system_image(tmp_path / "system.img")
    bad = (SMALL[0], SMALL[1], L.PartitionSpec(3, L.CACHE_LABEL, L.TYPE_LINUX, 20 * L.MIB, 60 * L.MIB, "ext4"))
    with pytest.raises(SystemExit):
        B.build(system, tmp_path / "full.img", layout=bad, layout_end=SMALL_END,
                system_image_bytes=SMALL_SYSTEM_IMAGE)


# --- Live system and gate wiring -------------------------------------------

KIOSK = ROOT / "packaging/live/config/includes.chroot/usr/local/sbin/beamo-wipe-kiosk"
QEMU = ROOT / "scripts/qemu-verify.sh"


def test_kiosk_writes_only_a_fixed_layout_marker():
    text = KIOSK.read_text(encoding="utf-8")
    assert "from beamo_wipe.usb_layout import main" in text
    case = text.split('case "$layout_marker" in', 1)[1].split("esac", 1)[0]
    allowed = case.split(")", 1)[0].strip().split("|")
    assert sorted(allowed) == sorted(L.MARKERS.values())


def test_ci_builds_the_full_layout_image_from_the_system_image():
    text = (ROOT / "scripts/ci-hosted.sh").read_text(encoding="utf-8")
    usb = text.index("./scripts/build-usb-image.sh\n")
    full = text.index("python3 scripts/build_full_layout_image.py", usb)
    assert full < text.index("./scripts/qemu-verify.sh", usb)
    assert "-amd64.img" in text[full:full + 300] and "-amd64-full.img" in text[full:full + 300]


def test_qemu_boots_both_firmware_types_from_the_full_layout_image():
    source = QEMU.read_text(encoding="utf-8")
    assert 'USB_FULL_IMAGE="$ROOT/dist/beamo-wipe-${VERSION}-amd64-full.img"' in source
    assert 'sha256sum -c "$(basename "$USB_FULL_IMAGE").sha256"' in source
    assert "\nboot_probe bios-full-usb no\n" in source
    assert "\nuefi_boot_probe uefi-full-usb ovmf-full-usb-vars.fd\n" in source
    probe = source.split("\nboot_probe() {", 1)[1].split("\n}\n", 1)[0]
    assert '[[ "$label" != *-full-usb ]] || boot_media="$USB_FULL_IMAGE"' in probe
    assert "file=$boot_media" in probe and "file=$USB_IMAGE" not in probe
    assert 'require_usb_layout_marker "$label"' in probe
    assert "full_layout_bios_usb=pass" in source and "full_layout_uefi_usb=pass" in source
    assert '!= "$QEMU_USB_FULL_SHA"' in source


def _require_layout_marker(tmp_path: Path, label: str, lines: list[str]) -> subprocess.CompletedProcess[str]:
    source = QEMU.read_text(encoding="utf-8")
    name = "require_usb_layout_marker"
    function = name + "() {" + source.split(name + "() {", 1)[1].split("\n}", 1)[0] + "\n}\n"
    (tmp_path / f"{label}-serial.txt").write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))
    script = 'EVIDENCE_DIR="$1"\nsleep() { :; }\n' + function + 'require_usb_layout_marker "$2"\n'
    return subprocess.run(  # noqa: S603
        ["/bin/bash", "-c", script, "proof", str(tmp_path), label],
        capture_output=True, text=True, check=False,
    )


@pytest.mark.skipif(not Path("/bin/bash").exists(), reason="needs bash")
@pytest.mark.parametrize(
    ("label", "marker"),
    [
        ("bios-full-usb", "BEAMO_WIPE_USB_LAYOUT_FULL"),
        ("uefi-full-usb", "BEAMO_WIPE_USB_LAYOUT_FULL"),
        ("bios-usb", "BEAMO_WIPE_USB_LAYOUT_SYSTEM"),
        ("secureboot-usb", "BEAMO_WIPE_USB_LAYOUT_SYSTEM"),
        ("uefi-nvme-usb", "BEAMO_WIPE_USB_LAYOUT_SYSTEM"),
        ("uefi", "BEAMO_WIPE_USB_LAYOUT_UNKNOWN"),
    ],
)
def test_qemu_gate_accepts_the_expected_layout(tmp_path, label, marker):
    result = _require_layout_marker(tmp_path, label, ["BEAMO_WIPE_KIOSK_READY", marker])
    assert result.returncode == 0, result.stderr


@pytest.mark.skipif(not Path("/bin/bash").exists(), reason="needs bash")
@pytest.mark.parametrize(
    ("label", "lines"),
    [
        ("bios-full-usb", ["BEAMO_WIPE_USB_LAYOUT_SYSTEM"]),
        ("uefi-full-usb", ["BEAMO_WIPE_USB_LAYOUT_DAMAGED"]),
        ("bios-usb", ["BEAMO_WIPE_USB_LAYOUT_FULL"]),
        ("bios-usb", ["prefix BEAMO_WIPE_USB_LAYOUT_SYSTEM"]),
        ("bios-usb", ["BEAMO_WIPE_USB_LAYOUT_SYSTEM extra"]),
        ("uefi", ["BEAMO_WIPE_USB_LAYOUT_SYSTEM"]),
        ("uefi-full-usb", []),
    ],
)
def test_qemu_gate_rejects_a_wrong_or_missing_layout(tmp_path, label, lines):
    result = _require_layout_marker(tmp_path, label, lines)
    assert result.returncode != 0


def test_full_layout_probes_boot_a_writable_stick():
    """``is_wipeable_disk`` refuses a read-only stick anyway, so only a writable
    one proves the three-partition stick is hidden by its boot identity."""
    source = QEMU.read_text(encoding="utf-8")
    assert ("\nQEMU_BOOT_WRITABLE=1\nboot_probe bios-full-usb no\n"
            "uefi_boot_probe uefi-full-usb ovmf-full-usb-vars.fd\nQEMU_BOOT_WRITABLE=0\n") in source
    probe = source.split("\nboot_probe() {", 1)[1].split("\n}\n", 1)[0]
    assert '[[ "${QEMU_BOOT_WRITABLE:-0}" != 1 ]] || boot_access=snapshot=on' in probe
    # The guest's writes are discarded; the image's bytes are rechecked after every probe.
    assert "full-layout USB image changed during QEMU verification" in source


def _binding() -> str:
    source = QEMU.read_text(encoding="utf-8")
    start = source.index("# D185-1: the full-layout image must carry")
    end = source.index("# End of the full-layout binding (D185-1).", start)
    # Before any guest boots: every QEMU command except the version query
    # (all of them inside boot_probe today) comes after the binding.
    boots = [m.start() for m in re.finditer(r"qemu-system-x86_64 (?!--version)", source)]
    assert boots and all(end < at for at in boots)
    assert end < source.index("\nboot_probe() {")
    return source[start:end]


@pytest.mark.skipif(not Path("/bin/bash").exists() or shutil.which("cmp") is None,
                    reason="needs bash and cmp")
@pytest.mark.parametrize(
    ("receipt", "flip", "message"),
    [
        ("other", None, "receipt names another system image"),
        ("other_full", None, "receipt names another system image or another full image"),
        ("no_full", None, "receipt names another system image or another full image"),
        ("missing", None, "receipt names another system image"),
        ("garbage", None, "receipt names another system image"),
        # The receipt is right but partition 1 differs: cmp stops at the first difference.
        ("same", L.SYSTEM_START, "does not carry this system image"),
        ("same", L.SYSTEM_START + 4096, "does not carry this system image"),
        ("same", L.SYSTEM_IMAGE_BYTES - 1, "does not carry this system image"),
        # The same partition 1 bytes, a different MBR and more after 2 GiB: accepted.
        ("same", None, ""),
    ],
)
def test_the_gate_refuses_a_full_image_from_another_build(tmp_path, receipt, flip, message):
    binding = _binding()
    assert "cmp -s -i 1048576 -n $((2047 * 1048576))" in binding
    assert (L.SYSTEM_START, L.SYSTEM_BYTES) == (1048576, 2047 * 1048576)
    system, full = tmp_path / "system.img", tmp_path / "full.img"
    for path, size in ((system, L.SYSTEM_IMAGE_BYTES), (full, L.SYSTEM_IMAGE_BYTES + L.MIB)):
        with path.open("wb") as image:  # sparse: no real 2 GiB write
            image.truncate(size)
    with full.open("r+b") as image:
        image.write(b"\x55" * 446)  # boot code and MBR differ outside partition 1
    if flip is not None:
        with full.open("r+b") as image:
            image.seek(flip)
            image.write(b"\x01")
    # The gate's own hashes of both images (QEMU_USB_SHA, QEMU_USB_FULL_SHA).
    system_sha, full_sha = "ab" * 32, "cd" * 32
    receipt_path = tmp_path / "full.img.json"
    if receipt == "garbage":
        receipt_path.write_text("{not json", encoding="utf-8")
    elif receipt != "missing":
        fields = {"system_image_sha256": system_sha if receipt != "other" else "0" * 64,
                  "sha256": full_sha if receipt != "other_full" else "0" * 64}
        if receipt == "no_full":
            del fields["sha256"]
        receipt_path.write_text(json.dumps(fields), encoding="utf-8")
    script = ('set -Eeuo pipefail\nUSB_IMAGE="$1"; USB_FULL_IMAGE="$2"; QEMU_USB_SHA="$3"; QEMU_USB_FULL_SHA="$4"\n'
              + binding + "echo BOUND\n")
    result = subprocess.run(  # noqa: S603
        ["/bin/bash", "-c", script, "bind", str(system), str(full), system_sha, full_sha],
        capture_output=True, text=True, check=False, timeout=60,
    )
    if not message:
        assert result.returncode == 0 and "BOUND" in result.stdout, result.stderr
        return
    assert result.returncode == 2 and message in result.stderr and "BOUND" not in result.stdout
