# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only Computer check (Notion Ref 189).

The check looks at this computer and says what it found: CPU, firmware
mode, Secure Boot, TPM, memory, power, network hardware and the disks
that discovery already found. Decisions: docs/decisions/computer-check.md
and docs/decisions/refs-184-198-decisions.md (D189-1..5).

Rules this module keeps (computer-check.md §7):

1. It only reads. Every file is opened read-only, with no following of
   symlinks at the leaf, and with a small size limit. It never writes an
   EFI variable, never loads a module and never runs a command.
2. It never changes which disks are selectable. ``safety.py`` stays the
   only owner of eligibility; this module only counts discovery's result.
3. It never authorizes anything. A result is information for choosing.
4. "Could not check" is its own state and is never a pass. An unreadable
   item blocks only the choices that need it (D189-3); the plain erase is
   never blocked by the check.
5. Results hold no identifiers: no serials, no model names, no addresses.
"""

from __future__ import annotations

import errno
import os
import stat
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional, Sequence

SCHEMA = "beamo-computer-check/1"

PASSED = "pass"
WARNING = "warning"
FAIL = "fail"
UNAVAILABLE = "unavailable"
NOT_APPLICABLE = "not_applicable"
STATES = frozenset({PASSED, WARNING, FAIL, UNAVAILABLE, NOT_APPLICABLE})

CPU = "cpu"
FIRMWARE = "firmware"
SECURE_BOOT = "secure_boot"
TPM = "tpm"
MEMORY = "memory"
POWER = "power"
NETWORK = "network"
DISKS = "disks"
ITEM_ORDER = (CPU, FIRMWARE, SECURE_BOOT, TPM, MEMORY, POWER, NETWORK, DISKS)

# Values are fixed tokens, never text read from the computer.
CPU_X86_64 = "x86_64"
CPU_OTHER = "other"
FIRMWARE_UEFI = "uefi"
FIRMWARE_BIOS = "bios"
SB_ON = "on"
SB_OFF = "off"
SB_SETUP_MODE = "setup_mode"
SB_UNSUPPORTED = "unsupported"
TPM_2 = "2.0"
TPM_1_2 = "1.2"
TPM_NONE = "none"
MEMORY_OK = "4gb_or_more"
MEMORY_LOW = "below_4gb"
POWER_MAINS = "mains"
POWER_BATTERY = "battery"
NET_ETHERNET = "ethernet"
NET_WIFI = "wifi"
NET_NONE = "none"
UNKNOWN = "unknown"

EFI_GLOBAL = "8be4df61-93ca-11d2-aa0d-00e098032b8c"
SECURE_BOOT_VAR = f"SecureBoot-{EFI_GLOBAL}"
SETUP_MODE_VAR = f"SetupMode-{EFI_GLOBAL}"

# Windows 11 minimums that can be read offline (D189-1). Microsoft asks for
# 4 GB of memory. The kernel's MemTotal leaves out firmware and graphics
# reservations, so a 4 GB computer reports about 3.4-3.9 GiB; 3.25 GiB is
# the floor that still separates 4 GB computers from 2 and 3 GB ones.
WINDOWS11_MEMORY_FLOOR_BYTES = 3_489_660_928  # 3.25 GiB
WINDOWS11_DISK_BYTES = 64_000_000_000

# Windows 11 suitability reasons. Fixed codes; the UI owns the words.
REASON_CPU = "needs_64bit_cpu"
REASON_UEFI = "needs_uefi"
REASON_SECURE_BOOT = "needs_secure_boot_capable"
REASON_TPM = "needs_tpm_2"
REASON_MEMORY = "needs_4gb_memory"
REASON_DISK = "needs_64gb_disk"
REASON_SECURE_BOOT_ON = "needs_secure_boot_off"
REASON_CANNOT_CHECK = "cannot_check_"  # + item key
NOTE_CPU_LIST = "cpu_model_list_not_checked"

MAX_READ = 4096


@dataclass(frozen=True)
class Item:
    key: str
    state: str
    value: str

    def __post_init__(self) -> None:
        if self.key not in ITEM_ORDER or self.state not in STATES:
            raise ValueError("unknown computer check item or state")


@dataclass(frozen=True)
class Check:
    items: tuple[Item, ...]
    schema: str = SCHEMA

    def item(self, key: str) -> Item:
        for item in self.items:
            if item.key == key:
                return item
        raise KeyError(key)


@dataclass(frozen=True)
class Suitability:
    allowed: bool
    reasons: tuple[str, ...] = ()
    notes: tuple[str, ...] = ()


def _read_small(path: Path, limit: int = MAX_READ) -> bytes:
    """Read a small regular or sysfs file read-only. Raises OSError."""
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_CLOEXEC", 0)
    flags |= getattr(os, "O_NONBLOCK", 0)
    fd = os.open(path, flags)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise OSError(errno.EINVAL, "not a regular file")
        data = os.read(fd, limit + 1)
    finally:
        os.close(fd)
    if len(data) > limit:
        raise OSError(errno.EFBIG, "file larger than expected")
    return data


def _read_text(path: Path) -> str:
    return _read_small(path).decode("ascii", "strict").strip()


def read_cpu(machine: Optional[str] = None) -> Item:
    """64-bit x86. A running x86_64 kernel proves a 64-bit x86 CPU."""
    if machine is None:
        try:
            machine = os.uname().machine
        except (AttributeError, OSError):
            machine = ""
    if not machine:
        return Item(CPU, UNAVAILABLE, UNKNOWN)
    if machine == "x86_64":
        return Item(CPU, PASSED, CPU_X86_64)
    return Item(CPU, FAIL, CPU_OTHER)


def read_firmware(root: Path = Path("/")) -> Item:
    """UEFI when the kernel exposes /sys/firmware/efi; this is also the boot mode."""
    try:
        if (root / "sys/firmware/efi").is_dir():
            return Item(FIRMWARE, PASSED, FIRMWARE_UEFI)
        if (root / "sys/firmware").is_dir():
            return Item(FIRMWARE, WARNING, FIRMWARE_BIOS)
    except OSError:
        pass
    return Item(FIRMWARE, UNAVAILABLE, UNKNOWN)


def _efi_bool(path: Path) -> Optional[int]:
    """Byte 4 of an efivarfs boolean (4 attribute bytes, then the value)."""
    data = _read_small(path, 64)
    if len(data) != 5 or data[4] not in (0, 1):
        raise ValueError("malformed EFI boolean variable")
    return data[4]


def read_secure_boot(root: Path = Path("/"), firmware: Optional[Item] = None) -> Item:
    firmware = firmware or read_firmware(root)
    if firmware.value == FIRMWARE_BIOS:
        return Item(SECURE_BOOT, NOT_APPLICABLE, SB_UNSUPPORTED)
    if firmware.value != FIRMWARE_UEFI:
        return Item(SECURE_BOOT, UNAVAILABLE, UNKNOWN)
    efivars = root / "sys/firmware/efi/efivars"
    try:
        if not efivars.is_dir():
            return Item(SECURE_BOOT, UNAVAILABLE, UNKNOWN)
        try:
            enabled = _efi_bool(efivars / SECURE_BOOT_VAR)
        except FileNotFoundError:
            # UEFI firmware without the variable has no Secure Boot.
            return Item(SECURE_BOOT, WARNING, SB_UNSUPPORTED)
        if enabled == 1:
            return Item(SECURE_BOOT, PASSED, SB_ON)
        try:
            setup = _efi_bool(efivars / SETUP_MODE_VAR)
        except FileNotFoundError:
            setup = 0
        return Item(SECURE_BOOT, PASSED, SB_SETUP_MODE if setup == 1 else SB_OFF)
    except (OSError, ValueError, UnicodeError):
        return Item(SECURE_BOOT, UNAVAILABLE, UNKNOWN)


def read_tpm(root: Path = Path("/")) -> Item:
    tpm_class = root / "sys/class/tpm"
    try:
        if not tpm_class.is_dir():
            return Item(TPM, WARNING, TPM_NONE)
        devices = sorted(p for p in tpm_class.iterdir() if p.name.startswith("tpm"))
    except OSError:
        return Item(TPM, UNAVAILABLE, UNKNOWN)
    if not devices:
        return Item(TPM, WARNING, TPM_NONE)
    versions = set()
    try:
        for device in devices:
            version_file = device / "tpm_version_major"
            if version_file.exists():
                versions.add(_read_text(version_file))
            elif (device / "caps").exists():
                versions.add("1")  # only TPM 1.2 devices expose "caps"
            else:
                return Item(TPM, UNAVAILABLE, UNKNOWN)
    except (OSError, UnicodeError):
        return Item(TPM, UNAVAILABLE, UNKNOWN)
    if "2" in versions:
        return Item(TPM, PASSED, TPM_2)
    if versions == {"1"}:
        return Item(TPM, WARNING, TPM_1_2)
    return Item(TPM, UNAVAILABLE, UNKNOWN)


def read_memory(root: Path = Path("/")) -> Item:
    try:
        text = _read_small(root / "proc/meminfo", 16384).decode("ascii", "strict")
    except (OSError, UnicodeError):
        return Item(MEMORY, UNAVAILABLE, UNKNOWN)
    for line in text.splitlines():
        if line.startswith("MemTotal:"):
            parts = line.split()
            if len(parts) == 3 and parts[1].isdigit() and parts[2] == "kB":
                total = int(parts[1]) * 1024
                if total >= WINDOWS11_MEMORY_FLOOR_BYTES:
                    return Item(MEMORY, PASSED, MEMORY_OK)
                return Item(MEMORY, WARNING, MEMORY_LOW)
            break
    return Item(MEMORY, UNAVAILABLE, UNKNOWN)


def read_power_item(root: Path = Path("/")) -> Item:
    from beamo_wipe.power import read_power

    try:
        status = read_power(root / "sys/class/power_supply")
    except Exception:  # power telemetry is never a gate
        return Item(POWER, UNAVAILABLE, UNKNOWN)
    if status.ac is True:
        return Item(POWER, PASSED, POWER_MAINS)
    if status.ac is False and status.batteries:
        return Item(POWER, WARNING, POWER_BATTERY)
    # No power supply readings prove neither a desktop nor wall power: a
    # laptop whose readings are missing must not pass.
    return Item(POWER, UNAVAILABLE, UNKNOWN)


# PCI class codes (class, subclass): 0x0200 Ethernet, 0x0280 other network
# controller, which is how PCI Wi-Fi cards report themselves.
_PCI_NETWORK_KINDS = (("0x0200", NET_ETHERNET), ("0x0280", NET_WIFI))


def _hardware_network_kinds(root: Path) -> set[str]:
    """Network hardware visible outside any network namespace.

    The kiosk runs with PrivateNetwork=yes, so its /sys/class/net holds only
    loopback. PCI devices and Wi-Fi radios (ieee80211 phys) are still listed.
    """
    kinds: set[str] = set()
    try:
        if any(True for _ in (root / "sys/class/ieee80211").iterdir()):
            kinds.add(NET_WIFI)
    except OSError:
        pass
    try:
        devices = sorted((root / "sys/bus/pci/devices").iterdir())
    except OSError:
        return kinds
    for device in devices:
        try:
            pci_class = _read_text(device / "class").lower()
        except (OSError, UnicodeError):
            continue
        for prefix, kind in _PCI_NETWORK_KINDS:
            if pci_class.startswith(prefix):
                kinds.add(kind)
    return kinds


def read_network(root: Path = Path("/")) -> Item:
    """Physical Ethernet and Wi-Fi hardware. Names and addresses are not kept."""
    net = root / "sys/class/net"
    try:
        interfaces = sorted(net.iterdir())
    except OSError:
        interfaces = []
    kinds = _hardware_network_kinds(root)
    visible_non_loopback = False
    try:
        for interface in interfaces:
            if interface.name == "lo":
                continue
            visible_non_loopback = True
            if not (interface / "device").exists():
                continue  # virtual interfaces have no device
            if (interface / "wireless").exists() or (interface / "phy80211").exists():
                kinds.add(NET_WIFI)
            elif _read_text(interface / "type") == "1":
                kinds.add(NET_ETHERNET)
    except (OSError, UnicodeError):
        return Item(NETWORK, UNAVAILABLE, UNKNOWN)
    if kinds:
        return Item(NETWORK, PASSED, ",".join(sorted(kinds)))
    if visible_non_loopback:
        # This view holds real interfaces, none of them hardware.
        return Item(NETWORK, WARNING, NET_NONE)
    # Only loopback is visible, as in the kiosk's private network namespace:
    # a USB adapter could be present but unseen, so this is not "none".
    return Item(NETWORK, UNAVAILABLE, UNKNOWN)


def disks_item(selectable_sizes: Optional[Sequence[int]]) -> Item:
    """Counts discovery's selectable disks; never changes eligibility."""
    if selectable_sizes is None:
        return Item(DISKS, UNAVAILABLE, UNKNOWN)
    count = len(selectable_sizes)
    if count == 0:
        return Item(DISKS, WARNING, "0")
    return Item(DISKS, PASSED, str(count))


def run(
    root: Path = Path("/"),
    *,
    machine: Optional[str] = None,
    selectable_sizes: Optional[Sequence[int]] = None,
) -> Check:
    """Take one read-only check. ``selectable_sizes`` is discovery's result."""
    firmware = read_firmware(root)
    return Check(items=(
        read_cpu(machine),
        firmware,
        read_secure_boot(root, firmware),
        read_tpm(root),
        read_memory(root),
        read_power_item(root),
        read_network(root),
        disks_item(selectable_sizes),
    ))


def _cannot(key: str) -> str:
    return REASON_CANNOT_CHECK + key


def windows11(check: Check, disk_sizes: Optional[Iterable[int]] = None) -> Suitability:
    """D189-1: block Windows 11 when an offline-readable minimum is missing.

    ``disk_sizes`` are the sizes of the disks the owner could install to.
    None means the disk is chosen later; the disk minimum is then checked
    when it is chosen, and is not reported here.
    """
    reasons: list[str] = []
    cpu = check.item(CPU)
    if cpu.state == UNAVAILABLE:
        reasons.append(_cannot(CPU))
    elif cpu.value != CPU_X86_64:
        reasons.append(REASON_CPU)
    firmware = check.item(FIRMWARE)
    if firmware.state == UNAVAILABLE:
        reasons.append(_cannot(FIRMWARE))
    elif firmware.value != FIRMWARE_UEFI:
        reasons.append(REASON_UEFI)
    secure_boot = check.item(SECURE_BOOT)
    if firmware.value == FIRMWARE_UEFI:
        if secure_boot.state == UNAVAILABLE:
            reasons.append(_cannot(SECURE_BOOT))
        elif secure_boot.value not in (SB_ON, SB_OFF, SB_SETUP_MODE):
            reasons.append(REASON_SECURE_BOOT)
    tpm = check.item(TPM)
    if tpm.state == UNAVAILABLE:
        reasons.append(_cannot(TPM))
    elif tpm.value != TPM_2:
        reasons.append(REASON_TPM)
    memory = check.item(MEMORY)
    if memory.state == UNAVAILABLE:
        reasons.append(_cannot(MEMORY))
    elif memory.value != MEMORY_OK:
        reasons.append(REASON_MEMORY)
    if disk_sizes is not None and not any(size >= WINDOWS11_DISK_BYTES for size in disk_sizes):
        reasons.append(REASON_DISK)
    return Suitability(allowed=not reasons, reasons=tuple(reasons), notes=(NOTE_CPU_LIST,))


def linux(
    check: Check,
    *,
    secure_boot_signed: bool,
    needs_4gb_memory: bool = False,
    disk_sizes: Optional[Iterable[int]] = None,
    min_disk_bytes: int = 0,
) -> Suitability:
    """A catalog Linux entry: an unsigned one is blocked while Secure Boot is on (L12, D3)."""
    reasons: list[str] = []
    cpu = check.item(CPU)
    if cpu.state == UNAVAILABLE:
        reasons.append(_cannot(CPU))
    elif cpu.value != CPU_X86_64:
        reasons.append(REASON_CPU)
    if not secure_boot_signed:
        secure_boot = check.item(SECURE_BOOT)
        if secure_boot.state == UNAVAILABLE:
            reasons.append(_cannot(SECURE_BOOT))
        elif secure_boot.value == SB_ON:
            reasons.append(REASON_SECURE_BOOT_ON)
    if needs_4gb_memory:
        memory = check.item(MEMORY)
        if memory.state == UNAVAILABLE:
            reasons.append(_cannot(MEMORY))
        elif memory.value != MEMORY_OK:
            reasons.append(REASON_MEMORY)
    if min_disk_bytes and disk_sizes is not None:
        if not any(size >= min_disk_bytes for size in disk_sizes):
            reasons.append(REASON_DISK)
    return Suitability(allowed=not reasons, reasons=tuple(reasons))


def report_items(check: Check) -> tuple[tuple[str, str], ...]:
    """D189-5: item states only, in a fixed order, with no identifiers."""
    return tuple((item.key, item.state) for item in check.items)


_MARKER_FW = {FIRMWARE_UEFI: "UEFI", FIRMWARE_BIOS: "BIOS"}
_MARKER_SB = {SB_ON: "ON", SB_OFF: "OFF", SB_SETUP_MODE: "SETUP", SB_UNSUPPORTED: "NA"}
_MARKER_TPM = {TPM_2: "2", TPM_1_2: "1", TPM_NONE: "NONE"}
_MARKER_MEM = {MEMORY_OK: "OK", MEMORY_LOW: "LOW"}


def serial_marker(check: Check) -> str:
    """One fixed-vocabulary QEMU marker, e.g. BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_NONE_MEM_LOW_W11_NO.

    W11 reflects the firmware and memory minimums only; the disk minimum is
    checked when a disk is chosen.
    """
    fw = _MARKER_FW.get(check.item(FIRMWARE).value, "UNKNOWN")
    sb = _MARKER_SB.get(check.item(SECURE_BOOT).value, "UNKNOWN")
    tpm = _MARKER_TPM.get(check.item(TPM).value, "UNKNOWN")
    mem = _MARKER_MEM.get(check.item(MEMORY).value, "UNKNOWN")
    w11 = "HW" if windows11(check).allowed else "NO"
    return f"BEAMO_WIPE_CHECK_FW_{fw}_SB_{sb}_TPM_{tpm}_MEM_{mem}_W11_{w11}"


def main() -> int:
    """Print the check's serial marker. The live kiosk writes it to the QEMU serial port."""
    try:
        print(serial_marker(run()))
    except Exception:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
