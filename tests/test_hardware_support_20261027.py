# SPDX-License-Identifier: GPL-3.0-or-later
"""Hardware support in the live image: kernel, firmware, microcode, keymaps.

Source-level contract only. The hosted QEMU gate inspects the built squashfs
(installed packages, firmware files, keymaps); real hardware stays NOT TESTED.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "packaging/live"
PACKAGES = LIVE / "config/package-lists/beamo.list.chroot"
PREF = LIVE / "config/archives/backports.pref.chroot"
INSIDE = LIVE / "inside-docker.sh"
QEMU = ROOT / "scripts/qemu-verify.sh"

FIRMWARE = (
    "firmware-amd-graphics", "firmware-intel-graphics", "firmware-nvidia-graphics",
    "firmware-misc-nonfree", "firmware-intel-misc", "firmware-sof-signed",
    "firmware-intel-sound", "firmware-cirrus", "intel-microcode", "amd64-microcode",
)
# Notion Ref 186 (D186-3): Wi-Fi firmware for the main laptop vendors, used
# only by an install journey; nothing network-facing starts at boot.
WIFI = ("firmware-iwlwifi", "firmware-atheros", "firmware-brcm80211", "firmware-realtek",
        "firmware-mediatek")
# Catch-all firmware, old radios and any Bluetooth stack stay out.
NOT_SHIPPED = ("firmware-libertas", "firmware-linux-nonfree", "firmware-linux",
               "bluez", "bluetooth", "modemmanager", "network-manager", "wpasupplicant")


def _packages() -> set[str]:
    return {
        line.strip() for line in PACKAGES.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }


def _lb_option(name: str) -> str:
    text = INSIDE.read_text(encoding="utf-8")
    (line,) = [ln for ln in text.splitlines() if ln.strip().startswith(f"--{name} ")]
    return line.split(f"--{name} ", 1)[1].rstrip(" \\").strip('"')


def test_display_audio_usb_firmware_microcode_and_keymaps_are_listed():
    packages = _packages()
    for name in (*FIRMWARE, "console-data", "linux-image-6.12-amd64", "kbd", "console-setup"):
        assert name in packages, name


def test_kernel_is_debian_12_lts_6_12_not_the_stalled_backport():
    # linux-image-6.12-amd64 exists only in bookworm-security (Debian LTS);
    # live-build schedules <linux-packages>-<flavour>, so both must agree and
    # the flavour stays amd64 (GRUB's menu looks for vmlinuz-*amd64).
    packages = _packages()
    assert "linux-image-6.12-amd64" in packages
    assert "linux-image-amd64" not in packages
    assert _lb_option("linux-packages") == "linux-image-6.12"
    assert not [ln for ln in INSIDE.read_text(encoding="utf-8").splitlines()
                if ln.strip().startswith("--linux-flavours")]


def test_only_the_decided_wifi_firmware_and_no_catch_all():
    packages = _packages()
    for name in WIFI:
        assert name in packages, name
    for name in NOT_SHIPPED:
        assert name not in packages, name
    # live-build's automatic firmware selection would pull every blob, Wi-Fi included.
    assert _lb_option("firmware-chroot") == "false"
    assert _lb_option("firmware-binary") == "false"


def test_archive_areas_enable_only_main_and_non_free_firmware():
    for option in ("archive-areas", "parent-archive-areas"):
        assert _lb_option(option).split() == ["main", "non-free-firmware"]
    assert _lb_option("backports") == "true"
    assert _lb_option("distribution") == "bookworm"


def test_backports_pin_covers_only_firmware():
    stanzas = [s for s in PREF.read_text(encoding="utf-8").split("\n\n") if "Package:" in s]
    assert len(stanzas) == 1
    fields = dict(
        line.split(":", 1) for line in stanzas[0].splitlines()
        if line and not line.startswith("#")
    )
    assert fields["Pin"].strip() == "release n=bookworm-backports"
    assert int(fields["Pin-Priority"]) > 500
    patterns = fields["Package"].split()
    assert patterns == ["firmware-*"]
    # Kernel, userland, boot chain and engine dependencies never come from backports.
    for name in ("shim-signed", "grub-efi-amd64-signed", "live-boot", "python3",
                 "systemd", "xserver-xorg-core", "libparted2", "initramfs-tools",
                 "linux-image-6.12-amd64", "linux-image-amd64", "linux-base"):
        assert not any(re.fullmatch(p.replace("*", ".*"), name) for p in patterns), name


def test_normal_boot_is_quiet_and_troubleshoot_stays_verbose():
    normal = _lb_option("bootappend-live").split()
    failsafe = _lb_option("bootappend-live-failsafe").split()
    assert {"quiet", "loglevel=3"} <= set(normal)
    assert "quiet" not in failsafe
    for flag in ("boot=live", "nopersistence", "noswap", "ip=frommedia", "nox11autologin"):
        assert flag in normal and flag in failsafe


def test_usb_and_nvme_stay_awake_on_every_entry():
    for option in ("bootappend-live", "bootappend-live-failsafe"):
        flags = _lb_option(option).split()
        assert "usbcore.autosuspend=-1" in flags, option
        assert "nvme_core.default_ps_max_latency_us=0" in flags, option


def _run_kernel_gate(tmp_path, installed: dict[str, str]):
    """Run the gate's kernel block against a fake dpkg-query."""
    import subprocess

    source = QEMU.read_text(encoding="utf-8")
    start = source.index("# The kernel is Debian 12's LTS-maintained 6.12")
    end = source.index("# Debian 12.15 ships shim 16.1-2")
    rows = "".join(f"ii  {name} {version}|" for name, version in installed.items())
    fake = (
        "dpkg-query() {\n"
        '  local fmt="" pkg=""\n'
        '  for arg in "$@"; do case "$arg" in -f=*) fmt="${arg#-f=}" ;; -*) ;; *) pkg="$arg" ;; esac; done\n'
        f'  local rows="{rows}" row\n'
        '  IFS="|" read -ra list <<<"$rows"\n'
        "  for row in \"${list[@]}\"; do\n"
        '    read -r status name version <<<"$row"\n'
        '    if [[ "$fmt" == *Status-Abbrev* ]]; then [[ "$name" == linux-image-[0-9]* ]] && printf "%s  %s\\n" "$status" "$name"\n'
        '    elif [[ "$name" == "$pkg" ]]; then printf "%s" "$version"; fi\n'
        "  done\n"
        "  return 0\n"
        "}\n"
    )
    script = "set -euo pipefail\nSQUASH_MOUNT=/fake\n" + fake + source[start:end] + "echo KERNEL_OK\n"
    return subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=30)


def test_kernel_gate_counts_versioned_kernels_not_the_meta_package(tmp_path):
    ok = {"linux-image-6.12-amd64": "6.12.113-1~deb12u1",
          "linux-image-6.12.113+deb12-amd64": "6.12.113-1~deb12u1"}
    result = _run_kernel_gate(tmp_path, ok)
    assert result.returncode == 0 and "KERNEL_OK" in result.stdout, result.stderr
    second = {**ok, "linux-image-6.1.0-54-amd64": "6.1.190-1"}
    assert _run_kernel_gate(tmp_path, second).returncode != 0
    backport = {"linux-image-6.12-amd64": "6.12.95-1~bpo12+1",
                "linux-image-6.12.95+deb12-amd64": "6.12.95-1~bpo12+1"}
    assert _run_kernel_gate(tmp_path, backport).returncode != 0
    older = {"linux-image-6.12-amd64": "6.12.111-1~deb12u1",
             "linux-image-6.12.111+deb12-amd64": "6.12.111-1~deb12u1"}
    assert _run_kernel_gate(tmp_path, older).returncode != 0


def test_qemu_gate_inspects_kernel_firmware_and_every_offered_keymap():
    source = QEMU.read_text(encoding="utf-8")
    for name in (*FIRMWARE, "console-data"):
        assert name in source, name
    assert "-W -f='${Version}' linux-image-6.12-amd64)" in source
    assert "dpkg --compare-versions \"$kernel_version\" ge '6.12.113-1~deb12u1'" in source
    assert '"$kernel_version" != *bpo*' in source
    assert '"${#kernel_images[@]}" -eq 1' in source
    # First Debian 12 shim-signed dual-signed by the Microsoft UEFI CA 2011 and 2023.
    assert "-W -f='${Version}' shim-signed)" in source
    assert "dpkg --compare-versions \"$shim_version\" ge '1.51~1+deb12u1'" in source
    for directory in ("amdgpu", "i915", "nvidia", "intel/sof", "intel-ucode", "amd-ucode"):
        assert directory in source, directory
    assert "for layout in keyboard.LAYOUTS.values():" in source
    assert '"$SQUASH_MOUNT/usr/share/X11/xkb/symbols/$xkb_layout"' in source
    assert '-name "${console_map}.kmap.gz"' in source
    # Required Wi-Fi firmware (D186-3) and refused catch-all firmware and radio stacks.
    for name in (*WIFI, "firmware-libertas", "firmware-linux-nonfree", "firmware-linux", "bluez",
                 "modemmanager", "network-manager", "wpasupplicant"):
        assert name in source, name
    assert "catch-all firmware or radio stack present in ISO" in source


def test_amd_early_microcode_does_not_depend_on_the_build_cpu():
    # amd64-microcode's default "auto" adds AMD early microcode only when the
    # build worker's own CPU is AMD; the image must carry it for every PC.
    default = LIVE / "config/includes.chroot/etc/default/amd64-microcode"
    settings = [
        line.strip() for line in default.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    assert settings == ["AMD64UCODE_INITRAMFS=early"]
    gate = QEMU.read_text(encoding="utf-8")
    for vendor in ("AuthenticAMD", "GenuineIntel"):
        assert f"kernel/x86/microcode/{vendor}.bin" in gate


def _newc(*names: str) -> bytes:
    """An uncompressed newc cpio archive of empty regular files."""
    out = b""
    for name in (*names, "TRAILER!!!"):
        encoded = name.encode() + b"\0"
        fields = [0, 0o100644, 0, 0, 1, 0, 0, 0, 0, 0, 0, len(encoded), 0]
        entry = b"070701" + b"".join(b"%08x" % value for value in fields) + encoded
        out += entry + b"\0" * (-len(entry) % 4)
    return out + b"\0" * (-len(out) % 512)


def _run_microcode_gate(tmp_path, *initrds: bytes):
    import subprocess
    import sys

    gate = QEMU.read_text(encoding="utf-8")
    start = gate.index('python3 - "$ISO_MOUNT/live" <<\'PY\' || exit 2\n')
    body = gate[gate.index("\n", start) + 1:]
    body = body[:body.index("\nPY\n")]
    live = tmp_path / "live"
    live.mkdir()
    for index, data in enumerate(initrds):
        (live / ("initrd.img" if index == 0 else f"initrd.img-6.12.{index}")).write_bytes(data)
    return subprocess.run(  # noqa: S603 - fixed interpreter and gate text
        [sys.executable, "-c", body, str(live)], capture_output=True, text=True, check=False,
    )


def test_microcode_gate_reads_every_early_archive(tmp_path):
    amd = _newc("kernel", "kernel/x86", "kernel/x86/microcode",
                "kernel/x86/microcode/AuthenticAMD.bin")
    intel = _newc("./kernel/x86/microcode/GenuineIntel.bin")
    main = b"\x1f\x8b compressed main archive"
    passed = _run_microcode_gate(tmp_path, amd + intel + main, intel + amd + main)
    assert passed.returncode == 0, passed.stderr


def test_microcode_gate_fails_without_amd_or_without_any_initrd(tmp_path):
    intel_only = _newc("kernel/x86/microcode/GenuineIntel.bin") + b"\x1f\x8b"
    failed = _run_microcode_gate(tmp_path, intel_only)
    assert failed.returncode != 0 and "AuthenticAMD.bin" in failed.stderr
    empty = tmp_path / "none"
    empty.mkdir()
    assert _run_microcode_gate(empty).returncode != 0
