# SPDX-License-Identifier: GPL-3.0-or-later
"""Notion Refs 186 and 187: the live system's network base.

- Nothing network-facing starts at boot (D186-5).
- A firewall loads at every boot: no inbound, outbound only for the
  downloader account over HTTPS, plus its DHCP and DNS (D187-4/5).
- No NTP; the clock is floored at the image's build time (D187-1).
- Random hardware addresses (D187-3); IPv4 and IPv6 (D186-6).

Configuration files and shell are checked here. Nothing is started.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "packaging/live/config"
CHROOT = LIVE / "includes.chroot"
PACKAGES = LIVE / "package-lists/beamo.list.chroot"
HOOK = LIVE / "hooks/normal/0500-build-nwipe.hook.chroot"
FIREWALL = CHROOT / "usr/lib/beamo-wipe/net/firewall.nft"
CLOCK = CHROOT / "usr/local/sbin/beamo-wipe-clock-floor"
KIOSK = CHROOT / "usr/local/sbin/beamo-wipe-kiosk"
QEMU = ROOT / "scripts/qemu-verify.sh"
NETWORK_UNITS = ("iwd", "systemd-networkd", "systemd-resolved")


def packages() -> set[str]:
    return {
        line.strip() for line in PACKAGES.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }


def test_packages_for_wifi_tethering_and_the_firewall():
    names = packages()
    assert {"iwd", "systemd-resolved", "nftables", "usbmuxd"} <= names
    assert {"firmware-iwlwifi", "firmware-realtek", "firmware-mediatek",
            "firmware-atheros", "firmware-brcm80211"} <= names
    # D186-1 chose iwd: no NetworkManager or wpa_supplicant; no NTP; no remote shell.
    for absent in ("network-manager", "wpasupplicant", "systemd-timesyncd", "ntp", "chrony",
                   "openssh-server", "bluez"):
        assert absent not in names


def test_hook_never_enables_a_network_service_at_boot():
    hook = HOOK.read_text(encoding="utf-8")
    mask = hook.split("systemctl mask NetworkManager.service", 1)[1].split("|| true", 1)[0]
    assert "systemd-networkd" not in mask  # must be startable by an install journey
    assert "systemd-timesyncd.service" in mask  # D187-1: no NTP
    for unit in ("NetworkManager.service", "wpa_supplicant.service",
                 "systemd-timesyncd.service", "nftables.service"):
        masked = "NetworkManager.service" + hook.split("for unit in NetworkManager.service", 1)[1]
        assert unit in masked.split("done", 1)[0]
    removals = hook.split("for link in \\", 1)[1].split("done", 1)[0]
    for link in (
        "multi-user.target.wants/iwd.service", "dbus-net.connman.iwd.service",
        "multi-user.target.wants/systemd-networkd.service",
        "sockets.target.wants/systemd-networkd.socket",
        "network-online.target.wants/systemd-networkd-wait-online.service",
        "sysinit.target.wants/systemd-resolved.service",
        "multi-user.target.wants/systemd-resolved.service",
        "dbus-org.freedesktop.resolve1.service", "dbus-org.freedesktop.network1.service",
    ):
        assert f"/etc/systemd/system/{link}" in removals
    assert 'echo "ERROR: a network service is still enabled at boot"' in hook
    assert "--shell /usr/sbin/nologin beamo-dl" in hook
    assert "for account in beamo-dl systemd-network systemd-resolve" in hook
    wants = hook.split("for unit in beamo-wipe-firewall.service", 1)[1].split("done", 1)[0]
    assert "beamo-wipe-clock-floor.service" in "for unit in beamo-wipe-firewall.service" + wants
    assert "sysinit.target.wants" in wants


def test_every_network_service_requires_the_firewall():
    for unit in NETWORK_UNITS:
        dropin = (CHROOT / f"etc/systemd/system/{unit}.service.d/beamo-firewall.conf").read_text(
            encoding="utf-8")
        assert "Requires=beamo-wipe-firewall.service" in dropin
        assert "After=beamo-wipe-firewall.service" in dropin


def test_firewall_unit_runs_before_any_network():
    unit = (CHROOT / "etc/systemd/system/beamo-wipe-firewall.service").read_text(encoding="utf-8")
    assert "DefaultDependencies=no" in unit
    assert "Before=network-pre.target" in unit
    assert "ExecStart=/usr/sbin/nft -f /usr/lib/beamo-wipe/net/firewall.nft" in unit
    assert "RemainAfterExit=yes" in unit


def _rules() -> list[str]:
    return [line.strip() for line in FIREWALL.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")]


def _chain(name: str) -> list[str]:
    lines = _rules()
    start = lines.index(f"chain {name} {{")
    end = lines.index("}", start)
    return lines[start + 1:end]


def test_firewall_drops_by_default_in_every_direction():
    text = FIREWALL.read_text(encoding="utf-8")
    assert "flush ruleset" in text and "table inet beamo_wipe" in text
    for chain in ("input", "forward", "output"):
        assert any("policy drop;" in line for line in _chain(chain)), chain
    assert _chain("forward") == ["type filter hook forward priority filter; policy drop;"]


def test_firewall_output_allows_only_the_downloader_and_its_dhcp_and_dns():
    accepts = [line for line in _chain("output") if line.endswith("accept")]
    assert accepts == [
        'oif "lo" accept',
        "ct state established,related accept",
        "icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert, nd-router-solicit, mld2-listener-report } accept",
        'meta skuid "systemd-network" udp dport { 67, 547 } accept',
        'meta skuid "systemd-resolve" udp dport 53 accept',
        'meta skuid "systemd-resolve" tcp dport 53 accept',
        'meta skuid "beamo-dl" tcp dport 443 accept',
    ]


def test_firewall_input_allows_no_new_connection():
    for line in _chain("input"):
        if line.endswith("accept"):
            assert re.search(r'iif "lo"|ct state established|sport 67 udp dport 68|sport 547 udp dport 546|icmpv6 type', line), line
            assert "tcp" not in line


@pytest.mark.skipif(shutil.which("nft") is None or shutil.which("unshare") is None,
                    reason="needs nft and unshare")
def test_firewall_syntax_in_a_private_namespace(tmp_path):
    # Account names resolve on the live system; use numeric ids here.
    text = FIREWALL.read_text(encoding="utf-8")
    for index, name in enumerate(("systemd-network", "systemd-resolve", "beamo-dl")):
        text = text.replace(f'"{name}"', str(64000 + index))
    rules = tmp_path / "firewall.nft"
    rules.write_text(text, encoding="utf-8")
    probe = subprocess.run(["unshare", "-rn", "true"], capture_output=True, check=False)  # noqa: S603, S607
    if probe.returncode != 0:
        pytest.skip("user namespaces are not available")
    result = subprocess.run(["unshare", "-rn", "nft", "-c", "-f", str(rules)],  # noqa: S603, S607
                            capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr


def test_wifi_uses_a_random_address_per_network_and_no_background_scan():
    conf = (CHROOT / "etc/iwd/main.conf").read_text(encoding="utf-8")
    assert "AddressRandomization=network" in conf
    assert "EnableNetworkConfiguration=false" in conf
    assert "DisablePeriodicScan=true" in conf


@pytest.mark.parametrize("name", ["80-beamo-wifi.network", "81-beamo-wired.network"])
def test_links_get_ipv4_and_ipv6_without_identifying_the_computer(name):
    conf = (CHROOT / "etc/systemd/network" / name).read_text(encoding="utf-8")
    for line in ("DHCP=yes", "IPv6AcceptRA=yes", "Anonymize=yes", "SendHostname=no",
                 "LLMNR=no", "MulticastDNS=no"):
        assert line in conf


def test_wired_and_tethered_links_use_a_random_address():
    link = (CHROOT / "etc/systemd/network/80-beamo-wired.link").read_text(encoding="utf-8")
    assert "MACAddressPolicy=random" in link and "Type=ether" in link


def test_dns_has_no_fallback_servers():
    conf = (CHROOT / "etc/systemd/resolved.conf.d/beamo.conf").read_text(encoding="utf-8")
    assert re.search(r"^FallbackDNS=$", conf, re.M)
    assert "LLMNR=no" in conf and "MulticastDNS=no" in conf


# --- clock floor (D187-1) -----------------------------------------------------------


def _clock(tmp_path: Path, *, stamps: dict[str, str], now: int) -> list[str]:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    log = tmp_path / "date.log"
    (bin_dir / "stat").write_text(
        "#!/bin/sh\n"
        'for last; do :; done\n'
        'case "$last" in\n'
        + "".join(f'  {path}) echo {value} ;;\n' for path, value in stamps.items())
        + "  *) exit 1 ;;\nesac\n",
        encoding="ascii",
    )
    (bin_dir / "date").write_text(
        "#!/bin/sh\n"
        f'if [ "$2" = "+%s" ]; then echo {now}; exit 0; fi\n'
        f'echo "$*" >> {log}\n',
        encoding="ascii",
    )
    for tool in ("stat", "date"):
        os.chmod(bin_dir / tool, 0o700)
    env = {"PATH": f"{bin_dir}:/usr/bin:/bin"}
    result = subprocess.run(["sh", str(CLOCK)], env=env, capture_output=True, text=True, check=False)  # noqa: S603, S607
    assert result.returncode == 0, result.stderr
    return log.read_text(encoding="ascii").splitlines() if log.exists() else []


@pytest.mark.skipif(not Path("/bin/sh").exists(), reason="needs sh")
def test_clock_moves_forward_to_the_newest_build_file(tmp_path):
    calls = _clock(tmp_path, stamps={"/usr/lib/beamo-wipe/nwipe": "1790000000",
                                     "/var/lib/dpkg/status": "1790000500"}, now=946684800)
    assert calls == ["-u -s @1790000500"]


@pytest.mark.skipif(not Path("/bin/sh").exists(), reason="needs sh")
@pytest.mark.parametrize(
    ("stamps", "now"),
    [
        ({"/usr/lib/beamo-wipe/nwipe": "1790000000"}, 1800000000),  # clock already later
        ({"/usr/lib/beamo-wipe/nwipe": "1000000000"}, 946684800),  # implausible: before 2025
        ({"/usr/lib/beamo-wipe/nwipe": "5000000000"}, 946684800),  # implausible: after 2100
        ({"/usr/lib/beamo-wipe/nwipe": "17900x0000"}, 946684800),  # not a number
        ({}, 946684800),  # nothing readable
    ],
)
def test_clock_is_never_moved_back_or_to_an_implausible_time(tmp_path, stamps, now):
    assert _clock(tmp_path, stamps=stamps, now=now) == []


def test_clock_floor_never_writes_the_firmware_clock():
    text = CLOCK.read_text(encoding="utf-8")
    assert "hwclock" not in text and "rtc" not in text.lower().replace("(rtc)", "")
    unit = (CHROOT / "etc/systemd/system/beamo-wipe-clock-floor.service").read_text(encoding="utf-8")
    assert "Before=sysinit.target time-set.target" in unit
    assert "ExecStart=/usr/local/sbin/beamo-wipe-clock-floor" in unit


# --- boot proof --------------------------------------------------------------------


def test_kiosk_reports_the_firewall_and_network_state():
    text = KIOSK.read_text(encoding="utf-8")
    assert "systemctl is-active --quiet beamo-wipe-firewall.service" in text
    for marker in ("BEAMO_WIPE_FIREWALL_ACTIVE", "BEAMO_WIPE_NETWORK_RUNNING", "BEAMO_WIPE_NETWORK_OFF"):
        assert marker in text
    # Only network-state's exact OFF answer reports OFF; no answer is RUNNING.
    block = text.split('network_marker="$(timeout 5 /usr/lib/beamo-wipe/net/network-state', 1)[1]
    block = block.split("esac", 1)[0]
    assert "BEAMO_WIPE_NETWORK_OFF) printf '%s\\n' BEAMO_WIPE_NETWORK_OFF" in block
    assert "*) printf '%s\\n' BEAMO_WIPE_NETWORK_RUNNING" in block


NETWORK_STATE = CHROOT / "usr/lib/beamo-wipe/net/network-state"
STATE_UNITS = ("iwd.service", "systemd-networkd.service", "systemd-networkd.socket",
               "systemd-networkd-wait-online.service",
               "systemd-resolved.service", "usbmuxd.service", "wpa_supplicant.service",
               "NetworkManager.service", "systemd-timesyncd.service")


def _network_state(tmp_path: Path, states: dict[str, str], *, fail: bool = False) -> str:
    """Run network-state with a fake systemctl answering ActiveState per unit."""
    fake = tmp_path / "bin"
    fake.mkdir(exist_ok=True)
    table = "\n".join(f'  "{unit}") echo {state} ;;' for unit, state in states.items())
    (fake / "systemctl").write_text(
        "#!/bin/sh\n" + ("exit 1\n" if fail else "")
        + 'for unit; do :; done\ncase "$unit" in\n' + table + "\n  *) echo inactive ;;\nesac\n",
        encoding="ascii")
    (fake / "systemctl").chmod(0o755)
    env = {"PATH": f"{fake}:/usr/bin:/bin"}
    return subprocess.run(["/bin/sh", str(NETWORK_STATE)], capture_output=True, text=True,  # noqa: S603
                          env=env, check=True).stdout.strip()


@pytest.mark.skipif(not Path("/bin/sh").exists(), reason="needs sh")
def test_network_is_off_only_when_every_unit_is_inactive_or_failed(tmp_path):
    assert _network_state(tmp_path, {}) == "BEAMO_WIPE_NETWORK_OFF"
    assert _network_state(tmp_path, {"iwd.service": "failed"}) == "BEAMO_WIPE_NETWORK_OFF"
    for unit in STATE_UNITS:
        for state in ("active", "activating", "reloading", "deactivating", "", "garbage"):
            assert _network_state(tmp_path, {unit: state}) == "BEAMO_WIPE_NETWORK_RUNNING", (unit, state)
    # systemctl itself failing is never "off".
    assert _network_state(tmp_path, {}, fail=True) == "BEAMO_WIPE_NETWORK_RUNNING"


def test_network_state_covers_every_network_unit():
    text = NETWORK_STATE.read_text(encoding="utf-8")
    for unit in STATE_UNITS:
        assert unit in text
    assert "systemctl show --property=ActiveState --value" in text
    assert "is-active" not in text  # is-active calls an activating unit inactive


def test_no_bus_request_or_plugged_in_phone_starts_a_network_service():
    hook = HOOK.read_text(encoding="utf-8")
    removed, checked = (part.split("done", 1)[0] for part in hook.split("for name in")[1:3])
    for name in ("net.connman.iwd", "org.freedesktop.network1", "org.freedesktop.resolve1",
                 "org.freedesktop.timesync1"):
        assert name in removed and name in checked
    assert 'rm -f -- "/usr/share/dbus-1/system-services/${name}.service"' in removed
    assert 'echo "ERROR: D-Bus can still start a network service ($name)"' in checked
    assert 'echo "ERROR: D-Bus alias $alias still exists"' in hook
    # Debian's usbmuxd udev rule is overridden by a copy without SYSTEMD_WANTS,
    # and the build fails if any override still could start it.
    assert 'override="/etc/udev/rules.d/${rule##*/}"' in hook
    assert "grep -Eq 'SYSTEMD_WANTS|usbmuxd\\.service|systemctl' \"$override\"" in hook
    assert 'echo "ERROR: a udev rule can still start usbmuxd (${rule##*/})"' in hook
    check = hook.split('echo "ERROR: a network service is still enabled at boot"', 1)[0].rsplit("if find", 1)[1]
    assert "-path '*.requires/*'" in check and "-name 'usbmuxd*'" in check and "-name 'iwd*'" in check


# Debian bookworm usbmuxd 1.1.1: /lib/udev/rules.d/39-usbmuxd.rules.
DEBIAN_USBMUXD_RULE = """\
# usbmuxd (Apple Mobile Device Muxer listening on /run/usbmuxd)

# systemd should receive all events relating to device
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ENV{PRODUCT}=="5ac/12[9a][0-9a-f]/*", TAG+="systemd"

# Initialize iOS devices into "deactivated" USB configuration state and activate usbmuxd
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ENV{PRODUCT}=="5ac/12[9a][0-9a-f]/*", ACTION=="add", \
ENV{USBMUX_SUPPORTED}="1", ATTR{bConfigurationValue}="0", OWNER="usbmux", ENV{SYSTEMD_WANTS}="usbmuxd.service"

# Make sure properly configured devices are still picked up
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ENV{PRODUCT}=="5ac/8600/*", ACTION=="add", \
ENV{USBMUX_SUPPORTED}="1", OWNER="usbmux", ENV{SYSTEMD_WANTS}="usbmuxd.service"

# Exit usbmuxd when the last device is removed
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ENV{PRODUCT}=="5ac/12[9a][0-9a-f]/*", ACTION=="remove", \
RUN+="/usr/sbin/usbmuxd -x"
""".replace("\\\n", "")


@pytest.mark.skipif(shutil.which("sed") is None or shutil.which("grep") is None, reason="needs sed and grep")
def test_the_usbmuxd_override_keeps_everything_but_the_start_on_plug(tmp_path):
    hook = HOOK.read_text(encoding="utf-8")
    expression = re.search(r"sed -e '([^']+)' -- \"\$rule\" > \"\$override\"", hook).group(1)
    rule = tmp_path / "39-usbmuxd.rules"
    rule.write_text(DEBIAN_USBMUXD_RULE, encoding="ascii")
    override = subprocess.run(["sed", "-e", expression, "--", str(rule)],  # noqa: S603, S607
                              capture_output=True, text=True, check=True).stdout
    assert "SYSTEMD_WANTS" not in override and "usbmuxd.service" not in override
    # The owner, the configuration reset and the clean-up on unplug stay.
    assert override.count('OWNER="usbmux"') == 2 and 'ATTR{bConfigurationValue}="0"' in override
    assert 'RUN+="/usr/sbin/usbmuxd -x"' in override and 'TAG+="systemd"' in override
    assert override == DEBIAN_USBMUXD_RULE.replace(', ENV{SYSTEMD_WANTS}="usbmuxd.service"', "")
    # The build check passes on the override and fails on Debian's rule.
    (tmp_path / "override").write_text(override, encoding="ascii")
    check = ["grep", "-Eq", r"SYSTEMD_WANTS|usbmuxd\.service|systemctl"]
    assert subprocess.run([*check, str(tmp_path / "override")], check=False).returncode == 1  # noqa: S603
    assert subprocess.run([*check, str(rule)], check=False).returncode == 0  # noqa: S603


def test_firewall_lets_nothing_redirect_this_computer():
    assert not any("nd-redirect" in line for line in _chain("input"))


def _require(tmp_path: Path, lines: list[str]) -> subprocess.CompletedProcess[str]:
    source = QEMU.read_text(encoding="utf-8")
    name = "require_network_off_marker"
    function = name + "() {" + source.split(name + "() {", 1)[1].split("\n}", 1)[0] + "\n}\n"
    (tmp_path / "bios-usb-serial.txt").write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))
    script = 'EVIDENCE_DIR="$1"\nsleep() { :; }\n' + function + "require_network_off_marker bios-usb\n"
    return subprocess.run(["/bin/bash", "-c", script, "proof", str(tmp_path)],  # noqa: S603
                          capture_output=True, text=True, check=False)


@pytest.mark.skipif(not Path("/bin/bash").exists(), reason="needs bash")
def test_qemu_gate_requires_firewall_and_network_off(tmp_path):
    ok = ["BEAMO_WIPE_KIOSK_READY", "BEAMO_WIPE_FIREWALL_ACTIVE", "BEAMO_WIPE_NETWORK_OFF"]
    assert _require(tmp_path, ok).returncode == 0
    for lines in (
        ["BEAMO_WIPE_NETWORK_OFF"],
        ["BEAMO_WIPE_FIREWALL_ACTIVE"],
        ok + ["BEAMO_WIPE_NETWORK_RUNNING"],
        ["prefix BEAMO_WIPE_FIREWALL_ACTIVE", "BEAMO_WIPE_NETWORK_OFF"],
        [],
    ):
        assert _require(tmp_path, lines).returncode != 0, lines


def test_qemu_boot_probe_checks_the_network_state():
    probe = QEMU.read_text(encoding="utf-8").split("\nboot_probe() {", 1)[1].split("\n}\n", 1)[0]
    assert 'require_network_off_marker "$label"' in probe


STUB = "../run/systemd/resolve/stub-resolv.conf"


def _resolver_functions() -> str:
    hook = HOOK.read_text(encoding="utf-8")
    start = hook.index("RESOLVED_STUB=")
    end = hook.index("\n}\n", hook.index("shipped_resolver() {")) + 3
    return hook[start:end]


def _resolver(etc: Path, step: str) -> subprocess.CompletedProcess[str]:
    script = "set -eu\n" + _resolver_functions() + f'{step} "$1"\n'
    return subprocess.run(["/bin/sh", "-c", script, "resolver", str(etc)],  # noqa: S603
                          capture_output=True, text=True, check=False)


@pytest.mark.skipif(not Path("/bin/sh").exists() or os.name == "nt", reason="needs sh and symlinks")
def test_the_build_resolves_names_and_the_image_ships_resolveds_stub(tmp_path):
    etc = tmp_path / "etc"
    etc.mkdir()
    # live-build (chroot_resolv install): debootstrap's file is kept, emptied,
    # as resolv.conf.orig; the build host's resolver is copied in.
    (etc / "resolv.conf.orig").write_text("", encoding="ascii")
    (etc / "resolv.conf").write_text("nameserver 192.0.2.53\n", encoding="ascii")
    # systemd-resolved's postinst on a first install.
    (etc / "resolv.conf").rename(etc / ".resolv.conf.systemd-resolved.bak")
    (etc / "resolv.conf").symlink_to(STUB)

    assert _resolver(etc, "build_resolver").returncode == 0
    assert not (etc / "resolv.conf").is_symlink()
    assert (etc / "resolv.conf").read_text(encoding="ascii") == "nameserver 192.0.2.53\n"
    assert not (etc / ".resolv.conf.systemd-resolved.bak").exists()

    assert _resolver(etc, "shipped_resolver").returncode == 0
    # live-build (chroot_resolv remove) moves resolv.conf.orig over the build
    # resolver; mv keeps a symlink a symlink.
    (etc / "resolv.conf.orig").replace(etc / "resolv.conf")
    assert os.readlink(etc / "resolv.conf") == STUB
    assert sorted(path.name for path in etc.iterdir()) == ["resolv.conf"]


@pytest.mark.skipif(not Path("/bin/sh").exists() or os.name == "nt", reason="needs sh and symlinks")
def test_the_build_stops_when_no_build_resolver_was_kept(tmp_path):
    etc = tmp_path / "etc"
    etc.mkdir()
    (etc / "resolv.conf").symlink_to(STUB)
    result = _resolver(etc, "build_resolver")
    assert result.returncode != 0 and "kept no build resolver" in result.stderr
    assert os.readlink(etc / "resolv.conf") == STUB


@pytest.mark.skipif(not Path("/bin/sh").exists(), reason="needs sh")
def test_the_build_resolver_is_untouched_without_systemd_resolved(tmp_path):
    etc = tmp_path / "etc"
    etc.mkdir()
    (etc / "resolv.conf").write_text("nameserver 192.0.2.53\n", encoding="ascii")
    assert _resolver(etc, "build_resolver").returncode == 0
    assert (etc / "resolv.conf").read_text(encoding="ascii") == "nameserver 192.0.2.53\n"


def test_the_hook_downloads_only_with_the_build_resolver():
    lines = [line.strip() for line in HOOK.read_text(encoding="utf-8").splitlines()]
    commands = [line for line in lines if line and not line.startswith("#")]
    downloads = [i for i, line in enumerate(commands) if "apt-get" in line or "git clone" in line]
    assert commands.index("build_resolver /etc") < downloads[0]
    # The image's resolver is set last, after every download.
    assert commands[-1] == "shipped_resolver /etc"
    assert commands.count("build_resolver /etc") == commands.count("shipped_resolver /etc") == 1


def test_qemu_gate_checks_the_shipped_resolver_and_network_state():
    source = QEMU.read_text(encoding="utf-8")
    assert 'readlink "$SQUASH_MOUNT/etc/resolv.conf"' in source
    assert f"!= {STUB} ]]" in source
    assert "for leftover in .resolv.conf.systemd-resolved.bak resolv.conf.orig; do" in source
    assert '! -x "$SQUASH_MOUNT/usr/lib/beamo-wipe/net/network-state"' in source


def test_the_boot_network_check_stays_executable():
    hook = HOOK.read_text(encoding="utf-8")
    # The hook makes every file under /usr/lib/beamo-wipe 0644, then marks
    # what runs as 0755. The kiosk runs network-state directly.
    assert "/usr/lib/beamo-wipe/net/network-state" in KIOSK.read_text(encoding="utf-8")
    commands = hook.replace("\\\n", " ").splitlines()
    executable = [word for line in commands if line.startswith("chmod 0755 ") for word in line.split()]
    assert "/usr/lib/beamo-wipe/net/network-state" in executable
    assert hook.rindex("-type f -exec chmod 0644 {} +") < hook.rindex("/usr/lib/beamo-wipe/net/network-state")
