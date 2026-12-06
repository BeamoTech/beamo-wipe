# SPDX-License-Identifier: GPL-3.0-or-later
"""Mount, use and repair the boot stick's reserved areas (Notion Ref 185, part 2).

The full-layout stick (usb_layout.py) has two ext4 areas behind the system
partition: journey state (partition 2) and the OS cache (partition 3).
This module is the only code that writes to the boot USB, and only inside
those two file systems (amended L3):

- An area is used only when usb_layout resolved it as partition 2 or 3 of
  the identified boot disk. Nothing here looks a device up by label.
- lsblk data can be stale (a stick re-enumerated, another disk taking its
  name). Right before any mount or mkfs, the device is re-checked live:
  sysfs must show it as that partition number, start and size of the boot
  disk, its node must be that partition's device number, and the boot
  disk's MBR signature, read now, must be the one the areas were resolved
  with.
- Mounts go to /run/beamo/<area>, with nosuid, nodev, noexec, noatime and
  data=journal. Each mount is verified in the mount table (source, root,
  ext4 and every safety option) before use, and every file access goes
  through a directory descriptor whose device must match that mount. The
  mount table omits a data= mode equal to the file system's own default
  (tune2fs -o journal_data makes journal the default here), so the journal
  mode is proven from the kernel's full option list for that file system,
  /proc/fs/ext4/<partition>/options, right after mounting. ext4 cannot
  change the data mode on a remount, so that proof holds for the mount.
- Files are written whole: a randomly named private temporary file, fsync,
  atomic rename, then a directory fsync. Leftover temporary files from a
  power cut are removed after each mount. Names are plain file names, links
  are never followed, and a write that would leave less than a fixed
  reserve of free space is refused.
- D185-4: when an area fails its check, the ext4 file system inside that
  one partition may be re-created, only with the owner's consent from a
  clear prompt, bound to this area, this boot disk path and its disk
  signature. The signature comes from the system image, so every stick of
  one release shares it: it keeps a consent from applying to a non-Beamo
  disk, while the live checks and the failed check below decide whether
  the stick present now may be formatted. The partition must still be that
  disk's own partition in its place. A failed check first gets one journal
  replay (a verified read-only mount and unmount), so an unclean unplug is
  never mistaken for damage. The partition table,
  partition 1 and the other area are never touched.
- If anything is missing, full or wrong, the caller loses the area and
  carries on without it. Nothing ever falls back to another disk (L3, §5.7).

Errors carry fixed codes only, never text read from a device.
"""

from __future__ import annotations

import os
import re
import secrets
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
# write_file's temporary names: ".<name>.<16 hex>.tmp". A real name never
# starts with "." or ends with ".tmp", so the two can never collide.
_TEMPORARY_RE = re.compile(r"\.[A-Za-z0-9][A-Za-z0-9._-]{0,127}\.[0-9a-f]{16}\.tmp")
SYS_BLOCK = Path("/sys/class/block")
PROC_EXT4 = Path("/proc/fs/ext4")
_TOOL_ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C", "MKE2FS_CONFIG": "/dev/null"}
_TOOL_TIMEOUT_SECONDS = 900
# The only tool exits that say something about the area itself. e2fsck exit
# codes are flags: 4 means errors were left uncorrected, and e2fsck that stops
# part way through a damaged file system adds 8 (exit 12). When it cannot run
# at all it exits before opening the file system, without the 4. Usage,
# cancel and library errors (16, 32, 128) mean the result says nothing.
E2FSCK_ERRORS_LEFT = 4
E2FSCK_NOT_A_RESULT = 16 | 32 | 128
# mount(8) "mount failure": what a corrupt ext4 gets. It is a general code
# (a missing module or a read-only device too), so a refused mount alone
# never formats: the area must also have failed e2fsck -n.
MOUNT_REFUSED = 32

Runner = Callable[[Sequence[str]], int]

# Fixed error codes.
E_BAD_AREA = "bad_area"
E_NOT_FULL_LAYOUT = "not_full_layout"
E_NOT_BLOCK_DEVICE = "not_block_device"
E_NOT_ON_BOOT_DISK = "not_on_boot_disk"
E_DEVICE_CHANGED = "device_changed"
E_WRITTEN_NOT_DURABLE = "written_not_durable"
E_ALREADY_MOUNTED = "already_mounted"
E_UNSAFE_MOUNTPOINT = "unsafe_mountpoint"
E_MOUNT_FAILED = "mount_failed"
E_MOUNT_ERROR = "mount_error"
E_CHECK_NOT_RUN = "check_not_run"
E_MOUNT_TABLE_UNREADABLE = "mount_table_unreadable"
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
    # Set by area(): the boot disk and its MBR signature, for the live re-check
    # before a mount. An Area without them can still use an existing verified
    # mount (files), but mount() refuses it.
    boot_path: str = ""
    signature: str = ""


@dataclass(frozen=True)
class RecreateConsent:
    """The owner's answer to the D185-4 prompt, for one area of one boot disk.

    Only the UI creates this, after showing what will be lost. It names the
    area, the boot disk path and that disk's MBR signature
    (``Areas.signature``), so it never applies to another area, another
    boot path or a disk with another partition table. The signature is the
    system image's, shared by every stick of one release, so it cannot tell
    two such sticks apart: recreate() still re-checks the device live and
    formats only an area that fails its check.
    """

    area: str
    boot_path: str
    signature: str


@dataclass(frozen=True)
class MountEntry:
    source: str
    mountpoint: str
    fstype: str
    options: frozenset[str]
    dev: tuple[int, int]
    root: str = "/"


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


_MOUNTINFO_LIMIT = 4 * L.MIB


def read_mountinfo(path: str = "/proc/self/mountinfo") -> str:
    """The whole mount table, or AreaError(mount_table_unreadable).

    An empty or cut-off table would read as "nothing is mounted", so every
    failure raises instead. Bytes that are not UTF-8 never fail the read: they
    are kept as surrogates and simply never equal a /dev/ path.
    """
    try:
        with open(path, encoding="utf-8", errors="surrogateescape") as stream:
            text = stream.read(_MOUNTINFO_LIMIT + 1)
    except OSError as exc:
        raise AreaError(E_MOUNT_TABLE_UNREADABLE) from exc
    if not text.strip() or len(text) > _MOUNTINFO_LIMIT:
        raise AreaError(E_MOUNT_TABLE_UNREADABLE)  # never empty: / is always mounted
    return text


def read_ext4_options(device: str, *, proc_root: Path = PROC_EXT4) -> frozenset[str]:
    """Every option of the mounted ext4 file system on ``device``, defaults included.

    /proc/fs/ext4/<name>/options lists them one per line, the data= mode
    always among them, unlike the mount table. Empty when unreadable.
    """
    name = device[len("/dev/"):] if device.startswith("/dev/") else ""
    if not L._KERNEL_NAME.fullmatch(name):
        return frozenset()
    try:
        with open(proc_root / name / "options", encoding="ascii", errors="strict") as stream:
            text = stream.read(64 * 1024)
    except (OSError, UnicodeError):
        return frozenset()
    return frozenset(text.replace(",", "\n").split())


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
    # The kernel escapes only space, tab, newline and backslash in a path, so
    # only "\n" ends a row and only " " separates fields. str.splitlines() and
    # str.split() would also break on \x0b, \x0c, \x1c-\x1f, \x85, U+2028 ...
    for line in (text or "").split("\n"):
        if " - " not in line:
            continue
        left, right = line.split(" - ", 1)
        fields = [field for field in left.split(" ") if field]
        tail = [field for field in right.split(" ") if field]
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
            root=_unescape(fields[3]),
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
    """``/dev/sdb`` + 2 -> ``/dev/sdb2``; ``/dev/nvme0n1`` + 2 -> ``/dev/nvme0n1p2``.

    The kernel adds "p" exactly when the disk name ends in a digit (nvme,
    mmcblk, loop), so only that one form is accepted: ``/dev/sdap2`` is not
    partition 2 of ``/dev/sda``, and ``/dev/nvme0n12`` is not partition 2 of
    ``/dev/nvme0n1``.
    """
    if not device.startswith("/dev/") or not boot_path.startswith("/dev/") or len(boot_path) <= 5:
        return False
    separator = "p" if boot_path[-1].isdigit() else ""
    return device == f"{boot_path}{separator}{number}"


def disk_signature(disk_path: str) -> Optional[str]:
    """The disk's MBR signature read now, as lsblk prints it in PARTUUIDs."""
    try:
        fd = os.open(disk_path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    except OSError:
        return None
    try:
        sector = os.pread(fd, 512, 0)
    except OSError:
        return None
    finally:
        os.close(fd)
    if len(sector) != 512 or sector[510:512] != b"\x55\xaa":
        return None
    return f"{int.from_bytes(sector[440:444], 'little'):08x}"


def live_partition_ok(
    target: Area, *, sys_block: Path = SYS_BLOCK,
    signature_of: Callable[[str], Optional[str]] = disk_signature,
    stat_of: Callable[[str], Any] = os.stat,
) -> bool:
    """Is ``target.device`` still that area's partition of the boot disk, right now?

    lsblk data may be stale by the time anything is mounted or formatted, so
    this reads the kernel's current view (sysfs) and the disk itself.
    """
    spec = SPECS.get(target.name)
    if spec is None or not target.signature or not _on_boot_disk(target.device, target.boot_path, spec.number):
        return False
    name, disk = target.device[len("/dev/"):], target.boot_path[len("/dev/"):]
    if not (L._KERNEL_NAME.fullmatch(name) and L._KERNEL_NAME.fullmatch(disk)):
        return False
    try:
        node = (sys_block / name).resolve(strict=True)  # .../block/<disk>/<partition>
        values = {key: (node / key).read_text(encoding="ascii").strip()
                  for key in ("partition", "start", "size", "dev")}
        info = stat_of(target.device)
    except (OSError, UnicodeDecodeError, RuntimeError, ValueError):
        return False
    if node.name != name or node.parent.name != disk or not stat.S_ISBLK(info.st_mode):
        return False
    expected = {
        "partition": str(spec.number),
        "start": str(spec.start // L.SECTOR),
        "size": str(spec.size // L.SECTOR),
        "dev": f"{os.major(info.st_rdev)}:{os.minor(info.st_rdev)}",
    }
    if values != expected:
        return False
    return signature_of(target.boot_path) == target.signature


def area(areas: L.Areas, name: str, boot_path: str, *, mount_root: Path = MOUNT_ROOT) -> Area:
    """The usable area ``name`` from a FULL layout resolution of ``boot_path``."""
    if name not in SPECS:
        raise AreaError(E_BAD_AREA)
    if not areas.usable or not areas.signature:
        raise AreaError(E_NOT_FULL_LAYOUT)
    device = areas.state if name == STATE else areas.cache
    if not device or not _on_boot_disk(device, boot_path, SPECS[name].number):
        raise AreaError(E_NOT_ON_BOOT_DISK)
    return Area(name, device, mount_root / name, boot_path, areas.signature)


def check(
    target: Area, *, run: Runner = run_tool, mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
) -> bool:
    """Read-only file-system check (e2fsck -n) of an unmounted area.

    True when clean, False when e2fsck found errors left uncorrected (the 4
    flag: exit 4, or 12 when it also had to stop part way). Exit 12 can also
    follow a read error part way through; that still means this area cannot
    be read back as a whole, and a re-create also needs the owner's consent
    from a prompt that says what will be lost. Any other exit
    (an operational error alone, a missing tool, a timeout, a usage error)
    says nothing about the area and raises check_not_run, so it can never
    lead to a re-create.
    """
    if not block(target.device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    if _device_mounted(target.device, parse_mountinfo(mountinfo())):
        raise AreaError(E_ALREADY_MOUNTED)
    code = run(["e2fsck", "-f", "-n", "--", target.device])
    if code == 0:
        return True
    if 0 < code < 256 and code & E2FSCK_ERRORS_LEFT and not code & E2FSCK_NOT_A_RESULT:
        return False
    raise AreaError(E_CHECK_NOT_RUN)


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
    """The whole file system of exactly this device, with every safety option.

    The mount table shows a data= mode only when it differs from the file
    system's default, so any data= mode other than journal is refused here,
    and mount() proves data=journal itself from the kernel's full list.
    """
    return (
        entry is not None
        and entry.source == target.device
        and entry.root == "/"  # not a bind mount of a directory inside it
        and entry.fstype == "ext4"
        and set(MOUNT_FLAGS) <= entry.options
        and not any(option.startswith("data=") and option != MOUNT_DATA for option in entry.options)
    )


def _mount(
    target: Area, *, run: Runner, mountinfo: Callable[[], str], block: Callable[[str], bool],
    prepare: Callable[[Path], None], live: Callable[[Area], bool],
    ext4_options: Callable[[str], frozenset[str]], read_only: bool,
) -> None:
    if not block(target.device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    if not live(target):
        raise AreaError(E_DEVICE_CHANGED)
    entries = parse_mountinfo(mountinfo())
    if _device_mounted(target.device, entries) or _mounted_at(target.mountpoint, entries):
        raise AreaError(E_ALREADY_MOUNTED)
    prepare(target.mountpoint)
    options = ",".join((*(("ro",) if read_only else ()), *MOUNT_FLAGS, MOUNT_DATA))
    argv = ["mount", "-t", "ext4", "-o", options, "--", target.device, str(target.mountpoint)]
    code = run(argv)
    if code != 0:
        # mount can exit non-zero (even 32) after the kernel already mounted,
        # when a later step fails. Then the kernel accepted the file system (and
        # replayed its journal), so this is never "refused": undo the mount and
        # report a mount error, which stops a re-create. The mountpoint was
        # checked empty and unmounted above, so anything there now is this mount.
        try:
            left = _mounted_at(target.mountpoint, parse_mountinfo(mountinfo()))
        except AreaError:
            run(["umount", "--", str(target.mountpoint)])  # may not be mounted: harmless
            raise AreaError(E_MOUNT_ERROR) from None
        if left is not None and left.source == target.device:
            run(["umount", "--", str(target.mountpoint)])
            raise AreaError(E_MOUNT_ERROR)
        if code == MOUNT_REFUSED:
            raise AreaError(E_MOUNT_FAILED)
        raise AreaError(E_MOUNT_ERROR)  # permissions, a missing tool, a timeout: not the area
    try:
        entry = _mounted_at(target.mountpoint, parse_mountinfo(mountinfo()))
    except AreaError:
        run(["umount", "--", str(target.mountpoint)])  # never leave an unproven mount behind
        raise
    kernel = ext4_options(target.device)  # the file system's own state, "ro" or "rw" first
    if not _verified(entry, target) or MOUNT_DATA not in kernel or (read_only and "ro" not in kernel):
        run(["umount", "--", str(target.mountpoint)])
        raise AreaError(E_MOUNT_NOT_VERIFIED)


def mount(
    target: Area, *, run: Runner = run_tool, mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
    prepare: Callable[[Path], None] = _prepare_mountpoint,
    live: Callable[[Area], bool] = live_partition_ok,
    ext4_options: Optional[Callable[[str], frozenset[str]]] = None,
) -> Path:
    """Mount one area and prove the mount before anyone writes to it."""
    _mount(target, run=run, mountinfo=mountinfo, block=block, prepare=prepare, live=live,
           ext4_options=ext4_options or read_ext4_options, read_only=False)
    try:
        clean_temporary(target, mountinfo=mountinfo)
    except AreaError:
        pass  # leftovers never block a write (random names); cleaning is best effort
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


def _healthy_after_replay(
    target: Area, *, run: Runner, mountinfo: Callable[[], str], block: Callable[[str], bool],
    prepare: Callable[[Path], None], live: Callable[[Area], bool],
    ext4_options: Callable[[str], frozenset[str]],
) -> bool:
    """A failed e2fsck -n may only mean an unreplayed journal (an unclean unplug).

    e2fsck -n never replays the journal, so first let the kernel do it with one
    verified read-only mount and unmount of this area (ext4 replays the
    journal even on a read-only mount), then check again. No file is written;
    the kernel itself writes only its journal recovery, orphan clean-up and
    superblock. Any other problem (a busy or unsafe mountpoint, a mount
    error, a mount that cannot be verified, a changed device) stops the
    re-create instead.

    A refused mount (exit 32, nothing left mounted) is not proof by itself:
    util-linux 2.39+ mounts in steps and rolls back a later failed step,
    after ext4 has already replayed the journal. So the area is checked
    again either way, and it counts as failed only if it still fails.
    """
    try:
        _mount(target, run=run, mountinfo=mountinfo, block=block, prepare=prepare, live=live,
               ext4_options=ext4_options, read_only=True)
    except AreaError as exc:
        if exc.code != E_MOUNT_FAILED:
            raise
    else:
        unmount(target, run=run, mountinfo=mountinfo)
    return check(target, run=run, mountinfo=mountinfo, block=block)


def recreate(
    blockdevices: Sequence[Dict[str, Any]], boot_path: str, name: str,
    consent: Optional[RecreateConsent], *, run: Runner = run_tool,
    mountinfo: Callable[[], str] = read_mountinfo,
    block: Callable[[str], bool] = is_block_device,
    prepare: Callable[[Path], None] = _prepare_mountpoint,
    live: Callable[[Area], bool] = live_partition_ok,
    ext4_options: Optional[Callable[[str], frozenset[str]]] = None,
    mount_root: Path = MOUNT_ROOT,
) -> str:
    """D185-4: re-create the file system inside one failed area. Returns its device.

    Allowed only when, on the identified boot disk:
    - the owner consented for exactly this area, boot disk path and disk
      signature (shared by every stick of one release, see RecreateConsent);
    - the partition is still that disk's own partition in its place, next to
      the intact system partition (usb_layout.area_partition);
    - the device is, right now, that partition of that disk (live_partition_ok),
      checked again immediately before mkfs;
    - the area failed its check: either usb_layout reports it damaged, or its
      file system fails e2fsck -n, and fails it again after one read-only
      journal-replay mount (also when ext4 refused that mount);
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
    signature = L.table_signature(blockdevices, boot_path)
    if not signature or consent.signature != signature:
        raise AreaError(E_NO_CONSENT)
    target = Area(name, device, mount_root / name, boot_path, signature)
    if not block(device):
        raise AreaError(E_NOT_BLOCK_DEVICE)
    if not live(target):
        raise AreaError(E_DEVICE_CHANGED)
    if _device_mounted(device, parse_mountinfo(mountinfo())):
        raise AreaError(E_ALREADY_MOUNTED)
    resolved = L.resolve(blockdevices, boot_path)
    if resolved.layout == L.LAYOUT_DAMAGED and _REASONS[name] in resolved.reasons:
        pass  # the file system or label is gone; the partition shape is intact
    elif resolved.layout in (L.LAYOUT_FULL, L.LAYOUT_DAMAGED):
        if check(target, run=run, mountinfo=mountinfo, block=block) or _healthy_after_replay(
                target, run=run, mountinfo=mountinfo, block=block, prepare=prepare, live=live,
                ext4_options=ext4_options or read_ext4_options):
            raise AreaError(E_AREA_HEALTHY)
    else:
        raise AreaError(E_RECREATE_NOT_ALLOWED)
    # The last moment before anything is written: the same device, unmounted.
    if not live(target):
        raise AreaError(E_DEVICE_CHANGED)
    if _device_mounted(device, parse_mountinfo(mountinfo())):
        raise AreaError(E_ALREADY_MOUNTED)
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
    ext4_options: Optional[Callable[[str], frozenset[str]]] = None,
) -> Iterator[int]:
    """A descriptor for the mounted area's root, proven to be that mount.

    The journal mode is proven again here, so a mount made by anything but
    mount() (journal-less, or another default data= mode) is never used.
    """
    entry = _mounted_at(target.mountpoint, parse_mountinfo(mountinfo()))
    if entry is None or not _verified(entry, target):
        raise AreaError(E_NOT_MOUNTED)
    if MOUNT_DATA not in (ext4_options or read_ext4_options)(target.device):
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
        # Random, never the PID: a kiosk's PID repeats every boot, and a name
        # left by a power cut must never block the next write (O_EXCL).
        temporary = f".{name}.{secrets.token_hex(8)}.tmp"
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
        except OSError as exc:
            try:
                os.unlink(temporary, dir_fd=fd)
            except OSError:
                pass
            raise AreaError(E_IO) from exc
        try:
            os.fsync(fd)
        except OSError as exc:
            # The new file is in place, but a power cut could still undo the rename.
            raise AreaError(E_WRITTEN_NOT_DURABLE) from exc


def clean_temporary(target: Area, *, mountinfo: Callable[[], str] = read_mountinfo) -> int:
    """Remove write_file temporaries left by a power cut. Returns how many."""
    removed = 0
    with area_directory(target, mountinfo=mountinfo) as fd:
        try:
            names = os.listdir(fd)
        except OSError as exc:
            raise AreaError(E_IO) from exc
        for entry in names:
            if not _TEMPORARY_RE.fullmatch(entry):
                continue
            try:
                info = os.stat(entry, dir_fd=fd, follow_symlinks=False)
                if stat.S_ISREG(info.st_mode):
                    os.unlink(entry, dir_fd=fd)
                    removed += 1
            except OSError as exc:
                raise AreaError(E_IO) from exc
        if removed:
            try:
                os.fsync(fd)
            except OSError as exc:
                raise AreaError(E_IO) from exc
    return removed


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
