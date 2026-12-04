# SPDX-License-Identifier: GPL-3.0-or-later
"""Notion Ref 189: the read-only Computer check (computer-check.md, D189-1..5)."""

from __future__ import annotations

import inspect
import itertools
import os
import subprocess
from pathlib import Path

import pytest

from beamo_wipe import computer_check as cc
from beamo_wipe.diagnostics import SERIAL_MARKER_RE

EFI = cc.EFI_GLOBAL


def write(path: Path, data: bytes | str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode("ascii") if isinstance(data, str) else data)
    return path


def efi_bool(value: int) -> bytes:
    return b"\x06\x00\x00\x00" + bytes([value])


def uefi_tree(root: Path, *, secure_boot: int | None = 1, setup_mode: int | None = 0) -> Path:
    efivars = root / "sys/firmware/efi/efivars"
    efivars.mkdir(parents=True)
    if secure_boot is not None:
        write(efivars / cc.SECURE_BOOT_VAR, efi_bool(secure_boot))
    if setup_mode is not None:
        write(efivars / cc.SETUP_MODE_VAR, efi_bool(setup_mode))
    return root


def bios_tree(root: Path) -> Path:
    (root / "sys/firmware").mkdir(parents=True)
    return root


def tpm(root: Path, *, version: str | None = "2", caps: bool = False, name: str = "tpm0") -> None:
    device = root / "sys/class/tpm" / name
    device.mkdir(parents=True)
    if version is not None:
        write(device / "tpm_version_major", version + "\n")
    if caps:
        write(device / "caps", "TCG version: 1.2\n")


def meminfo(root: Path, kib: int) -> None:
    write(root / "proc/meminfo", f"MemTotal:       {kib} kB\nMemFree:        1000 kB\n")


def ac(root: Path, online: str = "1") -> None:
    write(root / "sys/class/power_supply/AC/uevent", f"POWER_SUPPLY_TYPE=Mains\nPOWER_SUPPLY_ONLINE={online}\n")


def battery(root: Path, capacity: int = 50) -> None:
    write(
        root / "sys/class/power_supply/BAT0/uevent",
        f"POWER_SUPPLY_TYPE=Battery\nPOWER_SUPPLY_PRESENT=1\nPOWER_SUPPLY_CAPACITY={capacity}\n",
    )


def interface(root: Path, name: str, *, wireless: bool = False, kind: str = "1", device: bool = True) -> None:
    folder = root / "sys/class/net" / name
    folder.mkdir(parents=True)
    write(folder / "type", kind + "\n")
    if device:
        (folder / "device").mkdir()
    if wireless:
        (folder / "wireless").mkdir()


def full_windows11_pc(root: Path) -> Path:
    uefi_tree(root)
    tpm(root)
    meminfo(root, 8 * 1024 * 1024)
    ac(root)
    interface(root, "lo", device=False, kind="772")
    interface(root, "enp1s0")
    interface(root, "wlp2s0", wireless=True)
    return root


# --- readers -----------------------------------------------------------------


def test_cpu_states():
    assert cc.read_cpu("x86_64") == cc.Item(cc.CPU, cc.PASSED, cc.CPU_X86_64)
    assert cc.read_cpu("aarch64") == cc.Item(cc.CPU, cc.FAIL, cc.CPU_OTHER)
    assert cc.read_cpu("") == cc.Item(cc.CPU, cc.UNAVAILABLE, cc.UNKNOWN)


def test_firmware_modes(tmp_path):
    assert cc.read_firmware(uefi_tree(tmp_path / "u")).value == cc.FIRMWARE_UEFI
    assert cc.read_firmware(bios_tree(tmp_path / "b")).value == cc.FIRMWARE_BIOS
    missing = cc.read_firmware(tmp_path / "nothing")
    assert (missing.state, missing.value) == (cc.UNAVAILABLE, cc.UNKNOWN)


@pytest.mark.parametrize(
    ("secure_boot", "setup_mode", "expected"),
    [
        (1, 0, (cc.PASSED, cc.SB_ON)),
        (1, 1, (cc.PASSED, cc.SB_ON)),
        (0, 0, (cc.PASSED, cc.SB_OFF)),
        (0, None, (cc.PASSED, cc.SB_OFF)),
        (0, 1, (cc.PASSED, cc.SB_SETUP_MODE)),
        (None, None, (cc.WARNING, cc.SB_UNSUPPORTED)),
    ],
)
def test_secure_boot_states(tmp_path, secure_boot, setup_mode, expected):
    root = uefi_tree(tmp_path, secure_boot=secure_boot, setup_mode=setup_mode)
    item = cc.read_secure_boot(root)
    assert (item.state, item.value) == expected


@pytest.mark.parametrize(
    "payload",
    [b"\x06\x00\x00", b"\x06\x00\x00\x00\x02", b"\x06\x00\x00\x00\x01\x00", b""],
)
def test_malformed_secure_boot_variable_is_unavailable_never_a_pass(tmp_path, payload):
    root = uefi_tree(tmp_path, secure_boot=None)
    write(root / "sys/firmware/efi/efivars" / cc.SECURE_BOOT_VAR, payload)
    item = cc.read_secure_boot(root)
    assert (item.state, item.value) == (cc.UNAVAILABLE, cc.UNKNOWN)


def test_secure_boot_without_efivars_or_on_bios(tmp_path):
    root = tmp_path / "u"
    (root / "sys/firmware/efi").mkdir(parents=True)
    assert cc.read_secure_boot(root).state == cc.UNAVAILABLE
    bios = cc.read_secure_boot(bios_tree(tmp_path / "b"))
    assert (bios.state, bios.value) == (cc.NOT_APPLICABLE, cc.SB_UNSUPPORTED)


@pytest.mark.skipif(not hasattr(os, "O_NOFOLLOW"), reason="needs O_NOFOLLOW")
def test_symlinked_efi_variable_is_not_followed(tmp_path):
    root = uefi_tree(tmp_path / "pc", secure_boot=None)
    target = write(tmp_path / "elsewhere", efi_bool(1))
    try:
        (root / "sys/firmware/efi/efivars" / cc.SECURE_BOOT_VAR).symlink_to(target)
    except OSError:
        pytest.skip("symlinks unavailable")
    assert cc.read_secure_boot(root).state == cc.UNAVAILABLE


def test_tpm_states(tmp_path):
    assert cc.read_tpm(tmp_path / "none").value == cc.TPM_NONE
    empty = tmp_path / "empty"
    (empty / "sys/class/tpm").mkdir(parents=True)
    assert cc.read_tpm(empty).value == cc.TPM_NONE
    two = tmp_path / "two"
    tpm(two)
    assert cc.read_tpm(two) == cc.Item(cc.TPM, cc.PASSED, cc.TPM_2)
    old = tmp_path / "old"
    tpm(old, version=None, caps=True)
    assert cc.read_tpm(old) == cc.Item(cc.TPM, cc.WARNING, cc.TPM_1_2)
    old_major = tmp_path / "old-major"
    tpm(old_major, version="1")
    assert cc.read_tpm(old_major).value == cc.TPM_1_2
    mixed = tmp_path / "mixed"
    tpm(mixed, version="1")
    tpm(mixed, version="2", name="tpm1")
    assert cc.read_tpm(mixed).value == cc.TPM_2


@pytest.mark.parametrize("version", [None, "3", "two", "2\x00"])
def test_unknown_tpm_is_unavailable(tmp_path, version):
    tpm(tmp_path, version=version)
    if version == "2\x00":
        write(tmp_path / "sys/class/tpm/tpm0/tpm_version_major", b"\xff")
    assert cc.read_tpm(tmp_path) == cc.Item(cc.TPM, cc.UNAVAILABLE, cc.UNKNOWN)


@pytest.mark.parametrize(
    ("kib", "value"),
    [
        (16 * 1024 * 1024, cc.MEMORY_OK),
        (3_600_000, cc.MEMORY_OK),  # a 4 GB PC with reserved memory
        (cc.WINDOWS11_MEMORY_FLOOR_BYTES // 1024, cc.MEMORY_OK),
        (cc.WINDOWS11_MEMORY_FLOOR_BYTES // 1024 - 1, cc.MEMORY_LOW),
        (2 * 1024 * 1024, cc.MEMORY_LOW),
    ],
)
def test_memory_floor(tmp_path, kib, value):
    meminfo(tmp_path, kib)
    assert cc.read_memory(tmp_path).value == value


@pytest.mark.parametrize("text", ["", "MemTotal: lots kB\n", "MemTotal: 100 MB\n", "MemFree: 5 kB\n"])
def test_memory_unreadable(tmp_path, text):
    write(tmp_path / "proc/meminfo", text)
    assert cc.read_memory(tmp_path).state == cc.UNAVAILABLE
    assert cc.read_memory(tmp_path / "missing").state == cc.UNAVAILABLE


def test_power_states(tmp_path):
    mains = tmp_path / "mains"
    ac(mains)
    assert cc.read_power_item(mains).value == cc.POWER_MAINS
    on_battery = tmp_path / "battery"
    ac(on_battery, "0")
    battery(on_battery)
    assert cc.read_power_item(on_battery) == cc.Item(cc.POWER, cc.WARNING, cc.POWER_BATTERY)
    # No readings prove neither a desktop nor wall power (Greptile, PR #163).
    no_readings = tmp_path / "no-readings"
    (no_readings / "sys/class/power_supply").mkdir(parents=True)
    assert cc.read_power_item(no_readings) == cc.Item(cc.POWER, cc.UNAVAILABLE, cc.UNKNOWN)
    assert cc.read_power_item(tmp_path / "missing").state == cc.UNAVAILABLE


def test_network_hardware(tmp_path):
    root = tmp_path / "pc"
    interface(root, "lo", device=False, kind="772")
    interface(root, "veth0", device=False)
    assert cc.read_network(root) == cc.Item(cc.NETWORK, cc.WARNING, cc.NET_NONE)
    interface(root, "enp1s0")
    assert cc.read_network(root).value == cc.NET_ETHERNET
    interface(root, "wlp2s0", wireless=True)
    item = cc.read_network(root)
    assert item.value == "ethernet,wifi"
    assert "enp1s0" not in item.value and "wlp2s0" not in item.value
    assert cc.read_network(tmp_path / "missing").state == cc.UNAVAILABLE


def pci_device(root: Path, slot: str, pci_class: str) -> None:
    write(root / "sys/bus/pci/devices" / slot / "class", pci_class + "\n")


def test_private_network_namespace_is_not_reported_as_no_hardware(tmp_path):
    # The kiosk runs with PrivateNetwork=yes: /sys/class/net holds loopback only.
    root = tmp_path / "kiosk"
    interface(root, "lo", device=False, kind="772")
    pci_device(root, "0000:00:00.0", "0x060000")  # host bridge
    assert cc.read_network(root) == cc.Item(cc.NETWORK, cc.UNAVAILABLE, cc.UNKNOWN)
    pci_device(root, "0000:01:00.0", "0x020000")
    assert cc.read_network(root) == cc.Item(cc.NETWORK, cc.PASSED, cc.NET_ETHERNET)
    pci_device(root, "0000:02:00.0", "0x028000")
    assert cc.read_network(root).value == "ethernet,wifi"


def test_wifi_radio_is_seen_from_any_namespace(tmp_path):
    root = tmp_path / "kiosk"
    interface(root, "lo", device=False, kind="772")
    (root / "sys/class/ieee80211/phy0").mkdir(parents=True)
    assert cc.read_network(root) == cc.Item(cc.NETWORK, cc.PASSED, cc.NET_WIFI)


def test_unreadable_pci_class_is_skipped(tmp_path):
    root = tmp_path / "pc"
    interface(root, "lo", device=False, kind="772")
    write(root / "sys/bus/pci/devices/0000:01:00.0/class", b"\xff\n")
    assert cc.read_network(root).state == cc.UNAVAILABLE


def test_disks_item_counts_discovery_only():
    assert cc.disks_item(None).state == cc.UNAVAILABLE
    assert cc.disks_item(()) == cc.Item(cc.DISKS, cc.WARNING, "0")
    assert cc.disks_item((500_000_000_000, 64_000_000_000)) == cc.Item(cc.DISKS, cc.PASSED, "2")


# --- the whole check -----------------------------------------------------------


def test_run_returns_every_item_in_order(tmp_path):
    check = cc.run(full_windows11_pc(tmp_path), machine="x86_64", selectable_sizes=(256_000_000_000,))
    assert check.schema == cc.SCHEMA
    assert tuple(item.key for item in check.items) == cc.ITEM_ORDER
    assert all(item.state == cc.PASSED for item in check.items)


def snapshot(root: Path) -> dict[str, tuple[bytes, int]]:
    return {
        str(path.relative_to(root)): (path.read_bytes(), path.stat().st_mtime_ns)
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def test_check_is_read_only(tmp_path, monkeypatch):
    root = full_windows11_pc(tmp_path)
    before = snapshot(root)
    real_open = os.open
    write_flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

    def guarded_open(path, flags, *args, **kwargs):
        assert not flags & write_flags, (path, flags)
        return real_open(path, flags, *args, **kwargs)

    monkeypatch.setattr(os, "open", guarded_open)
    cc.run(root, machine="x86_64", selectable_sizes=(1,))
    monkeypatch.undo()
    assert snapshot(root) == before


def test_module_has_no_write_command_or_eligibility_path():
    source = inspect.getsource(cc)
    for forbidden in (
        "subprocess", "O_WRONLY", "O_RDWR", "O_CREAT", "write_bytes", "write_text",
        "modprobe", "efibootmgr", "mokutil", "tpm2_", "smartctl", "hdparm",
        "beamo_wipe.safety", "beamo_wipe.discover",
    ):
        assert forbidden not in source, forbidden


def test_selectable_list_is_never_changed(tmp_path):
    sizes = [500_000_000_000, 120_000_000_000]
    copy = list(sizes)
    cc.run(full_windows11_pc(tmp_path), machine="x86_64", selectable_sizes=sizes)
    assert sizes == copy


# --- suitability (D189-1, D189-3) ----------------------------------------------


def check_with(**overrides: tuple[str, str]) -> cc.Check:
    base = {
        cc.CPU: (cc.PASSED, cc.CPU_X86_64),
        cc.FIRMWARE: (cc.PASSED, cc.FIRMWARE_UEFI),
        cc.SECURE_BOOT: (cc.PASSED, cc.SB_ON),
        cc.TPM: (cc.PASSED, cc.TPM_2),
        cc.MEMORY: (cc.PASSED, cc.MEMORY_OK),
        cc.POWER: (cc.PASSED, cc.POWER_MAINS),
        cc.NETWORK: (cc.PASSED, cc.NET_ETHERNET),
        cc.DISKS: (cc.PASSED, "1"),
    }
    base.update(overrides)
    return cc.Check(items=tuple(cc.Item(key, *base[key]) for key in cc.ITEM_ORDER))


def test_windows11_allowed_on_a_capable_pc_with_the_cpu_note():
    result = cc.windows11(check_with(), disk_sizes=(128_000_000_000,))
    assert result.allowed and result.reasons == ()
    assert result.notes == (cc.NOTE_CPU_LIST,)


@pytest.mark.parametrize(
    ("override", "reason"),
    [
        ({cc.CPU: (cc.FAIL, cc.CPU_OTHER)}, cc.REASON_CPU),
        ({cc.FIRMWARE: (cc.WARNING, cc.FIRMWARE_BIOS)}, cc.REASON_UEFI),
        ({cc.SECURE_BOOT: (cc.WARNING, cc.SB_UNSUPPORTED)}, cc.REASON_SECURE_BOOT),
        ({cc.TPM: (cc.WARNING, cc.TPM_1_2)}, cc.REASON_TPM),
        ({cc.TPM: (cc.WARNING, cc.TPM_NONE)}, cc.REASON_TPM),
        ({cc.MEMORY: (cc.WARNING, cc.MEMORY_LOW)}, cc.REASON_MEMORY),
        ({cc.CPU: (cc.UNAVAILABLE, cc.UNKNOWN)}, "cannot_check_cpu"),
        ({cc.FIRMWARE: (cc.UNAVAILABLE, cc.UNKNOWN)}, "cannot_check_firmware"),
        ({cc.SECURE_BOOT: (cc.UNAVAILABLE, cc.UNKNOWN)}, "cannot_check_secure_boot"),
        ({cc.TPM: (cc.UNAVAILABLE, cc.UNKNOWN)}, "cannot_check_tpm"),
        ({cc.MEMORY: (cc.UNAVAILABLE, cc.UNKNOWN)}, "cannot_check_memory"),
    ],
)
def test_windows11_blocked_with_reason(override, reason):
    result = cc.windows11(check_with(**override))
    assert not result.allowed
    assert reason in result.reasons


def test_windows11_secure_boot_off_or_setup_mode_is_capable():
    for value in (cc.SB_OFF, cc.SB_SETUP_MODE):
        assert cc.windows11(check_with(**{cc.SECURE_BOOT: (cc.PASSED, value)})).allowed


def test_windows11_disk_minimum_only_when_disks_are_given():
    assert cc.windows11(check_with()).allowed
    small = cc.windows11(check_with(), disk_sizes=(63_999_999_999,))
    assert small.reasons == (cc.REASON_DISK,)
    assert cc.windows11(check_with(), disk_sizes=(32_000_000_000, 64_000_000_000)).allowed


def test_power_network_and_disks_never_block_windows11():
    check = check_with(**{
        cc.POWER: (cc.UNAVAILABLE, cc.UNKNOWN),
        cc.NETWORK: (cc.WARNING, cc.NET_NONE),
        cc.DISKS: (cc.WARNING, "0"),
    })
    assert cc.windows11(check).allowed


def test_linux_secure_boot_rules():
    on = check_with()
    assert cc.linux(on, secure_boot_signed=True).allowed
    assert cc.linux(on, secure_boot_signed=False).reasons == (cc.REASON_SECURE_BOOT_ON,)
    off = check_with(**{cc.SECURE_BOOT: (cc.PASSED, cc.SB_OFF)})
    assert cc.linux(off, secure_boot_signed=False).allowed
    unknown = check_with(**{cc.SECURE_BOOT: (cc.UNAVAILABLE, cc.UNKNOWN)})
    assert cc.linux(unknown, secure_boot_signed=True).allowed
    assert cc.linux(unknown, secure_boot_signed=False).reasons == ("cannot_check_secure_boot",)
    bios = check_with(**{cc.FIRMWARE: (cc.WARNING, cc.FIRMWARE_BIOS),
                          cc.SECURE_BOOT: (cc.NOT_APPLICABLE, cc.SB_UNSUPPORTED)})
    assert cc.linux(bios, secure_boot_signed=True).allowed


def test_linux_memory_and_disk_minimums():
    low = check_with(**{cc.MEMORY: (cc.WARNING, cc.MEMORY_LOW)})
    assert cc.linux(low, secure_boot_signed=True).allowed
    assert cc.linux(low, secure_boot_signed=True, needs_4gb_memory=True).reasons == (cc.REASON_MEMORY,)
    result = cc.linux(check_with(), secure_boot_signed=True, disk_sizes=(10,), min_disk_bytes=25_000_000_000)
    assert result.reasons == (cc.REASON_DISK,)


# --- report and serial marker (D189-5, Ref 203) ---------------------------------


def test_report_items_are_states_only(tmp_path):
    check = cc.run(full_windows11_pc(tmp_path), machine="x86_64", selectable_sizes=(1, 2))
    items = cc.report_items(check)
    assert tuple(key for key, _ in items) == cc.ITEM_ORDER
    assert all(state in cc.STATES for _, state in items)
    assert "ethernet" not in repr(items)


def test_every_marker_fits_the_serial_marker_rule():
    values = {
        cc.FIRMWARE: (cc.FIRMWARE_UEFI, cc.FIRMWARE_BIOS, cc.UNKNOWN),
        cc.SECURE_BOOT: (cc.SB_ON, cc.SB_OFF, cc.SB_SETUP_MODE, cc.SB_UNSUPPORTED, cc.UNKNOWN),
        cc.TPM: (cc.TPM_2, cc.TPM_1_2, cc.TPM_NONE, cc.UNKNOWN),
        cc.MEMORY: (cc.MEMORY_OK, cc.MEMORY_LOW, cc.UNKNOWN),
    }
    for fw, sb, tp, mem in itertools.product(*values.values()):
        check = check_with(**{
            cc.FIRMWARE: (cc.PASSED, fw), cc.SECURE_BOOT: (cc.PASSED, sb),
            cc.TPM: (cc.PASSED, tp), cc.MEMORY: (cc.PASSED, mem),
        })
        assert SERIAL_MARKER_RE.fullmatch(cc.serial_marker(check)), cc.serial_marker(check)


def test_markers_for_the_qemu_machines(tmp_path):
    bios = bios_tree(tmp_path / "bios")
    meminfo(bios, 1_000_000)
    assert cc.serial_marker(cc.run(bios, machine="x86_64")) == (
        "BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO")
    secure = uefi_tree(tmp_path / "secure", secure_boot=1)
    meminfo(secure, 1_000_000)
    assert cc.serial_marker(cc.run(secure, machine="x86_64")) == (
        "BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_NONE_MEM_LOW_W11_NO")
    capable = full_windows11_pc(tmp_path / "capable")
    assert cc.serial_marker(cc.run(capable, machine="x86_64")) == (
        "BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_2_MEM_OK_W11_HW")


def test_main_prints_one_marker_and_never_raises(monkeypatch, capsys):
    monkeypatch.setattr(cc, "run", lambda: check_with())
    assert cc.main() == 0
    out = capsys.readouterr().out.strip().splitlines()
    assert out == ["BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_2_MEM_OK_W11_HW"]

    def boom():
        raise RuntimeError("sysfs gone")

    monkeypatch.setattr(cc, "run", boom)
    assert cc.main() == 1
    assert capsys.readouterr().out == ""


def test_kiosk_writes_only_a_check_marker():
    kiosk = Path(__file__).resolve().parents[1] / (
        "packaging/live/config/includes.chroot/usr/local/sbin/beamo-wipe-kiosk")
    text = kiosk.read_text(encoding="utf-8")
    assert "from beamo_wipe.computer_check import main" in text
    assert "BEAMO_WIPE_CHECK_*) printf" in text
    assert "timeout 5 python3 -I -c" in text


QEMU = Path(__file__).resolve().parents[1] / "scripts/qemu-verify.sh"


def _require_check_marker(tmp_path: Path, label: str, lines: list[str]) -> subprocess.CompletedProcess[str]:
    source = QEMU.read_text(encoding="utf-8")
    name = "require_computer_check_marker"
    function = name + "() {" + source.split(name + "() {", 1)[1].split("\n}", 1)[0] + "\n}\n"
    (tmp_path / f"{label}-serial.txt").write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))
    script = (
        'EVIDENCE_DIR="$1"\nsleep() { :; }\nreport_marker_summary() { :; }\n'
        + function + 'require_computer_check_marker "$2"\n'
    )
    return subprocess.run(  # noqa: S603
        ["/bin/bash", "-c", script, "proof", str(tmp_path), label],
        capture_output=True, text=True, check=False,
    )


@pytest.mark.skipif(not Path("/bin/bash").exists(), reason="needs bash")
@pytest.mark.parametrize(
    ("label", "marker"),
    [
        ("bios-usb", "BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO"),
        ("bios-troubleshoot-usb", "BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO"),
        ("uefi-usb", "BEAMO_WIPE_CHECK_FW_UEFI_SB_SETUP_TPM_NONE_MEM_LOW_W11_NO"),
        ("uefi", "BEAMO_WIPE_CHECK_FW_UEFI_SB_NA_TPM_NONE_MEM_LOW_W11_NO"),
        ("secureboot-usb", "BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_NONE_MEM_LOW_W11_NO"),
    ],
)
def test_qemu_gate_accepts_the_expected_guest_check(tmp_path, label, marker):
    result = _require_check_marker(tmp_path, label, ["BEAMO_WIPE_KIOSK_READY", marker])
    assert result.returncode == 0, result.stderr


@pytest.mark.skipif(not Path("/bin/bash").exists(), reason="needs bash")
@pytest.mark.parametrize(
    ("label", "lines"),
    [
        ("bios-usb", ["BEAMO_WIPE_CHECK_FW_UEFI_SB_NA_TPM_NONE_MEM_LOW_W11_NO"]),
        ("secureboot-usb", ["BEAMO_WIPE_CHECK_FW_UEFI_SB_OFF_TPM_NONE_MEM_LOW_W11_NO"]),
        ("uefi-usb", ["BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_NONE_MEM_LOW_W11_NO"]),
        ("uefi-usb", ["BEAMO_WIPE_CHECK_FW_UEFI_SB_OFF_TPM_NONE_MEM_LOW_W11_HW"]),
        ("bios-usb", ["prefix BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO"]),
        ("bios-usb", []),
        ("mystery-usb", ["BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO"]),
    ],
)
def test_qemu_gate_rejects_a_wrong_or_missing_check(tmp_path, label, lines):
    result = _require_check_marker(tmp_path, label, lines)
    assert result.returncode != 0
