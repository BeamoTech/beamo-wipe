# SPDX-License-Identifier: GPL-3.0-or-later
"""Mount, use and repair the boot stick's reserved areas (Notion Ref 185, part 2).

The full-layout stick (usb_layout.py) has two ext4 areas behind the system
partition: journey state (partition 2) and the OS cache (partition 3).
This module is the only code that writes to the boot USB, and only inside
those two file systems (amended L3):

- An area is used only when usb_layout resolved it as partition 2 or 3 of
  the identified boot disk. Nothing here looks a device up by label.
- Mounts go to /run/beamo/<area>, with nosuid, nodev, noexec, noatime and
  data=journal. Each mount is verified in the mount table before use, and
  every file access goes through a directory descriptor whose device must
  match that mount.
- Files are written whole: a private temporary file, fsync, atomic rename,
  then a directory fsync. Names are plain file names, links are never
  followed, and a write that would leave less than a fixed reserve of free
  space is refused.
- D185-4: when an area fails its check, the ext4 file system inside that
  one partition may be re-created, only with the owner's consent from a
  clear prompt. The partition must keep its number, type and size in the
  same partition table as the system partition. The partition table,
  partition 1 and the other area are never touched.
- If anything is missing, full or wrong, the caller loses the area and
  carries on without it. Nothing ever falls back to another disk (L3, §5.7).

Errors carry fixed codes only, never text read from a device.
"""

from __future__ import annotations

import os
import re
import stat
import subprocess
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence

from beamo_wipe import usb_layout as L

STATE = "state"
CACHE = "cache"
SPECS = {STATE: L.STATE, CACHE: L.CACHE}
_REASONS = {STATE: L.REASON_STATE, CACHE: L.REASON_CACHE}

MOUNT_ROOT = Path("/run/beamo")
MOUNT_FLAGS = ("nosuid", "nodev", "noexec", "noatime")
MOUNT_DATA = "data=journal"
# Never fill an area completely: ext4 and the journal need room to work.
FREE_RESERVE_BYTES = 16 * L.MIB
_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
_TOOL_ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C", "MKE2FS_CONFIG": "/dev/null"}
_TOOL_TIMEOUT_SECONDS = 900

Runner = Callable[[Sequence[str]], int]

# Fixed error codes.
E_BAD_AREA = "bad_area"
E_NOT_FULL_LAYOUT = "not_full_layout"
E_NOT_BLOCK_DEVICE = "not_block_device"
E_NOT_ON_BOOT_DISK = "not_on_boot_disk"
E_ALREADY_MOUNTED = "already_mounted"
E_UNSAFE_MOUNTPOINT = "unsafe_mountpoint"
E_MOUNT_FAILED = "mount_failed"
E_MOUNT_NOT_VERIFIED = "mount_not_verified"
E_NOT_MOUNTED = "not_mounted"
E_UNEXPECTED_MOUNT = "unexpected_mount"
E_UNMOUNT_FAILED = "unmount_failed"
E_NO_CONSENT = "no_consent"
E_RECREATE_NOT_ALLOWED = "recreate_not_allowed"
E_AREA_HEALTHY = "area_healthy"
E_MKFS_FAILED = "mkfs_failed"
E_RECREATE_NOT_VERIFIED = "recreate_not_verified"
E_BAD_NAME = "bad_name"
E_NO_SPACE = "no_space"
E_TOO_LARGE = "too_large"
E_NOT_REGULAR = "not_regular"
E_IO = "io_failed"


class AreaError(Exception):
    """A reserved-area operation was refused or failed; ``code`` is fixed text."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Area:
    name: str
    device: str
    mountpoint: Path


@dataclass(frozen=True)
class RecreateConsent:
    """The owner's answer to the D185-4 prompt, for one area of one boot disk.

    Only the UI creates this, after showing what will be lost. It names the
    area and the boot disk so a consent can never apply to another target.
    """

    area: str
    boot_path: str


@dataclass(frozen=True)
class MountEntry:
    source: str
    mountpoint: str
    fstype: str
    options: frozenset[str]
    dev: tuple[int, int]


def run_tool(argv: Sequence[str]) -> int:
    """Run one fixed system tool with no shell, no input and no output kept."""
    try:
        return subprocess.run(  # noqa: S603 - fixed argv lists from this module only
            list(argv), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, env=_TOOL_ENV, check=False,
            timeout=_TOOL_TIMEOUT_SECONDS,
        ).returncode
    except (OSError, subprocess.SubprocessError):
        return 127


def is_block_device(path: str) -> bool:
    try:
        return stat.S_ISBLK(os.stat(path).st_mode)
    except (OSError, ValueError):
        return False


def read_mountinfo(path: str = "/proc/self/mountinfo") -> str:
    try:
        with open(path, encoding="utf-8", errors="strict") as stream:
            return stream.read(4 * L.MIB)
    except (OSError, UnicodeError):
        return ""


def _unescape(value: str) -> str:
    out: List[str] = []
    i = 0
    while i < len(value):
        if value[i] == "\\" and i + 3 < len(value) and value[i + 1 : i + 4].isdigit():
            out.append(chr(int(value[i + 1 : i + 4], 8)))
            i += 4
        else:
            out.append(value[i])
            i += 1
    return "".join(out)


def parse_mountinfo(text: str) -> List[MountEntry]:
    """Mount rows in table order; malformed rows are skipped."""
    entries: List[MountEntry] = []
    for line in (text or "").splitlines():
        if " - " not in line:
            continue
        left, right = line.split(" - ", 1)
        fields, tail = left.split(), right.split()
        if len(fields) < 6 or len(tail) < 2:
            continue
        major, sep, minor = fields[2].partition(":")
        if not sep or not major.isdigit() or not minor.isdigit():
            continue
        options = set(fields[5].split(","))
        if len(tail) >= 3:
            options.update(tail[2].split(","))
        entries.append(MountEntry(
            source=_unescape(tail[1]), mountpoint=_unescape(fields[4]),
            fstype=tail[0], options=frozenset(options), dev=(int(major), int(minor)),
        ))
    return entries


def _mounted_at(mountpoint: Path, entries: Sequence[MountEntry]) -> Optional[MountEntry]:
    """The top mount at ``mountpoint``: later rows stack over earlier ones."""
    target = str(mountpoint)
    found = None
    for entry in entries:
        if entry.mountpoint == target:
            found = entry
    return found


def _device_mounted(device: str, entries: Sequence[MountEntry]) -> bool:
    return any(entry.source == device for entry in entries)


def _on_boot_disk(device: str, boot_path: str, number: int) -> bool:
    """``/dev/sdb`` + 2 -> ``/dev/sdb2``; ``/dev/nvme0n1`` + 2 -> ``/dev/nvme0n1p2``."""
    if not device.startswith("/dev/") or not boot_path.startswith("/dev/"):
        return False
    return device in (f"{boot_path}{number}", f"{boot_path}p{number}")


def area(areas: L.Areas, name: str, boot_path: str, *, mount_root: Path = MOUNT_ROOT) -> Area:
    """The usable area ``name`` from a FULL layout resolution of ``boot_path``."""
    if name not in SPECS:
        raise AreaError(E_BAD_AREA)
    if not areas.usable:
        raise AreaError(E_NOT_FULL_LAYOUT)
    device = areas.state if name == STATE else areas.cache
    if not device or not _on_boot_disk(device, boot_path, SPECS[name].number):
        raise AreaError(E_NOT_ON_BOOT_DISK)
    return Area(name, device, mount_root / name)


def check(
    target: Area, *, run: Runner = run_tool, mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
) -> bool:
    """Read-only file-system check (e2fsck -n) of an unmounted area."""
    if not block(target.device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    if _device_mounted(target.device, parse_mountinfo(mountinfo())):
        raise AreaError(E_ALREADY_MOUNTED)
    return run(["e2fsck", "-f", "-n", "--", target.device]) == 0


def _prepare_mountpoint(mountpoint: Path) -> None:
    for directory in (mountpoint.parent, mountpoint):
        try:
            os.mkdir(directory, 0o700)
        except FileExistsError:
            pass
        except OSError as exc:
            raise AreaError(E_UNSAFE_MOUNTPOINT) from exc
        try:
            info = os.lstat(directory)
        except OSError as exc:
            raise AreaError(E_UNSAFE_MOUNTPOINT) from exc
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid():
            raise AreaError(E_UNSAFE_MOUNTPOINT)
    try:
        if os.listdir(mountpoint):
            raise AreaError(E_UNSAFE_MOUNTPOINT)
    except OSError as exc:
        raise AreaError(E_UNSAFE_MOUNTPOINT) from exc


def _verified(entry: Optional[MountEntry], target: Area) -> bool:
    return (
        entry is not None
        and entry.source == target.device
        and entry.fstype == "ext4"
        and {"nosuid", "nodev", "noexec"} <= entry.options
    )


def mount(
    target: Area, *, run: Runner = run_tool, mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
    prepare: Callable[[Path], None] = _prepare_mountpoint,
) -> Path:
    """Mount one area and prove the mount before anyone writes to it."""
    if not block(target.device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    entries = parse_mountinfo(mountinfo())
    if _device_mounted(target.device, entries) or _mounted_at(target.mountpoint, entries):
        raise AreaError(E_ALREADY_MOUNTED)
    prepare(target.mountpoint)
    options = ",".join((*MOUNT_FLAGS, MOUNT_DATA))
    argv = ["mount", "-t", "ext4", "-o", options, "--", target.device, str(target.mountpoint)]
    if run(argv) != 0:
        raise AreaError(E_MOUNT_FAILED)
    if not _verified(_mounted_at(target.mountpoint, parse_mountinfo(mountinfo())), target):
        run(["umount", "--", str(target.mountpoint)])
        raise AreaError(E_MOUNT_NOT_VERIFIED)
    return target.mountpoint


def unmount(
    target: Area, *, run: Runner = run_tool, mountinfo: Callable[[], str] = read_mountinfo,
) -> None:
    """Unmount an area that this module mounted. Unmounted already is fine."""
    entry = _mounted_at(target.mountpoint, parse_mountinfo(mountinfo()))
    if entry is None:
        return
    if entry.source != target.device:
        raise AreaError(E_UNEXPECTED_MOUNT)
    if run(["umount", "--", str(target.mountpoint)]) != 0:
        raise AreaError(E_UNMOUNT_FAILED)


def mkfs_argv(name: str, device: str) -> List[str]:
    """The one mkfs.ext4 command for an area: the image builder's format, no fixed UUID."""
    spec = SPECS[name]
    argv = [
        "mkfs.ext4", "-q", "-F", "-b", "4096", "-I", "256", "-m", "0",
        "-L", spec.label, "-O", L.EXT4_FEATURES,
        "-E", "lazy_itable_init=0,lazy_journal_init=0,root_owner=0:0",
    ]
    if name == CACHE:
        argv += ["-i", str(L.EXT4_CACHE_BYTES_PER_INODE)]
    # A single -F never overrides mke2fs's refusal of a mounted or busy device.
    return argv + ["--", device]


def recreate(
    blockdevices: Sequence[Dict[str, Any]], boot_path: str, name: str,
    consent: Optional[RecreateConsent], *, run: Runner = run_tool,
    mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
) -> str:
    """D185-4: re-create the file system inside one failed area. Returns its device.

    Allowed only when, on the identified boot disk:
    - the owner consented for exactly this area and boot disk;
    - the partition keeps its number, type and size next to the system
      partition in the same table (usb_layout.area_partition);
    - the area failed its check: either usb_layout reports it damaged, or
      its file system fails e2fsck -n;
    - nothing on that partition is mounted.
    """
    if name not in SPECS:
        raise AreaError(E_BAD_AREA)
    if consent is None or consent.area != name or consent.boot_path != boot_path or not boot_path:
        raise AreaError(E_NO_CONSENT)
    spec = SPECS[name]
    device = L.area_partition(blockdevices, boot_path, spec)
    if device is None or not _on_boot_disk(device, boot_path, spec.number):
        raise AreaError(E_RECREATE_NOT_ALLOWED)
    if not block(device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    if _device_mounted(device, parse_mountinfo(mountinfo())):
        raise AreaError(E_ALREADY_MOUNTED)
    resolved = L.resolve(blockdevices, boot_path)
    if resolved.layout == L.LAYOUT_DAMAGED and _REASONS[name] in resolved.reasons:
        pass  # the file system or label is gone; the partition shape is intact
    elif resolved.layout in (L.LAYOUT_FULL, L.LAYOUT_DAMAGED):
        target = Area(name, device, MOUNT_ROOT / name)
        if check(target, run=run, mountinfo=mountinfo, block=block):
            raise AreaError(E_AREA_HEALTHY)
    else:
        raise AreaError(E_RECREATE_NOT_ALLOWED)
    if run(mkfs_argv(name, device)) != 0:
        raise AreaError(E_MKFS_FAILED)
    if run(["tune2fs", "-o", "journal_data", "--", device]) != 0:
        raise AreaError(E_RECREATE_NOT_VERIFIED)
    if run(["e2fsck", "-f", "-n", "--", device]) != 0:
        raise AreaError(E_RECREATE_NOT_VERIFIED)
    return device


@contextmanager
def area_directory(
    target: Area, *, mountinfo: Callable[[], str] = read_mountinfo,
) -> Iterator[int]:
    """A descriptor for the mounted area's root, proven to be that mount."""
    entry = _mounted_at(target.mountpoint, parse_mountinfo(mountinfo()))
    if entry is None or not _verified(entry, target):
        raise AreaError(E_NOT_MOUNTED)
    try:
        fd = os.open(target.mountpoint, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except OSError as exc:
        raise AreaError(E_NOT_MOUNTED) from exc
    try:
        info = os.fstat(fd)
        if (os.major(info.st_dev), os.minor(info.st_dev)) != entry.dev:
            raise AreaError(E_NOT_MOUNTED)
        yield fd
    finally:
        os.close(fd)


def _check_name(name: str) -> None:
    if not isinstance(name, str) or not _NAME_RE.fullmatch(name) or name.endswith(".tmp"):
        raise AreaError(E_BAD_NAME)


def free_bytes(target: Area, *, mountinfo: Callable[[], str] = read_mountinfo) -> int:
    with area_directory(target, mountinfo=mountinfo) as fd:
        info = os.fstatvfs(fd)
        return info.f_bavail * info.f_frsize


def write_file(
    target: Area, name: str, data: bytes, *, mountinfo: Callable[[], str] = read_mountinfo,
) -> None:
    """Replace ``name`` in the area with ``data`` atomically and durably."""
    _check_name(name)
    with area_directory(target, mountinfo=mountinfo) as fd:
        info = os.fstatvfs(fd)
        if len(data) + FREE_RESERVE_BYTES > info.f_bavail * info.f_frsize:
            raise AreaError(E_NO_SPACE)
        temporary = f".{name}.{os.getpid()}.tmp"
        try:
            out = os.open(
                temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600,
                dir_fd=fd,
            )
        except OSError as exc:
            raise AreaError(E_IO) from exc
        try:
            try:
                view = memoryview(data)
                while view:
                    view = view[os.write(out, view):]
                os.fsync(out)
            finally:
                os.close(out)
            os.rename(temporary, name, src_dir_fd=fd, dst_dir_fd=fd)
            os.fsync(fd)
        except OSError as exc:
            try:
                os.unlink(temporary, dir_fd=fd)
            except OSError:
                pass
            raise AreaError(E_IO) from exc


def read_file(
    target: Area, name: str, *, limit: int, mountinfo: Callable[[], str] = read_mountinfo,
) -> Optional[bytes]:
    """Read a whole regular file of at most ``limit`` bytes; None when absent."""
    _check_name(name)
    with area_directory(target, mountinfo=mountinfo) as fd:
        try:
            handle = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        except FileNotFoundError:
            return None
        except OSError as exc:
            raise AreaError(E_IO) from exc
        try:
            info = os.fstat(handle)
            if not stat.S_ISREG(info.st_mode):
                raise AreaError(E_NOT_REGULAR)
            if info.st_size > limit:
                raise AreaError(E_TOO_LARGE)
            chunks = []
            remaining = limit + 1
            while remaining > 0:
                chunk = os.read(handle, min(remaining, L.MIB))
                if not chunk:
                    break
                chunks.append(chunk)
                remaining -= len(chunk)
            data = b"".join(chunks)
            if len(data) > limit:
                raise AreaError(E_TOO_LARGE)
            return data
        except OSError as exc:
            raise AreaError(E_IO) from exc
        finally:
            os.close(handle)


def remove_file(
    target: Area, name: str, *, mountinfo: Callable[[], str] = read_mountinfo,
) -> None:
    _check_name(name)
    with area_directory(target, mountinfo=mountinfo) as fd:
        try:
            os.unlink(name, dir_fd=fd)
            os.fsync(fd)
        except FileNotFoundError:
            return
        except OSError as exc:
            raise AreaError(E_IO) from exc
