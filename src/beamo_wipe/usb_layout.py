# SPDX-License-Identifier: GPL-3.0-or-later
"""The Beamo USB layout and its reserved areas (Notion Ref 185).

Decisions: docs/decisions/usb-16gb-layout.md and
docs/decisions/refs-184-198-decisions.md (D185-1..4, amended L3).

There are two images from one build (D185-1):

- the **system image**: one active FAT32 partition, exactly as before;
- the **full-layout image**: the same partition 1 bytes, plus an ext4
  journey-state area (partition 2) and an ext4 OS cache (partition 3),
  ending at 14 000 MiB.

The reserved areas are found only through the boot disk that discovery
already identified: they must be partitions 2 and 3 of that disk, with
the expected MBR type, file system, label, start, size and PARTUUID. They are
never looked up by label anywhere else (an internal disk could carry a
``BEAMO_CACHE`` label). If anything does not match, the areas are not
used; erasing still works exactly as before.

This module only reads lsblk data that discovery already collected, plus
each boot-disk partition's start sector from sysfs when lsblk did not give
it. It never mounts, writes or changes a partition table. Mounting and the
D185-4 re-create live in usb_areas.py.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, Optional, Sequence

MIB = 1024 * 1024
SECTOR = 512

SYSTEM_START = 1 * MIB
SYSTEM_BYTES = 2047 * MIB
SYSTEM_IMAGE_BYTES = SYSTEM_START + SYSTEM_BYTES  # 2 GiB
STATE_START = 2048 * MIB
STATE_BYTES = 256 * MIB
CACHE_START = STATE_START + STATE_BYTES  # 2304 MiB
LAYOUT_END = 14000 * MIB
CACHE_BYTES = LAYOUT_END - CACHE_START  # 11 696 MiB

SYSTEM_LABEL = "BEAMO_WIPE"
STATE_LABEL = "BEAMO_STATE"
CACHE_LABEL = "BEAMO_CACHE"
TYPE_FAT32_LBA = 0x0C
TYPE_LINUX = 0x83

LAYOUT_FULL = "full"
LAYOUT_SYSTEM_ONLY = "system_only"
LAYOUT_DAMAGED = "damaged"
LAYOUT_UNKNOWN = "unknown"

# Reasons are fixed codes; they never carry text read from a device.
REASON_NO_BOOT_DISK = "boot_disk_not_identified"
REASON_BOOT_DISK_MISSING = "boot_disk_not_in_inventory"
REASON_UNEXPECTED_PARTITIONS = "unexpected_partitions"
REASON_SYSTEM_PARTITION = "system_partition_unexpected"
REASON_STATE = "state_area_unexpected"
REASON_CACHE = "cache_area_unexpected"


@dataclass(frozen=True)
class PartitionSpec:
    number: int
    label: str
    mbr_type: int
    start: int
    size: int
    fstype: str


# The reserved areas' ext4 format, shared by the image builder and the
# D185-4 re-create (usb_areas.py) so both make the same file system.
EXT4_FEATURES = (
    "none,has_journal,ext_attr,resize_inode,dir_index,filetype,extent,flex_bg,"
    "sparse_super,large_file,huge_file,dir_nlink,extra_isize,64bit,metadata_csum"
)
EXT4_CACHE_BYTES_PER_INODE = 4 * MIB

SYSTEM = PartitionSpec(1, SYSTEM_LABEL, TYPE_FAT32_LBA, SYSTEM_START, SYSTEM_BYTES, "vfat")
STATE = PartitionSpec(2, STATE_LABEL, TYPE_LINUX, STATE_START, STATE_BYTES, "ext4")
CACHE = PartitionSpec(3, CACHE_LABEL, TYPE_LINUX, CACHE_START, CACHE_BYTES, "ext4")
FULL_LAYOUT = (SYSTEM, STATE, CACHE)


@dataclass(frozen=True)
class Areas:
    layout: str
    state: Optional[str] = None
    cache: Optional[str] = None
    reasons: tuple[str, ...] = ()
    # The boot disk's MBR signature (PARTUUID prefix) when the areas are its own.
    signature: Optional[str] = None

    @property
    def usable(self) -> bool:
        return self.layout == LAYOUT_FULL and bool(self.state and self.cache and self.signature)


def _text(node: Dict[str, Any], key: str) -> str:
    value = node.get(key)
    return value.strip() if isinstance(value, str) else ""


def _size(node: Dict[str, Any]) -> Optional[int]:
    value = node.get("size")
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.isdigit():
        return int(value)
    return None


def _mbr_type(node: Dict[str, Any]) -> Optional[int]:
    raw = _text(node, "parttype").lower()
    if not raw.startswith("0x"):
        return None  # GPT GUIDs and empty values are not this layout
    try:
        return int(raw, 16)
    except ValueError:
        return None


def _partuuid_parts(node: Dict[str, Any]) -> Optional[tuple[str, int]]:
    """MBR PARTUUIDs are "<disk signature>-<two-digit partition number>"."""
    raw = _text(node, "partuuid").lower()
    signature, sep, number = raw.rpartition("-")
    if not sep or len(signature) != 8 or len(number) != 2 or not number.isdigit():
        return None
    if any(c not in "0123456789abcdef" for c in signature):
        return None
    return signature, int(number)


SYS_BLOCK = Path("/sys/class/block")
_KERNEL_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")


def sysfs_start(node: Dict[str, Any], *, sys_block: Path = SYS_BLOCK) -> Optional[int]:
    """A partition's start in bytes: lsblk's ``start`` (sectors) or sysfs ``start``."""
    if "start" in node:  # lsblk gave the column: it alone counts
        value = node["start"]
        if isinstance(value, str) and value.isdigit():
            return int(value) * SECTOR
        if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
            return value * SECTOR
        return None
    name = _text(node, "name")
    if not _KERNEL_NAME.fullmatch(name):
        return None
    try:
        raw = (sys_block / name / "start").read_text(encoding="ascii").strip()
    except (OSError, UnicodeDecodeError):
        return None
    return int(raw) * SECTOR if raw.isdigit() else None


StartOf = Callable[[Dict[str, Any]], Optional[int]]


def _path(node: Dict[str, Any]) -> str:
    return _text(node, "path") or (f"/dev/{_text(node, 'name')}" if _text(node, "name") else "")


def _find_disk(blockdevices: Iterable[Dict[str, Any]], boot_path: str) -> Optional[Dict[str, Any]]:
    for node in blockdevices:
        if not isinstance(node, dict):
            continue
        if _path(node) == boot_path and _text(node, "type").lower() == "disk":
            return node
    return None


def _shape_ok(node: Dict[str, Any], spec: PartitionSpec, start_of: StartOf) -> bool:
    """Where the partition is: type, start and size. A moved partition is not ours."""
    return _mbr_type(node) == spec.mbr_type and start_of(node) == spec.start and _size(node) == spec.size


def _identity_ok(node: Dict[str, Any], spec: PartitionSpec, signature: str) -> bool:
    """Which partition it is: a partition of this disk with its own entry number."""
    return _text(node, "type").lower() == "part" and _partuuid_parts(node) == (signature, spec.number)


def _matches(node: Dict[str, Any], spec: PartitionSpec, signature: str, start_of: StartOf) -> bool:
    return (
        _identity_ok(node, spec, signature)
        and _shape_ok(node, spec, start_of)
        and _text(node, "fstype").lower() == spec.fstype
        and _text(node, "label") == spec.label
    )


def resolve(blockdevices: Sequence[Dict[str, Any]], boot_path: Optional[str], *,
            start_of: StartOf = sysfs_start) -> Areas:
    """Classify the identified boot disk's layout. Reads lsblk data and sysfs only."""
    if not boot_path:
        return Areas(LAYOUT_UNKNOWN, reasons=(REASON_NO_BOOT_DISK,))
    disk = _find_disk(blockdevices, boot_path)
    if disk is None:
        return Areas(LAYOUT_UNKNOWN, reasons=(REASON_BOOT_DISK_MISSING,))
    children = [c for c in disk.get("children") or () if isinstance(c, dict)]
    numbered: dict[int, Dict[str, Any]] = {}
    for child in children:
        ids = _partuuid_parts(child)
        if ids is None or ids[1] in numbered:
            return Areas(LAYOUT_UNKNOWN, reasons=(REASON_UNEXPECTED_PARTITIONS,))
        numbered[ids[1]] = child
    system = numbered.get(1)
    if system is None:
        return Areas(LAYOUT_UNKNOWN, reasons=(REASON_SYSTEM_PARTITION,))
    signature = (_partuuid_parts(system) or ("", 0))[0]
    if not _matches(system, SYSTEM, signature, start_of):
        return Areas(LAYOUT_UNKNOWN, reasons=(REASON_SYSTEM_PARTITION,))
    if set(numbered) == {1}:
        return Areas(LAYOUT_SYSTEM_ONLY)
    if set(numbered) != {1, 2, 3}:
        return Areas(LAYOUT_UNKNOWN, reasons=(REASON_UNEXPECTED_PARTITIONS,))
    reasons = []
    state = numbered[2]
    cache = numbered[3]
    # A damaged area is still this disk's own partition (lsblk type "part",
    # this disk's signature and its entry number) in its place (MBR type,
    # start, size), but lost its file system or label, for example after a
    # format in Windows. D185-4 allows re-creating the file system inside
    # that partition only, so anything less certain is unknown, never damaged.
    for node, spec, reason in ((state, STATE, REASON_STATE), (cache, CACHE, REASON_CACHE)):
        if not _matches(node, spec, signature, start_of):
            reasons.append(reason)
    if reasons:
        ours = all(_identity_ok(node, spec, signature) and _shape_ok(node, spec, start_of)
                   for node, spec in ((state, STATE), (cache, CACHE)))
        if ours:
            return Areas(LAYOUT_DAMAGED, reasons=tuple(reasons), signature=signature)
        return Areas(LAYOUT_UNKNOWN, reasons=tuple(reasons))
    return Areas(LAYOUT_FULL, state=_path(state), cache=_path(cache), signature=signature)


def table_signature(blockdevices: Sequence[Dict[str, Any]], boot_path: Optional[str]) -> Optional[str]:
    """The identified boot disk's MBR signature, from partition 1's PARTUUID."""
    disk = _find_disk(blockdevices, boot_path) if boot_path else None
    for child in (disk or {}).get("children") or ():
        ids = _partuuid_parts(child) if isinstance(child, dict) else None
        if ids is not None and ids[1] == SYSTEM.number:
            return ids[0]
    return None


def area_partition(
    blockdevices: Sequence[Dict[str, Any]], boot_path: Optional[str], spec: PartitionSpec, *,
    start_of: StartOf = sysfs_start,
) -> Optional[str]:
    """Path of reserved partition ``spec`` on the identified boot disk, by shape only.

    Used by the D185-4 re-create, whose target has lost its file system.
    The partition must still be provably this disk's own partition in its
    place, exactly as ``resolve`` requires for "damaged": lsblk type "part",
    this disk's signature and its entry number, MBR type, start and exact size.
    Partition 1 must still be the intact system partition of the same table.
    File system and label are not required. Partition 1 is never returned.
    """
    if spec.number == SYSTEM.number or spec not in (STATE, CACHE) or not boot_path:
        return None
    disk = _find_disk(blockdevices, boot_path)
    if disk is None:
        return None
    numbered: dict[int, Dict[str, Any]] = {}
    for child in (c for c in disk.get("children") or () if isinstance(c, dict)):
        ids = _partuuid_parts(child)
        if ids is None or ids[1] in numbered:
            return None
        numbered[ids[1]] = child
    if set(numbered) != {1, 2, 3}:
        return None
    system, node = numbered[1], numbered[spec.number]
    signature = (_partuuid_parts(system) or ("", 0))[0]
    if not (
        _matches(system, SYSTEM, signature, start_of)
        and _identity_ok(node, spec, signature)
        and _shape_ok(node, spec, start_of)
    ):
        return None
    path = _path(node)
    return path if path.startswith("/dev/") and path != _path(system) else None


MARKERS = {
    LAYOUT_FULL: "BEAMO_WIPE_USB_LAYOUT_FULL",
    LAYOUT_SYSTEM_ONLY: "BEAMO_WIPE_USB_LAYOUT_SYSTEM",
    LAYOUT_DAMAGED: "BEAMO_WIPE_USB_LAYOUT_DAMAGED",
    LAYOUT_UNKNOWN: "BEAMO_WIPE_USB_LAYOUT_UNKNOWN",
}


def main() -> int:
    """Print the live boot disk's layout marker (the kiosk sends it to QEMU)."""
    try:
        from beamo_wipe import discover

        payload = discover.run_lsblk()
        blockdevices = payload.get("blockdevices") or []
        boot_path = discover.identify_boot_path(
            blockdevices,
            mount_sources=discover.read_mount_sources(),
            cmdline=discover.read_cmdline(),
            require_device_link=True,
        )
        print(MARKERS[resolve(blockdevices, boot_path).layout])
    except Exception:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
