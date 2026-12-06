#!/usr/bin/env bash
# Destructive-path verification for an isolated x86_64 Linux worker only.
# QEMU receives only newly-created image files; no host block device is passed.
set -Eeuo pipefail
umask 077

# Redirected verification commands keep potentially noisy or sensitive output
# in the private evidence directory. Preserve a safe failure location on stderr
# so a hosted stop can be diagnosed without dumping that evidence into CI logs.
on_error() {
  local rc="$1" line="$2"
  trap - ERR
  printf 'ABORT: qemu verification failed at line %s (exit %s)\n' "$line" "$rc" >&2
  exit "$rc"
}
trap 'on_error "$?" "$LINENO"' ERR

ROOT="$(CDPATH='' cd -- "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ "$(uname -s)" != Linux || "$(uname -m)" != x86_64 ]]; then
  echo "ABORT: QEMU verification requires isolated x86_64 Linux" >&2
  exit 2
fi
if [[ -d /Users/HP ]]; then
  echo "ABORT: refusing to run on the development Mac" >&2
  exit 2
fi

BOOT_WAIT_SECONDS=120
if [[ ! -r /dev/kvm ]]; then BOOT_WAIT_SECONDS=300; fi

VERSION="${BEAMO_WIPE_VERSION:-0.2.17}"
if [[ ! "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "ABORT: invalid BEAMO_WIPE_VERSION" >&2
  exit 2
fi
ISO="$ROOT/dist/beamo-wipe-${VERSION}-amd64.iso"
USB_IMAGE="$ROOT/dist/beamo-wipe-${VERSION}-amd64.img"
# Ref 185 (D185-1): the full-layout image has the same partition 1 plus the
# BEAMO_STATE and BEAMO_CACHE partitions, and must boot and protect itself too.
USB_FULL_IMAGE="$ROOT/dist/beamo-wipe-${VERSION}-amd64-full.img"
MANIFEST="$ROOT/dist/beamo-wipe-${VERSION}-amd64.manifest.json"
[[ -f "$ISO" && -f "$MANIFEST" ]] || {
  echo "ABORT: exact versioned ISO and manifest are required" >&2
  exit 2
}

RUN_ROOT="$(mktemp -d /tmp/beamo-wipe-qemu.XXXXXX)"
EVIDENCE_DIR="$RUN_ROOT/evidence"
TARGET="$RUN_ROOT/target.qcow2"
TARGET_RAW="$RUN_ROOT/target.raw"
# The guest target is deliberately small. Its displayed size is now 0 GB;
# derive the confirmation token from the same production policy as the UI
# instead of assuming the target serial or a particular ISO size.
# Targets booted beside the -cdrom ISO must not end like QEMU's default IDE
# serials (QM00001, QM00003, ...): the guest lists the CD-ROM too, and a
# shared last-4 ending rightly changes the Confirm characters (#129).
QEMU_TARGET_SERIAL="7001"
# Target controller (virtio, nvme or sata) and whether the USB boot image is
# attached writable (snapshot=on) for the next boot_probe.
QEMU_TARGET_BUS=virtio
QEMU_BOOT_WRITABLE=0
HOST_METHOD_BYTES=67108864
# case|key|nwipe_method|verify|outcome|host_timeout_s|guest_done_timeout_s|serial
METHOD_CASES=$(cat <<'EOF'
everyday|1|prng|last|verified|90|180|7001
extra|2|dodshort|last|verified|180|300|7002
quick_zero|3|zero|off|completed|60|180|7003
EOF
)
ISO_MOUNT="$RUN_ROOT/iso"
SQUASH_MOUNT="$RUN_ROOT/squash"
NWIPE_BIN="$RUN_ROOT/nwipe"
REPORT_RAW="$RUN_ROOT/report-usb.raw"
REPORT_MOUNT="$RUN_ROOT/report-usb"
mkdir -m 0700 "$EVIDENCE_DIR" "$ISO_MOUNT" "$SQUASH_MOUNT" "$REPORT_MOUNT"
mkdir -p "$ROOT/qemu-evidence"
# Direct invocations need the same output boundary as the hosted wrapper.
# Exclusive no-follow creation rejects an older or planted PATH receipt.
python3 - "$ROOT/qemu-evidence" "$EVIDENCE_DIR" <<'PY'
import os
import sys

directory_fd = os.open(sys.argv[1], os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
try:
    path_fd = os.open(
        "PATH", os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
        0o600, dir_fd=directory_fd,
    )
    with os.fdopen(path_fd, "w", encoding="ascii") as receipt:
        receipt.write(sys.argv[2] + "\n")
        receipt.flush()
        os.fsync(receipt.fileno())
    os.fsync(directory_fd)
finally:
    os.close(directory_fd)
PY

LOOP=""
BOOT_LOOP=""
REPORT_LOOP=""
REPORT_LOOP_RO=""
SQUASH_MOUNTED=0
REPORT_MOUNTED=0
BIOS_PID=""
UEFI_PID=""
CLEANED_UP=0

loop_matches() {
  local loop="$1" backing="$2" expected_ro="${3:-either}" attached type ro
  [[ "$loop" =~ ^/dev/loop[0-9]+$ && -f "$backing" ]] || return 1
  attached="$(sudo losetup -j "$backing" | awk -F: '{print $1}')"
  type="$(lsblk -dn -o TYPE "$loop" 2>/dev/null | tr -d '[:space:]')"
  ro="$(lsblk -dn -o RO "$loop" 2>/dev/null | tr -d '[:space:]')"
  [[ "$attached" == "$loop" && "$type" == loop ]] || return 1
  [[ "$expected_ro" == either || "$ro" == "$expected_ro" ]]
}

prove_unmounted_loop() {
  local label="$1" loop="$2" backing="$3" expected_ro="${4:-either}"
  if ! loop_matches "$loop" "$backing" "$expected_ro"; then
    printf 'ABORT: %s loop backing, type, or read-only state changed\n' "$label" >&2
    return 1
  fi
  if findmnt -rn -S "$loop" | grep -q .; then
    printf 'ABORT: %s loop is already mounted\n' "$label" >&2
    return 1
  fi
}

detach_owned_loop() {
  local label="$1" loop="$2" backing="$3" expected_ro="${4:-either}"
  [[ -n "$loop" ]] || return 0
  if ! loop_matches "$loop" "$backing" "$expected_ro"; then
    printf 'ABORT: refusing to detach unproved %s loop %s\n' "$label" "$loop" >&2
    return 1
  fi
  sudo losetup -d "$loop"
}

stop_pid() {
  local pid="$1"
  [[ "$pid" =~ ^[0-9]+$ ]] || return 0
  if kill -0 "$pid" 2>/dev/null; then
    kill "$pid" 2>/dev/null || true
    for _attempt in $(seq 1 50); do
      kill -0 "$pid" 2>/dev/null || break
      [[ "$(ps -o stat= -p "$pid" 2>/dev/null)" =~ ^Z ]] && break
      sleep 0.1
    done
    if kill -0 "$pid" 2>/dev/null &&
        [[ ! "$(ps -o stat= -p "$pid" 2>/dev/null)" =~ ^Z ]]; then
      kill -KILL "$pid" 2>/dev/null || true
    fi
  fi
  wait "$pid" 2>/dev/null || true
}

cleanup() {
  local status="${1:-$?}"
  [[ "$CLEANED_UP" == 0 ]] || return 0
  CLEANED_UP=1
  set +e
  trap - EXIT HUP INT TERM ERR
  local bios_pid="$BIOS_PID" uefi_pid="$UEFI_PID"
  local report_loop="$REPORT_LOOP" report_loop_ro="${REPORT_LOOP_RO:-either}"
  local target_loop="$LOOP" boot_loop="$BOOT_LOOP"
  local report_detached=1 target_detached=1
  BIOS_PID=""
  UEFI_PID=""
  REPORT_LOOP=""
  REPORT_LOOP_RO=""
  LOOP=""
  BOOT_LOOP=""
  stop_pid "$bios_pid"
  stop_pid "$uefi_pid"
  if [[ "$REPORT_MOUNTED" == 1 ]]; then
    if sudo umount "$REPORT_MOUNT"; then
      REPORT_MOUNTED=0
    else
      echo "ABORT: cleanup could not unmount the report image" >&2
    fi
  fi
  if [[ "$REPORT_MOUNTED" == 0 && -n "$report_loop" ]]; then
    if ! detach_owned_loop report "$report_loop" "$REPORT_RAW" "$report_loop_ro"; then
      report_detached=0
    fi
  elif [[ -n "$report_loop" ]]; then
    report_detached=0
  fi
  detach_owned_loop target "$target_loop" "$TARGET_RAW" 0 || target_detached=0
  detach_owned_loop boot "$boot_loop" "$ISO" 1 || status=1
  if [[ "$SQUASH_MOUNTED" == 1 ]]; then
    if sudo umount "$SQUASH_MOUNT"; then
      SQUASH_MOUNTED=0
    else
      echo "ABORT: cleanup could not unmount the live SquashFS" >&2
    fi
  fi
  if [[ "$target_detached" == 1 ]]; then
    rm -f -- "$TARGET" "$TARGET_RAW" "$NWIPE_BIN" "$RUN_ROOT/ovmf-vars.fd" \
      "$RUN_ROOT"/target-*.qcow2 "$RUN_ROOT"/host-*.raw "$RUN_ROOT"/guest-*-readback.raw
  fi
  if [[ "$REPORT_MOUNTED" == 0 && "$report_detached" == 1 ]]; then
    rm -f -- "$REPORT_RAW" "$RUN_ROOT"/report-*.raw
  fi
  rm -f -- "$RUN_ROOT"/*.qmp
  if [[ "$report_detached" != 1 || "$target_detached" != 1 ||
        "$REPORT_MOUNTED" != 0 || "$SQUASH_MOUNTED" != 0 ]]; then
    status=1
  fi
  if [[ "$status" != 0 ]]; then
    echo "ABORT: QEMU verification or resource cleanup did not complete" >&2
  fi
  exit "$status"
}

on_signal() {
  local code="$1"
  cleanup "$code"
  exit "$code"
}

trap cleanup EXIT
trap 'on_signal 129' HUP
trap 'on_signal 130' INT
trap 'on_signal 143' TERM

log() {
  printf '[qemu-verify] %s\n' "$*" | tee -a "$EVIDENCE_DIR/run.txt"
}

log "worker_os=Linux worker_arch=x86_64"
printf '%s\n' \
  'No physical hardware was tested by this gate; SATA, NVMe, USB bridges, firmware, and controllers remain field-test risks.' \
  >"$EVIDENCE_DIR/untested-physical.txt"
qemu-system-x86_64 --version >"$EVIDENCE_DIR/qemu-version.txt"
git rev-parse HEAD >"$EVIDENCE_DIR/source-commit.txt"

# Verify every consumer checksum and bind the manifest to the actual ISO bytes.
(
  cd "$ROOT/dist"
  sha256sum -c "$(basename "$ISO").sha256"
  sha256sum -c "$(basename "$USB_IMAGE").sha256"
  sha256sum -c "$(basename "$USB_FULL_IMAGE").sha256"
  sha256sum -c "$(basename "$MANIFEST").sha256"
) >"$EVIDENCE_DIR/checksums.txt" 2>&1
log "artifact checksums verified"
QEMU_USB_SHA="$(sha256sum "$USB_IMAGE" | awk '{print $1}')"
QEMU_USB_FULL_SHA="$(sha256sum "$USB_FULL_IMAGE" | awk '{print $1}')"
# D185-1: the full-layout image must carry this exact system image. Its
# receipt must name this system image and the full image's own hash, and its
# partition 1 bytes (1 MiB to 2 GiB) are compared directly, so a leftover full
# image or receipt from another build in dist/ can never be tested or recorded
# as this one.
QEMU_USB_FULL_RECEIPT="$(python3 -c \
  'import json,sys; r = json.load(open(sys.argv[1], encoding="utf-8")); print(r["system_image_sha256"], r["sha256"])' \
  "$USB_FULL_IMAGE.json")" || QEMU_USB_FULL_RECEIPT=""
[[ "$QEMU_USB_FULL_RECEIPT" == "$QEMU_USB_SHA $QEMU_USB_FULL_SHA" ]] || {
  echo 'ABORT: full-layout USB image receipt names another system image or another full image' >&2
  exit 2
}
cmp -s -i 1048576 -n $((2047 * 1048576)) "$USB_IMAGE" "$USB_FULL_IMAGE" || {
  echo 'ABORT: full-layout USB image does not carry this system image' >&2
  exit 2
}
# End of the full-layout binding (D185-1).
QEMU_ISO_SHA="$(PYTHONPATH="$ROOT/src" python3 -c \
  'import json,os,pathlib,sys; from beamo_wipe.release_manifest import verify_build_manifest; print(json.loads(verify_build_manifest(pathlib.Path(sys.argv[1]), allow_dirty=os.environ.get("ALLOW_DIRTY") == "1"))["artifact"]["iso_sha256"])' \
  "$MANIFEST")"
magic="$(dd if="$ISO" bs=1 skip=32769 count=5 status=none)"
[[ "$magic" == CD001 ]] || { echo "ISO 9660 PVD check failed" >&2; exit 2; }
isoinfo -d -i "$ISO" >"$EVIDENCE_DIR/isoinfo.txt" 2>&1
grep -q 'El Torito' "$EVIDENCE_DIR/isoinfo.txt" || {
  echo "ISO has no El Torito boot catalog" >&2
  exit 2
}

# Inspect the exact ISO bytes without requiring the worker's ISO9660 driver.
# Only the inspected paths are extracted from a private, hash-bound snapshot:
# /live (SquashFS, kernel, initramfs), /isolinux (BIOS loader and menu),
# /EFI/boot (shim, GRUB) and the GRUB menu, as regular files only. The live
# SquashFS remains mounted read-only for all existing checks.
python3 - "$ISO" "$RUN_ROOT/inspection.iso" "$ISO_MOUNT" "$QEMU_ISO_SHA" \
  >"$EVIDENCE_DIR/iso-extraction.txt" 2>&1 <<'PYISO'
import hashlib
import os
from pathlib import Path
import stat
import subprocess
import sys

source, snapshot, destination = map(Path, sys.argv[1:4])
expected = sys.argv[4]
descriptor = os.open(source, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
digest = hashlib.sha256()
with os.fdopen(descriptor, 'rb') as original:
    if not stat.S_ISREG(os.fstat(original.fileno()).st_mode):
        raise SystemExit('ISO inspection source must be a regular file')
    with snapshot.open('xb') as copied:
        for chunk in iter(lambda: original.read(1024 * 1024), b''):
            copied.write(chunk)
            digest.update(chunk)
if digest.hexdigest() != expected:
    raise SystemExit('ISO inspection snapshot differs from verified artifact')
os.chmod(snapshot, 0o400)
command = ['xorriso', '-osirrox', 'on', '-indev', str(snapshot)]
# Directories: the kernel and initramfs names carry the kernel version, and
# the BIOS and EFI loader sets are checked as a whole.
extracted = ('live', 'isolinux', 'EFI/boot', 'boot/grub/grub.cfg')
required = ('live/filesystem.squashfs', 'isolinux/live.cfg', 'isolinux/isolinux.bin',
            'EFI/boot/bootx64.efi', 'EFI/boot/grubx64.efi', 'boot/grub/grub.cfg')
for name in extracted:
    target = destination / name
    target.parent.mkdir(parents=True, exist_ok=True)
    command.extend(('-extract', '/' + name, str(target)))
subprocess.run(command, check=True)
files = []
for name in extracted:
    for path in [destination / name, *(destination / name).rglob('*')]:
        mode = path.lstat().st_mode
        if stat.S_ISREG(mode):
            files.append(path)
        elif not stat.S_ISDIR(mode):
            raise SystemExit('ISO inspection output is not a regular file')
for name in required:
    if not stat.S_ISREG((destination / name).lstat().st_mode):
        raise SystemExit('ISO inspection output is not a regular file')
for path in files:
    path.chmod(0o400)
snapshot.unlink()
print('Inspected ISO snapshot SHA-256:', expected)
PYISO
[[ -f "$ISO_MOUNT/live/filesystem.squashfs" ]] || {
  echo "live filesystem.squashfs missing" >&2
  exit 2
}
sudo mount -t squashfs -o ro,loop "$ISO_MOUNT/live/filesystem.squashfs" "$SQUASH_MOUNT"
SQUASH_MOUNTED=1
PYTHONPATH="$ROOT/src" python3 -m beamo_wipe.ci_evidence inventory --image-root "$SQUASH_MOUNT"
SHIPPED_NWIPE="$SQUASH_MOUNT/usr/lib/beamo-wipe/nwipe"
[[ -x "$SHIPPED_NWIPE" ]] || { echo "pinned nwipe missing from ISO" >&2; exit 2; }
"$SHIPPED_NWIPE" -V >"$EVIDENCE_DIR/nwipe-version.txt" 2>&1
grep -qiE '^nwipe version 0\.42([[:space:]]|$)' "$EVIDENCE_DIR/nwipe-version.txt" || {
  echo "ISO nwipe version is not the exact pin" >&2
  exit 2
}

# BIOS boot files are GPL syslinux code outside the squashfs inventory. They
# must be Debian 12's syslinux build, the version the corresponding-source
# plan names (scripts/corresponding_source.py SYSLINUX_SOURCE_VERSION). This
# worker's packages also supplied the USB image's ldlinux.sys and mbr.bin.
SYSLINUX_SOURCE_VERSION='3:6.04~git20190206.bf6db5b4+dfsg1-3'
for package in isolinux syslinux syslinux-common; do
  [[ "$(dpkg-query -W -f='${source:Version}' "$package" 2>/dev/null)" == "$SYSLINUX_SOURCE_VERSION" ]] || {
    echo "QEMU worker $package is not Debian 12 syslinux $SYSLINUX_SOURCE_VERSION" >&2; exit 2; }
done
python3 - "$ISO_MOUNT/isolinux" <<'PY' || exit 2
import pathlib
import sys

iso = pathlib.Path(sys.argv[1])
modules = pathlib.Path("/usr/lib/syslinux/modules/bios")
shipped = sorted(iso.glob("*.c32"))
if not shipped:
    sys.exit("no syslinux modules in ISO isolinux/")
for path in shipped:
    reference = modules / path.name
    if not reference.is_file() or reference.read_bytes() != path.read_bytes():
        sys.exit(f"ISO isolinux/{path.name} is not Debian 12 syslinux's module")
# xorriso -boot-info-table rewrites bytes 8-63 of the image's isolinux.bin.
image = (iso / "isolinux.bin").read_bytes()
reference = pathlib.Path("/usr/lib/ISOLINUX/isolinux.bin").read_bytes()
if len(image) != len(reference) or image[:8] + image[64:] != reference[:8] + reference[64:]:
    sys.exit("ISO isolinux/isolinux.bin is not Debian 12 isolinux's loader")
PY
# Secure Boot chain of this exact image for the human Q12 inspection
# (docs/secure-boot-acceptance.md): every signature and SBAT entry of shim,
# GRUB and the kernel. The gate requires only the publishers every Debian
# signed chain has; firmware trust and revocation stay a human judgement.
# A subshell with explicit exits: errexit does not apply inside an || list.
(
  for efi in "$ISO_MOUNT/EFI/boot/bootx64.efi" "$ISO_MOUNT/EFI/boot/grubx64.efi" \
      "$ISO_MOUNT"/live/vmlinuz-*; do
    printf '== %s\n' "${efi#"$ISO_MOUNT"/}"
    sbverify --list "$efi" || exit 1
  done
) >"$EVIDENCE_DIR/secure-boot-signers.txt" 2>&1 || {
  echo "could not list the ISO's Secure Boot signatures" >&2; exit 2; }
python3 - "$EVIDENCE_DIR/secure-boot-signers.txt" "$ISO_MOUNT" <<'PY' || exit 2
import pathlib
import struct
import sys

evidence, root = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sections = {}
for block in evidence.read_text(encoding="utf-8", errors="replace").split("== ")[1:]:
    name, _, body = block.partition("\n")
    sections[name.strip()] = body


def sbat(path):
    """The PE .sbat section text, or "" when the binary has none."""
    data = path.read_bytes()
    offset = struct.unpack_from("<I", data, 0x3C)[0]
    if data[offset:offset + 4] != b"PE\0\0":
        sys.exit(f"{path.name} is not a PE image")
    count, optional = struct.unpack_from("<H12xH", data, offset + 6)
    table = offset + 24 + optional
    for index in range(count):
        entry = table + 40 * index
        name = data[entry:entry + 8].rstrip(b"\0")
        size, _, raw_size, raw_offset = struct.unpack_from("<IIII", data, entry + 8)
        if name == b".sbat":
            return data[raw_offset:raw_offset + min(size, raw_size)].rstrip(b"\0").decode("ascii", "replace")
    return ""


with evidence.open("a", encoding="utf-8") as out:
    for name in sections:
        out.write(f"-- sbat {name}\n{sbat(root / name)}\n")
shim = sections.get("EFI/boot/bootx64.efi", "")
grub = sections.get("EFI/boot/grubx64.efi", "")
kernels = [body for name, body in sections.items() if name.startswith("live/vmlinuz-")]
if "Microsoft Corporation UEFI CA" not in shim:
    sys.exit("ISO shim has no Microsoft UEFI CA signature")
if "Debian Secure Boot" not in grub or not kernels:
    sys.exit("ISO GRUB or kernel has no Debian Secure Boot signature")
if not all("Debian Secure Boot" in body for body in kernels):
    sys.exit("ISO kernel has no Debian Secure Boot signature")
PY

# Boot menus carry Beamo Wipe identity and never imply booting erases.
# BIOS boots isolinux; UEFI boots grub. Both entries must exist with the
# branded labels, the troubleshooting entry keeps the failsafe kernel line,
# and reaching the wizard must not be presented as starting an erase.
BIOS_LIVE="$ISO_MOUNT/isolinux/live.cfg"
EFI_GRUB="$ISO_MOUNT/boot/grub/grub.cfg"
[[ -f "$BIOS_LIVE" ]] || { echo "ISO BIOS menu isolinux/live.cfg missing" >&2; exit 2; }
[[ -f "$EFI_GRUB" ]] || { echo "ISO UEFI menu boot/grub/grub.cfg missing" >&2; exit 2; }
# A template marker live-build did not fill would run as an unknown GRUB
# command or show as text in the menu.
if grep -Eq '@[A-Z_]+@' "$BIOS_LIVE" "$EFI_GRUB"; then
  echo "ISO boot menu contains an unfilled live-build template marker" >&2; exit 2
fi
if grep -Eiq '^[[:space:]]*menu[[:space:]]+help[[:space:]]' "$BIOS_LIVE"; then
  echo "ISO BIOS boot entry was replaced with a help-file action" >&2; exit 2
fi
grep -q "Beamo Wipe: start the erase guide" "$BIOS_LIVE" || {
  echo "ISO BIOS menu lost the branded normal entry" >&2; exit 2; }
# Syslinux's caret marks the menu hotkey and is not displayed to the owner.
grep -Eq 'Beamo Wipe: \^?troubleshoot startup' "$BIOS_LIVE" || {
  echo "ISO BIOS menu lost the troubleshooting entry" >&2; exit 2; }
grep -q "Nothing is erased until you pick a disk" "$BIOS_LIVE" || {
  echo "ISO BIOS menu lost the no-erase statement" >&2; exit 2; }
grep -q "Beamo Wipe: start the erase guide (nothing is erased yet)" "$EFI_GRUB" || {
  echo "ISO UEFI menu lost the branded normal entry" >&2; exit 2; }
grep -q "Beamo Wipe: troubleshoot startup (nothing is erased yet)" "$EFI_GRUB" || {
  echo "ISO UEFI menu lost the troubleshooting entry" >&2; exit 2; }
# Check the kernel lines in the built ISO, not just the entry labels or the
# source lb config. A missing nox11autologin lets live-config seize tty1 before
# the kiosk starts, including when the owner chooses troubleshooting mode.
bios_failsafe_append="$(awk '
  /^label live-.*-failsafe[[:space:]]*$/ { in_entry=1; next }
  in_entry && /^label / { exit }
  in_entry && /^[[:space:]]*append[[:space:]]/ { print; exit }
' "$BIOS_LIVE")"
uefi_failsafe_linux="$(awk '
  /^[[:space:]]*menuentry "Beamo Wipe: troubleshoot startup/ { in_entry=1; next }
  in_entry && /^[[:space:]]*}/ { exit }
  in_entry && /^[[:space:]]*linux[[:space:]]/ { print; exit }
' "$EFI_GRUB")"
for boot_line in "$bios_failsafe_append" "$uefi_failsafe_linux"; do
  for required in boot=live nopersistence noswap ip=frommedia nox11autologin \
                  nomodeset nosplash; do
    if ! printf '%s\n' "$boot_line" | grep -Eq "(^|[[:space:]])${required}([[:space:]]|$)"; then
      echo "ISO troubleshooting kernel line lost required flag: $required" >&2; exit 2
    fi
  done
  # A forced vga= mode (16-bit vga=788) left X unable to start; safe video
  # lets X or the firmware framebuffer choose the mode.
  if printf '%s\n' "$boot_line" | grep -Eq '(^|[[:space:]])vga='; then
    echo "ISO troubleshooting kernel line forces a vga= mode" >&2; exit 2
  fi
  # Legacy live-build failsafe flags can hang or stall modern UEFI PCs.
  for forbidden in memtest noapic nolapic nosmp; do
    if printf '%s\n' "$boot_line" | grep -Eq "(^|[[:space:]])${forbidden}([[:space:]]|$)"; then
      echo "ISO troubleshooting kernel line has unsafe flag: $forbidden" >&2; exit 2
    fi
  done
done
for menu in "$BIOS_LIVE" "$EFI_GRUB"; do
  if ! awk '
    /^[[:space:]]*(append|linux)[[:space:]]/ && /boot=live/ &&
      !/(^|[[:space:]])nox11autologin([[:space:]]|$)/ { exit 1 }
  ' "$menu"; then
    echo "ISO boot entry lost the live-config autologin guard" >&2; exit 2
  fi
done
grep -Eq 'Beamo Wipe: \^?speech for screen readers' "$BIOS_LIVE" || {
  echo "ISO BIOS menu lost the speech entry" >&2; exit 2; }
grep -q 'beamo.ui=accessible' "$BIOS_LIVE" || {
  echo "ISO BIOS speech entry lost beamo.ui=accessible" >&2; exit 2; }
grep -q "Beamo Wipe: speech for screen readers (nothing is erased yet)" "$EFI_GRUB" || {
  echo "ISO UEFI menu lost the speech entry" >&2; exit 2; }
grep -q 'beamo.ui=accessible' "$EFI_GRUB" || {
  echo "ISO UEFI speech entry lost beamo.ui=accessible" >&2; exit 2; }
if grep -q "Live system (" "$BIOS_LIVE" "$EFI_GRUB"; then
  echo "ISO boot menu still shows the stock Debian entry" >&2; exit 2
fi
if find "$SQUASH_MOUNT/usr/lib/beamo-wipe" \
    "$SQUASH_MOUNT/usr/local/bin/beamo-wipe" \
    "$SQUASH_MOUNT/usr/share/beamo-wipe" \
    \( ! -user root -o ! -group root -o -perm /022 \) -print -quit | grep -q .; then
  echo "ISO contains writable or non-root-owned boot assets" >&2
  exit 2
fi
for earcon in finished.wav attention.wav; do
  if [ ! -f "$SQUASH_MOUNT/usr/share/beamo-wipe/sounds/$earcon" ]; then
    echo "ISO lost outcome sound: $earcon" >&2
    exit 2
  fi
done
for forbidden in nano less iproute2 pciutils usbutils eject gcc git; do
  if dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W -f='${db:Status-Abbrev}' "$forbidden" 2>/dev/null | grep -q '^ii'; then
    echo "forbidden package present in ISO: $forbidden" >&2
    exit 2
  fi
done
# Hardware support: the LTS 6.12 kernel, display/audio/USB firmware,
# CPU microcode and console keymaps must all be installed, plus the Wi-Fi
# firmware of the main laptop vendors (Notion Ref 186, D186-3; used only by an
# install journey). No catch-all firmware and no Bluetooth or modem stack.
for required in console-data firmware-amd-graphics firmware-intel-graphics \
    firmware-nvidia-graphics firmware-misc-nonfree firmware-intel-misc \
    firmware-sof-signed firmware-intel-sound firmware-cirrus intel-microcode \
    amd64-microcode firmware-iwlwifi firmware-atheros firmware-brcm80211 \
    firmware-realtek firmware-mediatek; do
  if ! dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W -f='${db:Status-Abbrev}' "$required" 2>/dev/null | grep -q '^ii'; then
    echo "hardware support package missing from ISO: $required" >&2
    exit 2
  fi
done
for radio in firmware-libertas firmware-linux-nonfree firmware-linux bluez \
    modemmanager network-manager wpasupplicant; do
  if dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W -f='${db:Status-Abbrev}' "$radio" 2>/dev/null | grep -q '^ii'; then
    echo "catch-all firmware or radio stack present in ISO: $radio" >&2
    exit 2
  fi
done
# Refs 186/187: /etc/resolv.conf is systemd-resolved's stub, so no name
# resolves until an install journey starts resolved, and the build host's
# resolver never ships.
resolv_target="$(readlink "$SQUASH_MOUNT/etc/resolv.conf" || true)"
if [[ "$resolv_target" != ../run/systemd/resolve/stub-resolv.conf ]]; then
  echo "ISO /etc/resolv.conf is not systemd-resolved's stub: ${resolv_target:-not a symlink}" >&2
  exit 2
fi
for leftover in .resolv.conf.systemd-resolved.bak resolv.conf.orig; do
  if [[ -e "$SQUASH_MOUNT/etc/$leftover" || -L "$SQUASH_MOUNT/etc/$leftover" ]]; then
    echo "build resolver left in ISO: /etc/$leftover" >&2
    exit 2
  fi
done
if [[ ! -x "$SQUASH_MOUNT/usr/lib/beamo-wipe/net/network-state" ]]; then
  echo "ISO network-state is not executable; the boot network check cannot run" >&2
  exit 2
fi
# The kernel is Debian 12's LTS-maintained 6.12 from bookworm-security, never
# the stalled bookworm-backports build (~bpo) or a second kernel: the debsecan
# gate below can then see every kernel fix Debian has published for it.
kernel_version="$(dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W -f='${Version}' linux-image-6.12-amd64)"
dpkg --compare-versions "$kernel_version" ge '6.12.113-1~deb12u1' || {
  echo "ISO kernel is older than Debian 12's LTS 6.12 kernel: $kernel_version" >&2
  exit 2
}
[[ "$kernel_version" == *~deb12u* && "$kernel_version" != *bpo* ]] || {
  echo "ISO kernel is not the bookworm-security 6.12 build: $kernel_version" >&2
  exit 2
}
# Versioned image packages only; the linux-image-6.12-amd64 meta-package also
# matches the dpkg glob.
mapfile -t kernel_images < <(dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W \
  -f='${db:Status-Abbrev} ${Package}\n' 'linux-image-[0-9]*' 2>/dev/null |
  awk '$1 == "ii" && $2 ~ /^linux-image-[0-9]+\.[0-9]+\.[0-9]+/ { print $2 }')
[[ "${#kernel_images[@]}" -eq 1 && "${kernel_images[0]}" == linux-image-6.12.*+deb12-amd64 ]] || {
  echo "ISO must contain exactly one Debian 12 LTS 6.12 kernel: ${kernel_images[*]}" >&2
  exit 2
}
# Debian 12.15 ships shim 16.1-2 dual-signed by the Microsoft UEFI CA 2011 and
# 2023, so Secure Boot also starts on PCs whose firmware trusts only the 2023
# CA. An older, 2011-only shim must not reach a release image.
shim_version="$(dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W -f='${Version}' shim-signed)"
dpkg --compare-versions "$shim_version" ge '1.51~1+deb12u1' || {
  echo "ISO shim is not the dual-signed (2011 and 2023 CA) Debian build: $shim_version" >&2
  exit 2
}
for firmware_dir in amdgpu i915 nvidia intel/sof intel-ucode amd-ucode; do
  find "$SQUASH_MOUNT/usr/lib/firmware/$firmware_dir" -type f -print -quit 2>/dev/null | grep -q . || {
    echo "firmware directory missing or empty in ISO: $firmware_dir" >&2
    exit 2
  }
done
# Both vendors' early microcode must be in every live initramfs, whatever CPU
# built the image (etc/default/amd64-microcode forces AMD's "early" mode).
python3 - "$ISO_MOUNT/live" <<'PY' || exit 2
import pathlib
import sys

WANTED = {"kernel/x86/microcode/AuthenticAMD.bin", "kernel/x86/microcode/GenuineIntel.bin"}
initrds = sorted(pathlib.Path(sys.argv[1]).glob("initrd.img*"))
if not initrds:
    sys.exit("no live initramfs in ISO")
for initrd in initrds:
    data = initrd.read_bytes()[: 256 * 1024 * 1024]
    names, offset = set(), 0
    # Early microcode is one or more uncompressed newc cpio archives in front
    # of the compressed main archive.
    while data.startswith(b"070701", offset):
        size = int(data[offset + 54:offset + 62], 16)
        name_size = int(data[offset + 94:offset + 102], 16)
        name = data[offset + 110:offset + 110 + name_size - 1].decode("ascii", "replace")
        offset = (offset + 110 + name_size + 3) & ~3
        offset = (offset + size + 3) & ~3
        if name == "TRAILER!!!":
            while offset < len(data) and data[offset] == 0:
                offset += 1
        else:
            names.add(name.removeprefix("./"))
    missing = sorted(WANTED - names)
    if missing:
        sys.exit(f"early microcode missing from {initrd.name}: {missing}")
PY
# Every layout the shipped wizard offers must exist for X and the console.
{ sudo chroot "$SQUASH_MOUNT" /usr/bin/python3 -B -sP -c '
from beamo_wipe import keyboard
for layout in keyboard.LAYOUTS.values():
    print(layout.xkb_layout, layout.console_map)
'; } >"$EVIDENCE_DIR/keyboard-layouts.txt"
[[ -s "$EVIDENCE_DIR/keyboard-layouts.txt" ]] || { echo "no keyboard layouts listed" >&2; exit 2; }
while read -r xkb_layout console_map; do
  [[ "$xkb_layout" =~ ^[a-z]+$ && "$console_map" =~ ^[a-z0-9-]+$ ]] || {
    echo "unexpected keyboard layout name: $xkb_layout $console_map" >&2; exit 2; }
  [[ -f "$SQUASH_MOUNT/usr/share/X11/xkb/symbols/$xkb_layout" ]] || {
    echo "X keyboard layout missing from ISO: $xkb_layout" >&2; exit 2; }
  find "$SQUASH_MOUNT/usr/share/keymaps" -name "${console_map}.kmap.gz" -print -quit \
    2>/dev/null | grep -q . || {
    echo "console keymap missing from ISO: $console_map" >&2; exit 2; }
done <"$EVIDENCE_DIR/keyboard-layouts.txt"
# Debian bookworm's libparted2 on amd64 has a hard dependency on dmidecode.
# Pinned nwipe needs libparted; its mandatory --quiet argument anonymizes the
# unique disk and DMI values. Keep the dependency intact and prove that its
# helpers have no set-id or non-root write permissions.
if ! dpkg-query --admindir="$SQUASH_MOUNT/var/lib/dpkg" -W \
    -f='${db:Status-Abbrev}' dmidecode 2>/dev/null | grep -q '^ii'; then
  echo "required libparted2 dependency missing from ISO: dmidecode" >&2
  exit 2
fi
for helper in dmidecode biosdecode ownership vpddecode; do
  helper_path="$SQUASH_MOUNT/usr/sbin/$helper"
  [[ -f "$helper_path" ]] || { echo "dmidecode helper missing: $helper" >&2; exit 2; }
  if find "$helper_path" \( ! -user root -o ! -group root -o -perm /6022 \) -print -quit | grep -q .; then
    echo "unsafe dmidecode helper permissions: $helper" >&2
    exit 2
  fi
done
if command -v debsecan >/dev/null 2>&1; then
  # Only the Debian security-tracker download is retried (main 5474da80 lost
  # it once). Any other debsecan failure, or three failed downloads, stops.
  debsecan_ok=0
  for debsecan_try in 1 2 3; do
    if debsecan --suite bookworm --only-fixed --format packages \
      --status "$SQUASH_MOUNT/var/lib/dpkg/status" \
      >"$EVIDENCE_DIR/fixed-vulnerabilities.txt" 2>"$RUN_ROOT/debsecan-stderr.txt"; then
      debsecan_ok=1
    fi
    cat "$RUN_ROOT/debsecan-stderr.txt" >&2
    if [[ "$debsecan_ok" == 1 ]] || ! grep -q '^error: while downloading ' "$RUN_ROOT/debsecan-stderr.txt"; then
      break
    fi
    if (( debsecan_try < 3 )); then
      log "debsecan tracker download failed (try $debsecan_try of 3); retrying in 30 s"
      sleep 30
    fi
  done
  if [[ "$debsecan_ok" != 1 ]]; then
    echo "debsecan failed; the image vulnerability gate did not run" >&2
    exit 2
  fi
  if [[ -s "$EVIDENCE_DIR/fixed-vulnerabilities.txt" ]]; then
    echo "ISO contains packages with fixed Debian vulnerabilities" >&2
    exit 2
  fi
else
  echo "debsecan is required for the image vulnerability gate" >&2
  exit 2
fi
log "live filesystem package and permission policy verified"
# Import the actual shipped GTK runtime from the read-only image. No device
# nodes or host filesystem are mounted into this dependency check.
{ sudo chroot "$SQUASH_MOUNT" /usr/bin/python3 -B -sP -c '
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk
from beamo_wipe.ui.accessible_wizard import AccessibleWizard
assert Gtk.get_major_version() == 3
print("Shipped GTK 3 and accessible wizard import passed")
'; } >"$EVIDENCE_DIR/accessible-runtime.txt"
for helper in mount umount unshare sync orca pulseaudio dbus-run-session; do
  [[ -x "$SQUASH_MOUNT/usr/bin/$helper" ]] || {
    echo "required runtime helper missing from ISO: $helper" >&2
    exit 2
  }
done
find "$SQUASH_MOUNT/lib/modules" -type f -name 'vfat.ko*' -print -quit | grep -q . || {
  echo "FAT32 kernel module missing from ISO" >&2
  exit 2
}
find "$SQUASH_MOUNT/lib/modules" -type f -name 'exfat.ko*' -print -quit | grep -q . || {
  echo "exFAT kernel module missing from ISO" >&2
  exit 2
}
grep -q '^PrivateMounts=yes$' \
  "$SQUASH_MOUNT/etc/systemd/system/beamo-wipe-kiosk.service" || {
  echo "kiosk private mount namespace is missing" >&2
  exit 2
}
LOGIND_POLICY="$SQUASH_MOUNT/etc/systemd/logind.conf.d/beamo-kiosk.conf"
SLEEP_POLICY="$SQUASH_MOUNT/etc/systemd/sleep.conf.d/beamo-kiosk.conf"
XORG_POLICY="$SQUASH_MOUNT/etc/X11/xorg.conf.d/10-beamo.conf"
[[ -f "$LOGIND_POLICY" && -f "$SLEEP_POLICY" && -f "$XORG_POLICY" ]] || {
  echo "live-session power policy missing from ISO" >&2
  exit 2
}
grep -q '^HandleLidSwitch=ignore$' "$LOGIND_POLICY" || {
  echo "logind lid policy is not ignore" >&2
  exit 2
}
grep -q '^HandlePowerKey=ignore$' "$LOGIND_POLICY" || {
  echo "logind power-key policy is not ignore" >&2
  exit 2
}
grep -q '^IdleAction=ignore$' "$LOGIND_POLICY" || {
  echo "logind idle action is not ignore" >&2
  exit 2
}
grep -q '^AllowSuspend=no$' "$SLEEP_POLICY" || {
  echo "OS suspend is not refused" >&2
  exit 2
}
grep -q 'Option "BlankTime" "10"' "$XORG_POLICY" || {
  echo "display blanking policy missing" >&2
  exit 2
}
grep -q 'Option "SuspendTime" "0"' "$XORG_POLICY" || {
  echo "Xorg suspend time is not display-idle zero" >&2
  exit 2
}
for unit in sleep.target suspend.target hibernate.target hybrid-sleep.target \
  suspend-then-hibernate.target
do
  [[ "$(readlink "$SQUASH_MOUNT/etc/systemd/system/${unit}" 2>/dev/null || true)" == /dev/null ]] || {
    echo "sleep unit is not masked: $unit" >&2
    exit 2
  }
done
[[ "$(readlink "$SQUASH_MOUNT/etc/systemd/system/ctrl-alt-del.target" 2>/dev/null || true)" == /dev/null ]] || {
  echo "Ctrl+Alt+Del reboot target is not masked" >&2
  exit 2
}
grep -q '^CtrlAltDelBurstAction=none$' \
  "$SQUASH_MOUNT/etc/systemd/system.conf.d/beamo-kiosk.conf" 2>/dev/null || {
  echo "Ctrl+Alt+Del burst reboot is not disabled" >&2
  exit 2
}
grep -Eq '^kernel\.sysrq[[:space:]]*=[[:space:]]*0$' \
  "$SQUASH_MOUNT/etc/sysctl.d/90-beamo-kiosk.conf" 2>/dev/null || {
  echo "Magic SysRq is not disabled" >&2
  exit 2
}
if grep -R -l 'xfce4-power-manager\|gnome-settings-daemon-power\|power-profiles-daemon' \
  "$SQUASH_MOUNT/var/lib/dpkg/status" 2>/dev/null | grep -q .; then
  echo "desktop power manager present in ISO" >&2
  exit 2
fi
log "live-session power policy present in squashfs"
for symbol in 'def export_to_new_usb(' 'def write_report_bundle(' 'def verify_report_bundle('; do
  grep -qF "$symbol" \
    "$SQUASH_MOUNT/usr/lib/python3/dist-packages/beamo_wipe/support_export.py" || {
    echo "shipped report workflow is incomplete: $symbol" >&2
    exit 2
  }
done

# Prepare the second-USB fixture. It is a whole-disk FAT32 image backed only by
# a private regular file. A short host-namespace crash probe establishes that
# `unshare --mount --propagation private` cannot leak a child mount; the actual
# shipped export_to_new_usb -> private worker path is exercised in QEMU below.
qemu-img create -f raw "$REPORT_RAW" 64M >"$EVIDENCE_DIR/report-image.txt" 2>&1
mkfs.vfat -F 32 -n BEAMO_RPT "$REPORT_RAW" >>"$EVIDENCE_DIR/report-image.txt" 2>&1
REPORT_LOOP_RO=0
REPORT_LOOP="$(sudo losetup --find --show "$REPORT_RAW")"
prove_unmounted_loop report "$REPORT_LOOP" "$REPORT_RAW" 0
# A killed helper must not leak its mount into the kiosk/service namespace.
# unshare runs the child in a private namespace; exit 137 is intentional.
crash_code=0
# Redirect is intentionally opened by the unprivileged CI shell into its own
# mode-0700 evidence directory; only unshare/mount need sudo.
# shellcheck disable=SC2024
sudo unshare --mount --propagation private -- \
  sh -c 'mount -t vfat -o rw,nodev,nosuid,noexec,nosymfollow,umask=077 "$1" "$2" && kill -KILL $$' \
  sh "$REPORT_LOOP" "$REPORT_MOUNT" \
  >"$EVIDENCE_DIR/report-helper-crash.txt" 2>&1 || crash_code=$?
[[ "$crash_code" == 137 ]] || {
  echo "private report helper crash probe returned $crash_code, expected 137" >&2
  exit 2
}
if findmnt -rn -S "$REPORT_LOOP" | grep -q .; then
  echo "private report helper leaked a mount after crashing" >&2
  exit 2
fi
prove_unmounted_loop report "$REPORT_LOOP" "$REPORT_RAW" 0
detach_owned_loop report "$REPORT_LOOP" "$REPORT_RAW" 0
REPORT_LOOP=""
REPORT_LOOP_RO=""
log "private report helper crash left no host-namespace mount"
install -m 0700 "$SHIPPED_NWIPE" "$NWIPE_BIN"
shipped_sha="$(sha256sum "$SHIPPED_NWIPE" | awk '{print $1}')"
copied_sha="$(sha256sum "$NWIPE_BIN" | awk '{print $1}')"
[[ "$shipped_sha" == "$copied_sha" ]] || { echo "nwipe copy changed" >&2; exit 2; }
sudo umount "$SQUASH_MOUNT"
SQUASH_MOUNTED=0

# Exercise the complete owner, boot-exclusion, token and countdown state
# machine with fake disks only. No device node is opened by these tests.
BEAMO_WIPE_DRY_RUN=1 python3 -m pytest -q \
  tests/test_confirmation_gates.py \
  tests/test_boot_exclusion_fails_closed.py \
  >"$EVIDENCE_DIR/fake-disk-e2e.txt" 2>&1
log "fake-disk confirmation and boot-exclusion checks passed"

# Destructive process-boundary checks use newly-created sparse raw files
# attached to loop nodes whose backing files are re-proved before each run.
# Each production method gets its own 64 MiB fixture. Timeouts bound the
# fixture, not the method definition.
prefill_raw() {
  local path="$1"
  python3 - "$path" "$HOST_METHOD_BYTES" <<'PY'
import pathlib
import sys

path = pathlib.Path(sys.argv[1])
total = int(sys.argv[2])
chunk = b"\xa5" * (1024 * 1024)
written = 0
with path.open("r+b") as stream:
    while written < total:
        n = min(len(chunk), total - written)
        stream.write(chunk[:n])
        written += n
PY
  if cmp -n 1048576 "$path" /dev/zero >/dev/null 2>&1; then
    echo "disposable target prefill did not produce nonzero bytes" >&2
    return 1
  fi
}

run_host_method_boundary() {
  local case="$1" nwipe_method="$2" verify="$3" timeout_s="$4"
  local raw="$RUN_ROOT/host-${case}.raw"
  local logf="$EVIDENCE_DIR/host-${case}.log"
  local out="$EVIDENCE_DIR/host-${case}-nwipe.txt"
  qemu-img create -f raw "$raw" "${HOST_METHOD_BYTES}" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  prefill_raw "$raw"
  # Rebind TARGET_RAW so cleanup detaches this method's loop, not a stale path.
  TARGET_RAW="$raw"
  LOOP="$(sudo losetup --find --show "$raw")"
  [[ "$LOOP" =~ ^/dev/loop[0-9]+$ ]] || {
    echo "unexpected loop device path" >&2
    return 1
  }
  prove_unmounted_loop target "$LOOP" "$raw" 0
  prove_unmounted_loop boot "$BOOT_LOOP" "$ISO" 1
  log "host method $case loop identities verified"
  local nwipe_code=0
  timeout "$timeout_s" "$NWIPE_BIN" --autonuke --nogui --nowait --quiet \
    --method="$nwipe_method" --rounds=1 --verify="$verify" --noblank \
    --exclude="$BOOT_LOOP" --logfile="$logf" --PDFreportpath=noPDF "$LOOP" \
    >"$out" 2>&1 || nwipe_code=$?
  [[ "$nwipe_code" == 0 ]] || {
    echo "nwipe $case boundary run failed: $nwipe_code" >&2
    return 1
  }
  grep -Eq 'quiet[[:space:]]*=[[:space:]]*1' "$logf" || {
    echo "nwipe $case did not confirm anonymized logging" >&2
    return 1
  }
  if ! python3 - "$logf" "$nwipe_method" "$verify" "$LOOP" <<'PY'
import pathlib
import re
import sys

raw_log = pathlib.Path(sys.argv[1]).read_bytes()
method, verify, target = sys.argv[2:5]
if not raw_log.endswith(b"\n"):
    raise SystemExit("nwipe host log ended mid-record")
log = raw_log.decode("utf-8", "replace")
labels = {"zero": "Fill With Zeros", "prng": "PRNG Stream", "dodshort": "DoD Short"}
def unique_option(name, expected):
    pattern = (rf"(?m)^(?:\[[^\]\r\n]*\][ \t]*)?"
               rf"(?:(?:debug|info|notice|warning):[ \t]*)?[ \t]*"
               rf"{re.escape(name)}[ \t]*=[ \t]*([^\r\n]*)$")
    matches = list(re.finditer(pattern, log))
    if len(matches) != 1 or matches[0][1].strip() != expected:
        raise SystemExit(f"nwipe log has missing or conflicting {name} setting")
    return matches[0]

method_at = unique_option("method", labels[method])
verify_at = unique_option("verify", f"{0 if verify == 'off' else 1} ({'off' if verify == 'off' else 'last pass'})")
rounds_at = unique_option("rounds", "1")
target_name = target.rsplit("/", 1)[-1]
status_row = rf"^[ \t]*!?[ \t]*(?:{re.escape(target_name)}|{re.escape(target)})[ \t]*\|[ \t]*([^|]+)\|"
statuses = list(re.finditer(status_row, log, re.M))
success_at = statuses[-1] if statuses and statuses[-1][1].strip() == "Erased" else None
if any(row[1].strip() in {"-FAILED-", "UABORTED", "INSANITY"} for row in statuses):
    raise SystemExit("nwipe reported a target failure")
if not success_at:
    raise SystemExit("nwipe log is missing target success")
if not all(m.start() < success_at.start() for m in (method_at, verify_at, rounds_at)):
    raise SystemExit("nwipe success marker appeared before method/verify/rounds configuration")
passes = 3 if method == "dodshort" else 1
cursor = max(m.end() for m in (method_at, verify_at, rounds_at))
def phase_at(marker, cursor):
    # Pinned nwipe emits one timestamped notice per completed phase. Match a
    # complete line so /dev/loop0p1 cannot prove work on /dev/loop0.
    pattern = (r"(?m)^(?:\[[^\]\r\n]+\][ \t]*)?"
               r"(?:(?:debug|info|notice|warning):[ \t]*)?[ \t]*"
               + re.escape(marker) + r"[ \t]*$")
    found = re.search(pattern, log[cursor:success_at.start()])
    if not found:
        raise SystemExit("nwipe overwrite phase missing or out of order")
    return cursor + found.end()

for number in range(1, passes + 1):
    cursor = phase_at(f"Starting pass {number}/{passes}, round 1/1, on {target}", cursor)
    if number == passes and verify == "last":
        cursor = phase_at(f"Verifying pass {number} of {passes}, round 1 of 1, on {target}", cursor)
        cursor = phase_at(f"Verified pass {number} of {passes}, round 1 of 1, on '{target}'.", cursor)
    cursor = phase_at(f"Finished pass {number}/{passes}, round 1/1, on {target}", cursor)
if verify == "off" and "Verifying pass" in log:
    raise SystemExit("nwipe unexpectedly verified an unverified method")

PY
  then
    echo "nwipe $case operation phases are not in the expected order" >&2
    return 1
  fi
  sync
  if [[ "$nwipe_method" == zero ]]; then
    cmp -n "$HOST_METHOD_BYTES" "$raw" /dev/zero >/dev/null 2>&1 || {
      echo "nwipe $case reported success but disposable target is not all zero" >&2
      return 1
    }
  else
    if ! python3 - "$raw" "$HOST_METHOD_BYTES" <<'PY'
import pathlib
import sys

path, expected_size = pathlib.Path(sys.argv[1]), int(sys.argv[2])
if path.stat().st_size != expected_size:
    raise SystemExit("host target readback size mismatch")
with path.open("rb") as stream:
    while chunk := stream.read(1024 * 1024):
        # A one-byte write per sector removes every whole A5 run without
        # actually overwriting the disposable target. A genuine PRNG pass
        # averages two A5 bytes per sector. Reject >32 A5 bytes or any
        # contiguous run of 16, both far beyond ordinary PRNG variation.
        for offset in range(0, len(chunk), 512):
            sector = chunk[offset : offset + 512]
            if sector.count(0xA5) > 32 or b"\xa5" * 16 in sector:
                raise SystemExit("host target retained prefill in a sector")
            if sector.count(sector[0]) == len(sector):
                raise SystemExit("host random final pass left a constant sector")
PY
    then
      echo "nwipe $case left an untouched prefill sector or changed the target size" >&2
      return 1
    fi
  fi
  prove_unmounted_loop target "$LOOP" "$raw" 0
  detach_owned_loop target "$LOOP" "$raw" 0
  LOOP=""
  TARGET_RAW="$RUN_ROOT/target.raw"
  log "pinned nwipe $case boundary verified"
}

BOOT_LOOP="$(sudo losetup --find --show --read-only "$ISO")"
[[ "$BOOT_LOOP" =~ ^/dev/loop[0-9]+$ ]] || {
  echo "unexpected boot loop device path" >&2
  exit 2
}
prove_unmounted_loop boot "$BOOT_LOOP" "$ISO" 1
while IFS='|' read -r case key nwipe_method verify outcome host_timeout guest_timeout serial; do
  [[ -n "$case" ]] || continue
  run_host_method_boundary "$case" "$nwipe_method" "$verify" "$host_timeout"
  run_host_method_boundary "${case}-repeat" "$nwipe_method" "$verify" "$host_timeout"
done <<<"$METHOD_CASES"
log "pinned nwipe boundary and anonymized logging verified for all methods"

# A non-block target must never return success. Cancellation races are covered
# by the fake-device Python suite above without touching a host disk.
bad_code=0
timeout 5 "$NWIPE_BIN" --autonuke --nogui --nowait --quiet --method=zero \
  --rounds=1 --verify=off --noblank --exclude="$BOOT_LOOP" \
  --logfile="$RUN_ROOT/bad.log" --PDFreportpath=noPDF "$RUN_ROOT/not-a-device" \
  >"$EVIDENCE_DIR/nwipe-invalid-target.txt" 2>&1 || bad_code=$?
[[ "$bad_code" != 0 ]] || { echo "nwipe accepted a non-block target" >&2; exit 2; }
prove_unmounted_loop boot "$BOOT_LOOP" "$ISO" 1
detach_owned_loop boot "$BOOT_LOOP" "$ISO" 1
BOOT_LOOP=""

# BIOS and UEFI get only the ISO and disposable qcow2 files. Each production
# method gets an isolated BIOS journey, its own 64 MiB target, and its own
# FAT32 report image. UEFI still has to reach the real Tk owner screen.
make_guest_target() {
  local img="$1"
  qemu-img create -f qcow2 "$img" "${HOST_METHOD_BYTES}" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  qemu-io -f qcow2 -c "write -P 0xa5 0 $HOST_METHOD_BYTES" "$img" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
}

make_report_image() {
  local img="$1" filesystem="${2:-vfat}"
  qemu-img create -f raw "$img" 64M >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  if [[ "$filesystem" == exfat ]]; then
    # Many new USB sticks ship exFAT; the export accepts exFAT 1.0 too.
    mkfs.exfat -L BEAMO_RPT "$img" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  else
    mkfs.vfat -F 32 -n BEAMO_RPT "$img" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  fi
}

assert_guest_overwrite() {
  local case="$1" nwipe_method="$2" img="$3"
  local raw="$RUN_ROOT/guest-${case}-readback.raw" code=0
  # A pattern mismatch and an I/O failure share qemu-io's nonzero status.
  # Require successful conversion before inspecting the complete fixture.
  qemu-img convert -f qcow2 -O raw "$img" "$raw" \
    >"$EVIDENCE_DIR/guest-${case}-readback.txt" 2>&1 || return 1
  python3 - "$raw" "$nwipe_method" "$HOST_METHOD_BYTES" \
    >>"$EVIDENCE_DIR/guest-${case}-readback.txt" <<'PY' || code=$?
import hashlib
import pathlib
import sys

path, method, expected_size = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
if path.stat().st_size != expected_size:
    raise SystemExit("guest readback size mismatch")
digest = hashlib.sha256()
with path.open("rb") as stream:
    while chunk := stream.read(1024 * 1024):
        if method == "zero":
            if chunk != bytes(len(chunk)):
                raise SystemExit("guest target was not completely zeroed")
        else:
            for offset in range(0, len(chunk), 512):
                sector = chunk[offset : offset + 512]
                if sector.count(0xA5) > 32 or b"\xa5" * 16 in sector:
                    raise SystemExit("guest target retained prefill in a sector")
                if sector.count(sector[0]) == len(sector):
                    raise SystemExit("guest random final pass left a constant sector")
        digest.update(chunk)
print(f"verified_bytes={expected_size}")
print(f"readback_sha256={digest.hexdigest()}")
PY
  rm -f -- "$raw"
  [[ "$code" == 0 ]] || return "$code"
  log "shipped Wizard $case overwrote the complete guest target prefill"
}

qmp_request() {
  local socket_path="$1" action="$2" value="${3:-}"
  python3 - "$socket_path" "$action" "$value" <<'PY'
import json
import socket
import sys

socket_path, action, value = sys.argv[1:]

with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
    client.settimeout(10)
    client.connect(socket_path)
    pending = b""

    def receive():
        global pending
        while b"\n" not in pending:
            chunk = client.recv(65536)
            if not chunk:
                raise RuntimeError("QMP closed before replying")
            pending += chunk
        line, pending = pending.split(b"\n", 1)
        return json.loads(line.strip())

    def execute(command, arguments, request_id):
        message = {"execute": command, "arguments": arguments, "id": request_id}
        client.sendall(json.dumps(message, separators=(",", ":")).encode() + b"\r\n")
        while True:
            reply = receive()
            if reply.get("id") != request_id:
                continue
            if "error" in reply:
                raise RuntimeError(f"QMP {command} failed: {reply['error']}")
            return reply.get("return")

    greeting = receive()
    if "QMP" not in greeting:
        raise RuntimeError("invalid QMP greeting")
    execute("qmp_capabilities", {}, "capabilities")
    if action == "query":
        execute("query-status", {}, "query")
    elif action == "key-tap":
        key = {"type": "qcode", "data": value}
        execute(
            "send-key",
            {"keys": [key], "hold-time": 100},
            action,
        )
    elif action in {"key-down", "key-up"}:
        key = {"type": "qcode", "data": value}
        execute(
            "input-send-event",
            {
                "events": [
                    {
                        "type": "key",
                        "data": {"down": action == "key-down", "key": key},
                    }
                ]
            },
            action,
        )
    elif action == "key-sequence":
        # One QMP command queues every press and release in order, so the
        # guest receives the whole sequence or (before its keyboard is
        # ready) none of it, never a later key without an earlier one.
        events = []
        for name in value.split(","):
            key = {"type": "qcode", "data": name}
            for down in (True, False):
                events.append({"type": "key", "data": {"down": down, "key": key}})
        execute("input-send-event", {"events": events}, action)
    elif action == "screendump":
        execute("screendump", {"filename": value, "format": "png"}, "screendump")
    elif action == "hotplug-report":
        execute(
            "blockdev-add",
            {
                "node-name": "beamo-report-node",
                "driver": "raw",
                "read-only": False,
                "file": {"driver": "file", "filename": value},
            },
            "blockdev-add",
        )
        execute(
            "device_add",
            {
                "driver": "usb-storage",
                "drive": "beamo-report-node",
                "id": "beamo-report-usb",
                "bus": "beamo-xhci.0",
                "removable": True,
            },
            "device_add",
        )
    else:
        raise RuntimeError(f"unsupported QMP action: {action}")
PY
}

guest_pid() {
  if [[ "$1" == bios* ]]; then
    printf '%s\n' "$BIOS_PID"
  else
    printf '%s\n' "$UEFI_PID"
  fi
}

record_qemu_cmdline() {
  local out="$1"
  shift
  # Join argv with spaces so multi-token flags such as `-nic none` remain
  # greppable. Per-line printing would split them across lines and the
  # `-nic none` assertion below would never match.
  printf '%s ' "$@" >"$out"
  printf '\n' >>"$out"
  local arg previous="" network_disabled=0
  for arg in "$@"; do
    if [[ "$arg" == *"/dev/"* ]]; then
      echo "ABORT: QEMU command mentions a host block device" >&2
      return 1
    fi
    if [[ "$previous" == -nic ]]; then
      if [[ "$arg" != none || "$network_disabled" == 1 ]]; then
        echo "ABORT: QEMU command enables or repeats guest networking" >&2
        return 1
      fi
      network_disabled=1
    fi
    if [[ "$previous" == -device ]]; then
      # Only the storage and USB controllers used by this gate are expected.
      # An added NIC can otherwise appear even beside `-nic none`.
      case "$arg" in
        qemu-xhci,id=beamo-xhci|usb-storage,drive=beamo-boot-media,serial=BEAMOBOOT,bootindex=1|virtio-blk-pci,drive=beamo-target,serial=*) ;;
        nvme,drive=beamo-target,serial=*|ahci,id=beamo-ahci|ide-hd,drive=beamo-target,bus=beamo-ahci.0,serial=*) ;;
        *) echo "ABORT: QEMU command has an unexpected guest device" >&2; return 1 ;;
      esac
    fi
    case "$arg" in
      -nic)
        if [[ "$network_disabled" == 1 ]]; then
          echo "ABORT: QEMU command repeats -nic" >&2
          return 1
        fi
        ;;
      -nic=*|-net*|-readconfig*|-device=*)
        # A config file can add a NIC after the explicit `-nic none`.
        echo "ABORT: QEMU command has another network option or config file" >&2
        return 1
        ;;
    esac
    previous="$arg"
  done
  [[ "$network_disabled" == 1 && "$previous" != -device ]] || {
    echo "ABORT: QEMU command is missing -nic none or a device argument" >&2
    return 1
  }
}

marker_count() {
  local label="$1" marker="$2" serial
  serial="$EVIDENCE_DIR/${label}-serial.txt"
  [[ -f "$serial" ]] || { printf '0\n'; return 0; }
  awk -v marker="$marker" '
    { sub(/\r$/, "", $0); if ($0 == marker) count++ }
    END { print count + 0 }
  ' "$serial"
}

# Ref 189: the shipped app's read-only Computer check must read this guest's
# firmware facts. Every guest has 1 GiB of memory and no TPM, so Windows 11
# is blocked. Plain OVMF may or may not expose an unenrolled SecureBoot
# variable, so only the Secure Boot guest pins that field.
require_computer_check_marker() {
  local label="$1" pattern serial
  case "$label" in
    secureboot-usb) pattern='^BEAMO_WIPE_CHECK_FW_UEFI_SB_ON_TPM_NONE_MEM_LOW_W11_NO$' ;;
    bios*) pattern='^BEAMO_WIPE_CHECK_FW_BIOS_SB_NA_TPM_NONE_MEM_LOW_W11_NO$' ;;
    uefi*) pattern='^BEAMO_WIPE_CHECK_FW_UEFI_SB_(OFF|SETUP|NA)_TPM_NONE_MEM_LOW_W11_NO$' ;;
    *) echo "QEMU $label has no Computer check expectation" >&2; return 1 ;;
  esac
  serial="$EVIDENCE_DIR/${label}-serial.txt"
  for _attempt in $(seq 1 20); do
    if tr -d '\r' <"$serial" 2>/dev/null | grep -Eq "$pattern"; then
      printf 'QEMU %s reported the expected Computer check\n' "$label" >&2
      return 0
    fi
    sleep 1
  done
  report_marker_summary "$label"
  echo "QEMU $label never reported the expected Computer check marker" >&2
  tr -d '\r' <"$serial" 2>/dev/null | grep -E '^BEAMO_WIPE_CHECK_' >&2 || true
  return 1
}

# Ref 185: the live system's read-only layout check of its own boot disk.
# Only the full-layout image has the state and cache areas; the system image
# has partition 1 only, and an ISO boots from a CD-ROM, which has no layout.
require_usb_layout_marker() {
  local label="$1" marker serial
  case "$label" in
    *-full-usb) marker=BEAMO_WIPE_USB_LAYOUT_FULL ;;
    *-usb) marker=BEAMO_WIPE_USB_LAYOUT_SYSTEM ;;
    *) marker=BEAMO_WIPE_USB_LAYOUT_UNKNOWN ;;
  esac
  serial="$EVIDENCE_DIR/${label}-serial.txt"
  for _attempt in $(seq 1 20); do
    if tr -d '\r' <"$serial" 2>/dev/null | grep -Fxq "$marker"; then
      printf 'QEMU %s reported USB layout %s\n' "$label" "$marker" >&2
      return 0
    fi
    sleep 1
  done
  echo "QEMU $label never reported $marker" >&2
  tr -d '\r' <"$serial" 2>/dev/null | grep -E '^BEAMO_WIPE_USB_LAYOUT_[A-Z]+$' >&2 || true
  return 1
}

# Refs 186/187: every boot loads the firewall and starts no network service;
# only an install journey may start one (D186-5).
require_network_off_marker() {
  local label="$1" serial lines
  serial="$EVIDENCE_DIR/${label}-serial.txt"
  for _attempt in $(seq 1 20); do
    lines="$(tr -d '\r' <"$serial" 2>/dev/null || true)"
    if grep -Fxq BEAMO_WIPE_NETWORK_RUNNING <<<"$lines"; then
      break
    fi
    if grep -Fxq BEAMO_WIPE_FIREWALL_ACTIVE <<<"$lines" \
      && grep -Fxq BEAMO_WIPE_NETWORK_OFF <<<"$lines"; then
      printf 'QEMU %s booted with the firewall loaded and no network service\n' "$label" >&2
      return 0
    fi
    sleep 1
  done
  echo "QEMU $label did not prove the firewall is loaded and the network is off" >&2
  return 1
}

report_marker_summary() {
  local label="$1" marker count
  for marker in \
    BEAMO_WIPE_KIOSK_READY \
    BEAMO_WIPE_STAGE_STARTING \
    BEAMO_WIPE_STAGE_BOOT_USB \
    BEAMO_WIPE_STAGE_FINDING \
    BEAMO_WIPE_STAGE_DONE \
    BEAMO_WIPE_STAGE_FAILED \
    BEAMO_WIPE_STAGE_STALLED \
    BEAMO_WIPE_RECOVERY_TMP_NOT_VOLATILE \
    BEAMO_WIPE_RECOVERY_UNAVAILABLE \
    BEAMO_WIPE_UI_MODE=accessible \
    BEAMO_WIPE_SAFE_VIDEO=1 \
    BEAMO_WIPE_GRAPHICAL_FAILED \
    BEAMO_WIPE_X_FB0=1 \
    BEAMO_WIPE_X_FB0=0 \
    BEAMO_WIPE_X_DRI=1 \
    BEAMO_WIPE_X_DRI=0 \
    BEAMO_WIPE_X_LOG_MISSING \
    BEAMO_WIPE_X_NO_SCREENS \
    BEAMO_WIPE_X_NO_DEVICES \
    BEAMO_WIPE_X_MODESET_ERROR \
    BEAMO_WIPE_X_FBDEV_ERROR \
    BEAMO_WIPE_X_FB_NOT_FOUND \
    BEAMO_WIPE_X_FB_OPEN_FAILED \
    BEAMO_WIPE_X_FB_GET_INFO_FAILED \
    BEAMO_WIPE_X_FB_PUT_VAR_FAILED \
    BEAMO_WIPE_X_FB_MODE_MODIFIED \
    BEAMO_WIPE_X_FB_MODE_INIT_FAILED \
    BEAMO_WIPE_X_FB_MMAP_FAILED \
    BEAMO_WIPE_X_FB_DEPTH_UNSUPPORTED \
    BEAMO_WIPE_X_FB_SHADOW_FAILED \
    BEAMO_WIPE_X_FB_VISUAL_FAILED \
    BEAMO_WIPE_X_FB_TYPE_UNSUPPORTED \
    BEAMO_WIPE_X_SCREEN_INIT_FAILED \
    BEAMO_WIPE_X_NO_USABLE_SCREEN \
    BEAMO_WIPE_X_VESA_ERROR \
    BEAMO_WIPE_X_MODULE_MISSING \
    BEAMO_WIPE_X_FATAL \
    BEAMO_WIPE_ACCESSIBLE_SCREEN_KEYBOARD \
    BEAMO_WIPE_SCREEN_SPLASH \
    BEAMO_WIPE_SCREEN_KEYBOARD \
    BEAMO_WIPE_SCREEN_WHAT \
    BEAMO_WIPE_SCREEN_OWNER \
    BEAMO_WIPE_OWNER_CHECKED \
    BEAMO_WIPE_CONFIRM_FOCUSED \
    BEAMO_WIPE_CONFIRM_UNFOCUSED \
    BEAMO_WIPE_CONFIRM_MATCHED \
    BEAMO_WIPE_SCREEN_PICK \
    BEAMO_WIPE_SCREEN_PICK_BLOCKED \
    BEAMO_WIPE_SCREEN_PICK_EMPTY \
    BEAMO_WIPE_DISCOVERY_BOOT_UNIDENTIFIED \
    BEAMO_WIPE_DISCOVERY_DEPENDENCY_MISSING \
    BEAMO_WIPE_DISCOVERY_DISCOVERY_COMMAND_FAILED \
    BEAMO_WIPE_DISCOVERY_DISCOVERY_FAILED \
    BEAMO_WIPE_DISCOVERY_DISCOVERY_INVALID \
    BEAMO_WIPE_DISCOVERY_DISCOVERY_TIMEOUT \
    BEAMO_WIPE_DISCOVERY_ENGINE_START_FAILED \
    BEAMO_WIPE_DISCOVERY_GRAPHICAL_UNAVAILABLE \
    BEAMO_WIPE_DISCOVERY_RECOVERY_INDETERMINATE \
    BEAMO_WIPE_DISCOVERY_IDENTITY_REJECTED \
    BEAMO_WIPE_DISCOVERY_IO_FAILED \
    BEAMO_WIPE_DISCOVERY_NO_ELIGIBLE_DISKS \
    BEAMO_WIPE_DISCOVERY_PERMISSION_DENIED \
    BEAMO_WIPE_DISCOVERY_PREFLIGHT_REJECTED \
    BEAMO_WIPE_DISCOVERY_REDISCOVERY_FAILED \
    BEAMO_WIPE_DISCOVERY_REFRESH_FAILED \
    BEAMO_WIPE_DISCOVERY_STARTUP_REFUSED \
    BEAMO_WIPE_DISCOVERY_UNEXPECTED_STARTUP_FAILURE \
    BEAMO_WIPE_BOOT_FINDMNT_MULTIROW \
    BEAMO_WIPE_BOOT_SOURCE_UNRESOLVED \
    BEAMO_WIPE_BOOT_SOURCE_LOOP \
    BEAMO_WIPE_BOOT_SOURCE_TYPED \
    BEAMO_WIPE_BOOT_SOURCE_DEVICE \
    BEAMO_WIPE_BOOT_SOURCE_OVERLAY \
    BEAMO_WIPE_BOOT_SOURCE_OTHER \
    BEAMO_WIPE_BOOT_SOURCE_CONFLICT \
    BEAMO_WIPE_RETURN_RESULT_OWNER \
    BEAMO_WIPE_RETURN_RESULT_PICK \
    BEAMO_WIPE_RETURN_RESULT_PICK_BLOCKED \
    BEAMO_WIPE_RETURN_RESULT_PICK_EMPTY \
    BEAMO_WIPE_RETURN_RESULT_CONFIRM \
    BEAMO_WIPE_RETURN_RESULT_METHOD \
    BEAMO_WIPE_RETURN_RESULT_LAST_CHANCE \
    BEAMO_WIPE_RETURN_RESULT_WORKING \
    BEAMO_WIPE_RETURN_RESULT_DONE \
    BEAMO_WIPE_SCREEN_CONFIRM \
    BEAMO_WIPE_SCREEN_METHOD \
    BEAMO_WIPE_SCREEN_LAST_CHANCE \
    BEAMO_WIPE_SCREEN_WORKING \
    BEAMO_WIPE_SCREEN_DONE \
    BEAMO_WIPE_REPORT_SAVING \
    BEAMO_WIPE_REPORT_SAVED \
    BEAMO_WIPE_REPORT_ERROR \
    BEAMO_WIPE_REPORT_USB_NONE \
    BEAMO_WIPE_REPORT_USB_FOUND \
    BEAMO_WIPE_REPORT_USB_REFUSED \
    BEAMO_WIPE_EXPORT_CONTROLLER_STARTED \
    BEAMO_WIPE_EXPORT_EVIDENCE_VERIFIED \
    BEAMO_WIPE_EXPORT_SCAN_ONE \
    BEAMO_WIPE_EXPORT_SELECT_ONE \
    BEAMO_WIPE_EXPORT_SCAN_TWO \
    BEAMO_WIPE_EXPORT_CONTROLLER_SELECTED \
    BEAMO_WIPE_EXPORT_CONTROLLER_IDENTIFIED \
    BEAMO_WIPE_EXPORT_WORKER_DECODED \
    BEAMO_WIPE_EXPORT_WORKER_SELECTED \
    BEAMO_WIPE_EXPORT_WORKER_IDENTIFIED \
    BEAMO_WIPE_EXPORT_WORKER_OPENED \
    BEAMO_WIPE_EXPORT_RW_MOUNTED \
    BEAMO_WIPE_EXPORT_BUNDLE_WRITTEN \
    BEAMO_WIPE_EXPORT_RW_UNMOUNTED \
    BEAMO_WIPE_EXPORT_RO_MOUNTED \
    BEAMO_WIPE_EXPORT_READBACK_VERIFIED \
    BEAMO_WIPE_EXPORT_RO_UNMOUNTED \
    BEAMO_WIPE_EXPORT_WORKER_FAILED \
    BEAMO_WIPE_EXPORT_FAIL_METADATA \
    BEAMO_WIPE_EXPORT_FAIL_BASELINE \
    BEAMO_WIPE_EXPORT_FAIL_REMOVABLE \
    BEAMO_WIPE_EXPORT_FAIL_COUNT \
    BEAMO_WIPE_EXPORT_FAIL_MOUNTED \
    BEAMO_WIPE_EXPORT_FAIL_LAYOUT \
    BEAMO_WIPE_EXPORT_FAIL_DEVICE_PATH \
    BEAMO_WIPE_EXPORT_FAIL_CHILDREN \
    BEAMO_WIPE_EXPORT_FAIL_AMBIGUOUS \
    BEAMO_WIPE_EXPORT_FAIL_UNSUPPORTED_LAYOUT \
    BEAMO_WIPE_EXPORT_FAIL_PARENT_LINK \
    BEAMO_WIPE_EXPORT_FAIL_VOLUME_PATH \
    BEAMO_WIPE_EXPORT_FAIL_SIZE \
    BEAMO_WIPE_EXPORT_FAIL_FAT32 \
    BEAMO_WIPE_EXPORT_FAIL_OTHER \
    BEAMO_WIPE_KEY_RETURN_RELEASED \
    BEAMO_WIPE_KEY_RETURN_RELEASE_RECEIVED \
    BEAMO_WIPE_KEY_RETURN_RELEASE_SUPERSEDED \
    BEAMO_WIPE_APP_FOCUS_LOST \
    BEAMO_WIPE_APP_FOCUS_LOST_RETURN_HELD \
    BEAMO_WIPE_APP_FOCUS_REGAINED \
    BEAMO_WIPE_XINPUT_LOG_SCANNED \
    BEAMO_WIPE_XINPUT_LOG_MISSING \
    BEAMO_WIPE_XINPUT_LAGGING \
    BEAMO_WIPE_XINPUT_SYN_DROPPED \
    BEAMO_WIPE_XINPUT_CLIENT_BUG \
    BEAMO_WIPE_XINPUT_KERNEL_BUG \
    BEAMO_WIPE_SERIAL_MARKER_DROPPED_EAGAIN \
    BEAMO_WIPE_SERIAL_MARKER_DROPPED_OTHER \
    BEAMO_WIPE_KEY_SPACE_RELEASED
  do
    count="$(marker_count "$label" "$marker")"
    if [[ "$count" -gt 0 ]]; then
      printf 'QEMU %s observed exact marker %s count=%s\n' \
        "$label" "$marker" "$count" >&2
    fi
  done
}

wait_for_qmp() {
  local label="$1" qmp_socket="$2" pid
  pid="$(guest_pid "$label")"
  for _attempt in $(seq 1 100); do
    if [[ -S "$qmp_socket" ]] && qmp_request "$qmp_socket" query >/dev/null 2>&1; then
      return 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "QEMU $label exited before QMP became ready" >&2
      wait "$pid" || true
      return 1
    fi
    sleep 0.1
  done
  echo "QEMU $label QMP socket did not become ready" >&2
  return 1
}

wait_for_marker() {
  local label="$1" marker="$2" limit="$3" pid
  pid="$(guest_pid "$label")"
  for _attempt in $(seq 1 "$limit"); do
    if [[ "$(marker_count "$label" "$marker")" -gt 0 ]]; then
      printf 'QEMU %s reached marker %s\n' "$label" "$marker" >&2
      return 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "QEMU $label exited before marker $marker" >&2
      report_marker_summary "$label"
      wait "$pid" || true
      return 1
    fi
    sleep 1
  done
  # The marker can arrive during the final bounded sleep. Recheck before
  # diagnosing a timeout so the gate cannot report success evidence as absent.
  if [[ "$(marker_count "$label" "$marker")" -gt 0 ]]; then
    printf 'QEMU %s reached marker %s\n' "$label" "$marker" >&2
    return 0
  fi
  report_marker_summary "$label"
  capture_guest_screen "$label"
  echo "QEMU $label never emitted marker $marker" >&2
  return 1
}

# Diagnostics only: what the guest showed when an expected marker never
# came (a guest framebuffer image; never gates a result).
capture_guest_screen() {
  local label="$1" socket_path="$RUN_ROOT/${1}.qmp"
  [[ -S "$socket_path" ]] || return 0
  qmp_request "$socket_path" screendump "$EVIDENCE_DIR/${label}-screen.png" \
    >/dev/null 2>&1 || true
}

wait_for_new_marker() {
  local label="$1" marker="$2" prior="$3" limit="$4" pid
  pid="$(guest_pid "$label")"
  for _attempt in $(seq 1 "$limit"); do
    if [[ "$(marker_count "$label" "$marker")" -gt "$prior" ]]; then
      printf 'QEMU %s reached new marker %s\n' "$label" "$marker" >&2
      return 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "QEMU $label exited before new marker $marker" >&2
      report_marker_summary "$label"
      wait "$pid" || true
      return 1
    fi
    sleep 1
  done
  if [[ "$(marker_count "$label" "$marker")" -gt "$prior" ]]; then
    printf 'QEMU %s reached new marker %s\n' "$label" "$marker" >&2
    return 0
  fi
  report_marker_summary "$label"
  echo "QEMU $label never emitted a new exact marker $marker" >&2
  return 1
}

send_key() {
  local qmp_socket="$1" key="$2"
  qmp_request "$qmp_socket" key-tap "$key"
  sleep 0.4
}

# Choose a boot-menu entry by its shipped hotkey. BIOS (isolinux) selects
# the entry with the hotkey and boots it with Return; GRUB's hotkey boots it
# directly, so UEFI never gets a Return.
#
# On BIOS the hotkey and Return go to the guest together in one QMP command.
# Sent as two taps 0.4 s apart, the hotkey could be dropped before the guest
# keyboard was ready while the Return arrived just after it was, and the
# Return then booted the menu's normal default (main run 44120735113 attempt 2
# and PR #113 run 44120852587 attempt 1: bios-troubleshoot-usb booted the
# normal entry).
send_boot_hotkey() {
  local label="$1" qmp_socket="$2" key="$3"
  if [[ "$label" == bios* ]]; then
    qmp_request "$qmp_socket" key-sequence "$key,ret"
    sleep 0.4
  else
    send_key "$qmp_socket" "$key"
  fi
}

# The kiosk prints KIOSK_READY and then, on the requested entry, its mode
# marker. KIOSK_READY that is still alone a second later means another entry
# booted: stop sending boot keys before they reach the running wizard.
booted_other_entry() {
  local label="$1" mode_marker="$2"
  [[ "$(marker_count "$label" BEAMO_WIPE_KIOSK_READY)" != 0 ]] || return 1
  sleep 1
  [[ "$(marker_count "$label" "$mode_marker")" == 0 ]]
}

send_key_for_marker() {
  local label="$1" qmp_socket="$2" key="$3" marker="$4" limit="$5" release_limit="${6:-20}"
  local prior release_marker="" release_prior=0
  prior="$(marker_count "$label" "$marker")"
  case "$key" in
    ret) release_marker=BEAMO_WIPE_KEY_RETURN_RELEASED ;;
    spc) release_marker=BEAMO_WIPE_KEY_SPACE_RELEASED ;;
  esac
  if [[ -n "$release_marker" ]]; then
    release_prior="$(marker_count "$label" "$release_marker")"
    qmp_request "$qmp_socket" key-down "$key"
    if ! wait_for_new_marker "$label" "$marker" "$prior" "$limit"; then
      qmp_request "$qmp_socket" key-up "$key" || true
      return 1
    fi
    qmp_request "$qmp_socket" key-up "$key"
    # Recover an unacknowledged emulator event by retrying only the idempotent
    # release, never the press that might confirm erasure. A fresh guest
    # release acknowledgement is still mandatory within the selected bound.
    for release_attempt in $(seq 1 "$release_limit"); do
      if [[ "$(marker_count "$label" "$release_marker")" -gt "$release_prior" ]]; then
        return 0
      fi
      if [[ "$release_attempt" == 5 || "$release_attempt" == 10 ]]; then
        qmp_request "$qmp_socket" key-up "$key"
      fi
      sleep 1
    done
    wait_for_new_marker "$label" "$release_marker" "$release_prior" 1
    return
  fi
  qmp_request "$qmp_socket" key-tap "$key"
  wait_for_new_marker "$label" "$marker" "$prior" "$limit"
}

# Start the erase with one Return press on the explicitly focused Erase now.
#
# Hosted runs 41528619370 and 43920534790 (attempts 1 and 2) lost the
# release of this press. In every passing journey the guest acknowledged it
# between the first Working draw and Working's own redraw once the erase
# launched. In each failure the key-up, sent only after the 1 s serial poll
# saw Working, arrived after that redraw and Tk never acknowledged it.
# Re-sending key-up cannot recover a lost release: the guest kernel ignores a
# release for a key it already counts as up. So release as soon as the guest
# proves it accepted this one press (RETURN_RESULT_CHECKING: exactly one
# advance, erase not launched yet), polled every 0.1 s, while the screen is
# stable. The fresh release acknowledgement stays mandatory, Working must
# still follow, and the press is never repeated.
#
# The guest names the screen it reached after handling the press. When the
# pre-erase check finishes inside the Return handler it reports
# RETURN_RESULT_WORKING instead of RETURN_RESULT_CHECKING (main run
# 44068634926 attempt 1: Checking was drawn, then WORKING was reported, and
# the erase completed). Either new marker proves the one press was accepted.
start_erase_with_return() {
  local label="$1" qmp_socket="$2" limit="${3:-20}" release_limit="${4:-20}"
  local checking_marker=BEAMO_WIPE_RETURN_RESULT_CHECKING
  local working_result_marker=BEAMO_WIPE_RETURN_RESULT_WORKING
  local release_marker=BEAMO_WIPE_KEY_RETURN_RELEASED
  local checking_prior working_result_prior working_prior release_prior done_prior
  local accepted_marker=""
  checking_prior="$(marker_count "$label" "$checking_marker")"
  working_result_prior="$(marker_count "$label" "$working_result_marker")"
  working_prior="$(marker_count "$label" BEAMO_WIPE_SCREEN_WORKING)"
  done_prior="$(marker_count "$label" BEAMO_WIPE_SCREEN_DONE)"
  qmp_request "$qmp_socket" key-down ret
  for _poll in $(seq 1 $((limit * 10))); do
    if [[ "$(marker_count "$label" "$checking_marker")" -gt "$checking_prior" ]]; then
      accepted_marker="$checking_marker"
      break
    fi
    if [[ "$(marker_count "$label" "$working_result_marker")" -gt "$working_result_prior" ]]; then
      accepted_marker="$working_result_marker"
      break
    fi
    sleep 0.1
  done
  release_prior="$(marker_count "$label" "$release_marker")"
  qmp_request "$qmp_socket" key-up ret
  if [[ -z "$accepted_marker" ]]; then
    report_marker_summary "$label"
    capture_guest_screen "$label"
    echo "QEMU $label never emitted a new exact marker $checking_marker or $working_result_marker" >&2
    return 1
  fi
  printf 'QEMU %s reached new marker %s\n' "$label" "$accepted_marker" >&2
  for release_attempt in $(seq 1 "$release_limit"); do
    if [[ "$(marker_count "$label" "$release_marker")" -gt "$release_prior" ]]; then
      wait_for_new_marker "$label" BEAMO_WIPE_SCREEN_WORKING "$working_prior" "$limit"
      return
    fi
    if [[ "$release_attempt" == 5 || "$release_attempt" == 10 ]]; then
      qmp_request "$qmp_socket" key-up ret
    fi
    sleep 1
  done
  if [[ "$(marker_count "$label" "$release_marker")" -le "$release_prior" ]]; then
    # Diagnostic only (BW-QEMU-FLAKES part a): give the guest up to 60 s to
    # reach Done, where it reports its focus and X input markers, so the
    # summary below names the layer. The release is still missing and this
    # journey still fails; no key is sent while waiting.
    for _done_wait in $(seq 1 60); do
      if [[ "$(marker_count "$label" BEAMO_WIPE_SCREEN_DONE)" -gt "$done_prior" ]]; then
        sleep 1
        break
      fi
      sleep 1
    done
  fi
  if ! wait_for_new_marker "$label" "$release_marker" "$release_prior" 1; then
    capture_guest_screen "$label"
    return 1
  fi
  wait_for_new_marker "$label" BEAMO_WIPE_SCREEN_WORKING "$working_prior" "$limit"
}

type_token_for_marker() {
  local label="$1" qmp_socket="$2" token="$3" marker="$4" limit="$5" index
  if [[ ! "$token" =~ ^[0-9]+$ ]]; then
    echo "ABORT: QEMU confirmation token is not numeric" >&2
    return 1
  fi
  for ((index = 0; index < ${#token} - 1; index++)); do
    send_key "$qmp_socket" "${token:index:1}"
  done
  send_key_for_marker \
    "$label" "$qmp_socket" "${token: -1}" "$marker" "$limit"
}

guest_confirmation_token() {
  local boot_media="$1" target_bytes="$2" serial="$3"
  PYTHONPATH="$ROOT/src" python3 - "$boot_media" "$target_bytes" "$serial" <<'PY'
import pathlib
import re
import sys

from beamo_wipe.discover import size_gb_label
from beamo_wipe.models import Disk, DiskKind
from beamo_wipe.safety import confirm_spec

boot_size = pathlib.Path(sys.argv[1]).stat().st_size
target_size = int(sys.argv[2])
serial = sys.argv[3]
boot = Disk(
    path="/dev/guest-boot-media", name="guest-boot-media", model="QEMU boot media",
    serial="", size_bytes=boot_size, size_gb_label=size_gb_label(boot_size),
    kind=DiskKind.UNKNOWN, bus="ata", label="Beamo Wipe", is_boot=True,
)
target = Disk(
    path="/dev/vda", name="vda", model="QEMU target", serial=serial,
    size_bytes=target_size, size_gb_label=size_gb_label(target_size),
    kind=DiskKind.HDD, bus="virtio", label="",
)
token = confirm_spec(target, (target, boot)).token
if not re.fullmatch(r"[0-9]+", token):
    raise SystemExit("QEMU confirmation token is not numeric")
print(token)
PY
}

wait_for_report_saved() {
  local label="$1" pid
  pid="$(guest_pid "$label")"
  for _attempt in $(seq 1 120); do
    if [[ "$(marker_count "$label" BEAMO_WIPE_REPORT_SAVED)" -gt 0 ]]; then
      return 0
    fi
    if [[ "$(marker_count "$label" BEAMO_WIPE_REPORT_ERROR)" -gt 0 ]]; then
      report_marker_summary "$label"
      echo "shipped report workflow emitted BEAMO_WIPE_REPORT_ERROR" >&2
      return 1
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "QEMU $label exited before BEAMO_WIPE_REPORT_SAVED" >&2
      report_marker_summary "$label"
      wait "$pid" || true
      return 1
    fi
    sleep 1
  done
  if [[ "$(marker_count "$label" BEAMO_WIPE_REPORT_SAVED)" -gt 0 ]]; then
    return 0
  fi
  if [[ "$(marker_count "$label" BEAMO_WIPE_REPORT_ERROR)" -gt 0 ]]; then
    report_marker_summary "$label"
    echo "shipped report workflow emitted BEAMO_WIPE_REPORT_ERROR" >&2
    return 1
  fi
  report_marker_summary "$label"
  echo "shipped report workflow never emitted BEAMO_WIPE_REPORT_SAVED" >&2
  return 1
}

drive_report_export() {
  local label="$1" qmp_socket="$2" method_key="${3:-3}" token="${4:-$QEMU_TARGET_SERIAL}"
  local done_limit="${5:-300}" report_img="${6:-$REPORT_RAW}"
  send_key_for_marker "$label" "$qmp_socket" spc BEAMO_WIPE_OWNER_CHECKED 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_PICK 20
  send_key_for_marker "$label" "$qmp_socket" down BEAMO_WIPE_SCREEN_PICK 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_CONFIRM 20
  wait_for_marker "$label" BEAMO_WIPE_CONFIRM_FOCUSED 20
  type_token_for_marker "$label" "$qmp_socket" "$token" BEAMO_WIPE_CONFIRM_MATCHED 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_METHOD 20
  send_key_for_marker "$label" "$qmp_socket" "$method_key" BEAMO_WIPE_SCREEN_METHOD 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_LAST_CHANCE 20
  sleep 6
  # The final screen starts with Back focused. Explicitly select Erase now;
  # Return follows focus and must never erase from the safe default button.
  send_key "$qmp_socket" tab
  start_erase_with_return "$label" "$qmp_socket" 20
  wait_for_marker "$label" BEAMO_WIPE_SCREEN_DONE "$done_limit"

  # device_add is deliberately after DONE: the export selector accepts only a
  # newly inserted USB that was absent from the wipe's protected baseline.
  qmp_request "$qmp_socket" hotplug-report "$report_img"
  # Save report is greyed (and skipped by Tab) until the result screen's
  # read-only detection finds exactly one eligible stick (#135). Wait for
  # that redraw instead of a fixed sleep.
  wait_for_marker "$label" BEAMO_WIPE_REPORT_USB_FOUND 30
  sleep 1
  # From Shut down, Tab visits the keyboard-accessible Show more control,
  # then Save report. Keep this in sync with the real Tk traversal test.
  send_key "$qmp_socket" tab
  send_key "$qmp_socket" tab
  # The Save control remains alive until key-up, so a redraw marker cannot be
  # the condition for sending that key-up. The controller-start marker proves
  # the focused control accepted the press without depending on a redraw.
  send_key_for_marker "$label" "$qmp_socket" spc BEAMO_WIPE_EXPORT_CONTROLLER_STARTED 20 120
  wait_for_report_saved "$label"
}

drive_speech_boot() {
  local label="$1" qmp_socket="$2" deadline
  deadline=$((SECONDS + BOOT_WAIT_SECONDS))
  # Exercise the shipped menu hotkey (see send_boot_hotkey). On UEFI, a
  # Return after an early S can reach GRUB just as its menu appears and boot
  # the normal default before the next S has a chance to select speech.
  # Stop sending keys before X starts, at the supervisor's mode marker.
  while [[ "$(marker_count "$label" BEAMO_WIPE_UI_MODE=accessible)" == 0 ]]; do
    if (( SECONDS >= deadline )) || booted_other_entry "$label" BEAMO_WIPE_UI_MODE=accessible; then
      report_marker_summary "$label"
      echo "QEMU $label never selected the speech boot entry" >&2
      return 1
    fi
    send_boot_hotkey "$label" "$qmp_socket" s
    sleep 1
  done
  wait_for_marker "$label" BEAMO_WIPE_STAGE_DONE "$BOOT_WAIT_SECONDS" || return 1
  wait_for_marker "$label" BEAMO_WIPE_ACCESSIBLE_SCREEN_KEYBOARD "$BOOT_WAIT_SECONDS" || return 1
  log "$label speech entry completed discovery and rendered the accessible wizard"
}

drive_troubleshoot_boot() {
  local label="$1" qmp_socket="$2" deadline
  deadline=$((SECONDS + BOOT_WAIT_SECONDS))
  # Same shipped hotkey pattern as speech (see send_boot_hotkey). Stop
  # sending keys at the supervisor's safe-video marker, before X starts.
  while [[ "$(marker_count "$label" BEAMO_WIPE_SAFE_VIDEO=1)" == 0 ]]; do
    if (( SECONDS >= deadline )) || booted_other_entry "$label" BEAMO_WIPE_SAFE_VIDEO=1; then
      report_marker_summary "$label"
      echo "QEMU $label never selected the troubleshoot boot entry" >&2
      return 1
    fi
    send_boot_hotkey "$label" "$qmp_socket" t
    sleep 1
  done
  log "$label troubleshoot entry booted with safe video settings"
}

# BW-168 screen-awake probe, opt-in only (QEMU_SCREEN_AWAKE=1). The kiosk's X
# screensaver blanks after 600 s without input; #168 turns that off while an
# erase runs and restores it afterwards. Frames are judged by
# scripts/qemu_frame_check.py. After Working, no key or pointer event is sent
# until the single wake key: any input resets the X idle timer and would void
# the check.
screen_awake_capture() {
  local qmp_socket="$1" name="$2"
  qmp_request "$qmp_socket" screendump "$EVIDENCE_DIR/screen-awake-${name}.png"
}

# Wait, sending no guest input, until epoch second $2. Fails if the guest exits.
screen_awake_wait_until() {
  local label="$1" until="$2" pid now
  pid="$(guest_pid "$label")"
  while now="$(date +%s)" && [[ "$now" -lt "$until" ]]; do
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "QEMU $label exited during the screen-awake wait" >&2
      report_marker_summary "$label"
      return 1
    fi
    sleep "$(( until - now < 5 ? until - now : 5 ))"
  done
}

screen_marker_total() {
  local serial="$EVIDENCE_DIR/${1}-serial.txt"
  [[ -f "$serial" ]] || { printf '0\n'; return 0; }
  awk '{ sub(/\r$/, "", $0); if ($0 ~ /^BEAMO_WIPE_SCREEN_[A-Z_]+$/) count++ } END { print count + 0 }' "$serial"
}

drive_screen_awake() {
  local label="$1" qmp_socket="$2" method_key="$3" token="$4" done_limit="$5"
  local t0 t1="" offset done_prior done_early=0 before=0 after=0 failed status=0
  send_key_for_marker "$label" "$qmp_socket" spc BEAMO_WIPE_OWNER_CHECKED 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_PICK 20
  send_key_for_marker "$label" "$qmp_socket" down BEAMO_WIPE_SCREEN_PICK 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_CONFIRM 20
  wait_for_marker "$label" BEAMO_WIPE_CONFIRM_FOCUSED 20
  type_token_for_marker "$label" "$qmp_socket" "$token" BEAMO_WIPE_CONFIRM_MATCHED 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_METHOD 20
  send_key_for_marker "$label" "$qmp_socket" "$method_key" BEAMO_WIPE_SCREEN_METHOD 20
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_LAST_CHANCE 20
  sleep 6
  send_key "$qmp_socket" tab
  done_prior="$(marker_count "$label" BEAMO_WIPE_SCREEN_DONE)"
  start_erase_with_return "$label" "$qmp_socket" 20
  t0="$(date +%s)"
  # No guest input from here until the wake key.
  for offset in 30 570 645; do
    screen_awake_wait_until "$label" "$((t0 + offset))"
    screen_awake_capture "$qmp_socket" "erase-$(printf '%03d' "$offset")"
  done
  if [[ "$(marker_count "$label" BEAMO_WIPE_SCREEN_DONE)" -gt "$done_prior" ]]; then
    done_early=1
  else
    wait_for_new_marker "$label" BEAMO_WIPE_SCREEN_DONE "$done_prior" "$done_limit"
    t1="$(date +%s)"
    for offset in 30 645; do
      screen_awake_wait_until "$label" "$((t1 + offset))"
      screen_awake_capture "$qmp_socket" "after-$(printf '%03d' "$offset")"
    done
    before="$(screen_marker_total "$label")"
    # One harmless key: left Shift wakes the screen and is not a wizard key.
    send_key "$qmp_socket" shift
    sleep 2
    screen_awake_capture "$qmp_socket" wake
    after="$(screen_marker_total "$label")"
  fi
  # Only what reaches the serial log is visible here; the guest's own log
  # under /tmp/beamo-wipe/ is not exported by this journey.
  failed="$(grep -c 'display_blanking_change_failed' "$EVIDENCE_DIR/${label}-serial.txt" 2>/dev/null || true)"
  failed="${failed:-0}"
  python3 "$ROOT/scripts/qemu_frame_check.py" "$EVIDENCE_DIR" "$EVIDENCE_DIR/screen-awake-verdict.json" \
    --observation "t0_epoch=$t0" --observation "t1_epoch=${t1:-none}" \
    --observation "target_bytes=${QEMU_TARGET_BYTES:-}" \
    --observation "target_write_bps=${QEMU_TARGET_WRITE_BPS:-}" \
    --observation "done_before_last_erase_frame=$done_early" \
    --observation "screen_markers_before_wake=$before" \
    --observation "screen_markers_after_wake=$after" \
    --observation "blanking_change_failed=$failed" \
    >&2 || status=$?
  # The probe's evidence is the flat screen-awake-*.png frames and
  # screen-awake-verdict.json; the checker's verdict lines carry no serial
  # content, so they go to the log. None of it is in the release publisher's
  # inventory: a release gate never sets QEMU_SCREEN_AWAKE.
  report_marker_summary "$label"
  case "$status" in
    0) return 0 ;;
    3) echo "QEMU $label screen-awake probe was INCONCLUSIVE (never a pass); see screen-awake-verdict.json" >&2 ;;
    *) echo "QEMU $label screen-awake probe FAILED; see screen-awake-verdict.json" >&2 ;;
  esac
  return 1
}

qemu_machine() {
  local acceleration=kvm:tcg
  # Blacksmith validation requires actual KVM, with no silent TCG fallback.
  if [[ "${BEAMO_CI_RUNNER:-}" == blacksmith ]]; then acceleration=kvm; fi
  if [[ "$1" == secureboot-usb ]]; then
    printf 'q35,accel=%s,smm=on\n' "$acceleration"
  else
    printf 'pc,accel=%s\n' "$acceleration"
  fi
}

boot_probe() {
  local label="$1" exercise_export="$2"
  local method_key=3 token="${QEMU_TARGET_SERIAL:-}"
  local target_img="${TARGET:-}" report_img="${REPORT_RAW:-}" done_limit=300
  local qmp_socket pid machine boot_media confirmation_token
  shift 2
  if [[ "${1:-}" =~ ^[123]$ ]]; then method_key="$1"; shift; fi
  if [[ "${1:-}" =~ ^[A-Za-z0-9._:-]+$ && "${1:-}" != -* && "${1:-}" != *.qcow2 && "${1:-}" != *.raw ]]; then
    token="$1"
    shift
  fi
  if [[ "${1:-}" == *.qcow2 ]]; then target_img="$1"; shift; fi
  if [[ "${1:-}" == *.raw ]]; then report_img="$1"; shift; fi
  if [[ "${1:-}" =~ ^[0-9]+$ ]]; then done_limit="$1"; shift; fi
  qmp_socket="$RUN_ROOT/${label}.qmp"
  rm -f -- "$qmp_socket"
  : >"$EVIDENCE_DIR/${label}-serial.txt"
  machine="$(qemu_machine "$label")"
  boot_media="$ISO"
  local media_args=(-cdrom "$ISO" -boot order=d)
  if [[ "$label" == *-usb ]]; then
    boot_media="$USB_IMAGE"
    [[ "$label" != *-full-usb ]] || boot_media="$USB_FULL_IMAGE"
    # A writable stick (QEMU keeps guest writes in a discarded overlay) proves
    # the boot USB is excluded by its identity, not by a read-only flag.
    local boot_access=readonly=on
    [[ "${QEMU_BOOT_WRITABLE:-0}" != 1 ]] || boot_access=snapshot=on
    media_args=(-drive "if=none,id=beamo-boot-media,format=raw,$boot_access,file=$boot_media"
      -device "usb-storage,drive=beamo-boot-media,serial=BEAMOBOOT,bootindex=1")
  fi
  # Real PCs erase SATA (AHCI) and NVMe disks; the method journeys use virtio.
  local target_devices
  case "${QEMU_TARGET_BUS:-virtio}" in
    virtio) target_devices=(-device "virtio-blk-pci,drive=beamo-target,serial=$token") ;;
    nvme) target_devices=(-device "nvme,drive=beamo-target,serial=$token") ;;
    sata) target_devices=(-device "ahci,id=beamo-ahci"
      -device "ide-hd,drive=beamo-target,bus=beamo-ahci.0,serial=$token") ;;
    *) echo "ABORT: unknown QEMU target bus $QEMU_TARGET_BUS" >&2; return 1 ;;
  esac
  confirmation_token="$(guest_confirmation_token "$boot_media" "$HOST_METHOD_BYTES" "$token")"
  # Only the opt-in screen-awake journey (BW-168) boots a larger target; its
  # Confirm characters follow that target's real size.
  if [[ -n "${QEMU_TARGET_BYTES:-}" ]]; then
    confirmation_token="$(guest_confirmation_token "$boot_media" "$QEMU_TARGET_BYTES" "$token")"
  fi
  # Only the screen-awake journey throttles target writes, so its erase
  # outlasts the kiosk's 600 s blank timeout without a huge disk image.
  local target_format_node=beamo-target target_throttle_group=() target_throttle_node=()
  if [[ -n "${QEMU_TARGET_WRITE_BPS:-}" ]]; then
    [[ "$QEMU_TARGET_WRITE_BPS" =~ ^[1-9][0-9]*$ ]] || {
      echo "ABORT: QEMU target write limit is not a positive byte rate" >&2
      return 1
    }
    target_format_node=beamo-target-qcow2
    target_throttle_group=(-object "throttle-group,id=beamo-target-throttle,x-bps-write=$QEMU_TARGET_WRITE_BPS")
    target_throttle_node=(-blockdev "driver=throttle,node-name=beamo-target,throttle-group=beamo-target-throttle,file=beamo-target-qcow2")
  fi
  # shellcheck disable=SC2054 # commas are inside QEMU values, not separators
  local qemu_args=(
    qemu-system-x86_64 -machine "$machine" -m 1024 -nic none
    -device qemu-xhci,id=beamo-xhci
    "$@" "${media_args[@]}"
    "${target_throttle_group[@]}"
    -blockdev "driver=file,node-name=beamo-target-file,filename=$target_img"
    -blockdev "driver=qcow2,node-name=$target_format_node,file=beamo-target-file"
    "${target_throttle_node[@]}"
    "${target_devices[@]}"
    -display none -serial "file:$EVIDENCE_DIR/${label}-serial.txt"
    -qmp "unix:$qmp_socket,server=on,wait=off"
    -no-reboot
  )
  record_qemu_cmdline "$EVIDENCE_DIR/${label}-cmdline.txt" "${qemu_args[@]}"
  "${qemu_args[@]}" >"$EVIDENCE_DIR/${label}-qemu.txt" 2>&1 &
  pid=$!
  if [[ "$label" == bios* ]]; then BIOS_PID="$pid"; else UEFI_PID="$pid"; fi
  wait_for_qmp "$label" "$qmp_socket"
  if [[ "$label" == *-speech-usb ]]; then
    drive_speech_boot "$label" "$qmp_socket"
    kill -0 "$pid" 2>/dev/null || { echo "Speech guest exited after rendering" >&2; return 1; }
    stop_pid "$pid"
    if [[ "$label" == bios* ]]; then BIOS_PID=""; else UEFI_PID=""; fi
    return 0
  fi
  if [[ "$label" == *-troubleshoot-usb ]]; then
    # Safe video must still render the full Tk guide and reach Confirm.
    drive_troubleshoot_boot "$label" "$qmp_socket"
  fi
  wait_for_marker "$label" BEAMO_WIPE_SCREEN_KEYBOARD "$BOOT_WAIT_SECONDS"
  send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_OWNER 20
  # The rendered Tk screen is the authoritative kiosk-ready boundary.  The
  # supervisor's earlier serial marker is best-effort and deliberately
  # suppresses device/write failures even when the shipped UI starts.
  wait_for_marker "$label" BEAMO_WIPE_SCREEN_OWNER "$BOOT_WAIT_SECONDS" || {
    echo "QEMU $label never rendered the shipped Tk owner screen" >&2
    return 1
  }
  if [[ "$label" == secureboot-usb ]]; then
    wait_for_marker "$label" 'BEAMO_WIPE_SECURE_BOOT=1' 20
  fi
  require_computer_check_marker "$label"
  require_usb_layout_marker "$label"
  require_network_off_marker "$label"
  if [[ "$exercise_export" == yes ]]; then
    drive_report_export "$label" "$qmp_socket" "$method_key" "$confirmation_token" "$done_limit" "$report_img"
  elif [[ "$exercise_export" == screen-awake ]]; then
    drive_screen_awake "$label" "$qmp_socket" "$method_key" "$confirmation_token" "$done_limit"
  elif [[ "$label" == *-usb ]]; then
    # A visible welcome screen alone does not prove the new FAT32 layout is
    # recognized as protected boot media. Reach the disposable target's exact
    # confirmation without accepting it or starting an erase in these probes.
    send_key_for_marker "$label" "$qmp_socket" spc BEAMO_WIPE_OWNER_CHECKED 20
    send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_PICK 20
    send_key_for_marker "$label" "$qmp_socket" down BEAMO_WIPE_SCREEN_PICK 20
    send_key_for_marker "$label" "$qmp_socket" ret BEAMO_WIPE_SCREEN_CONFIRM 20
    wait_for_marker "$label" BEAMO_WIPE_CONFIRM_FOCUSED 20
    type_token_for_marker "$label" "$qmp_socket" "$confirmation_token" BEAMO_WIPE_CONFIRM_MATCHED 20
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    echo "QEMU $label exited immediately after its final marker" >&2
    wait "$pid" || true
    return 1
  fi
  stop_pid "$pid"
  if [[ "$label" == bios* ]]; then BIOS_PID=""; else UEFI_PID=""; fi
  # Retain only allowlisted marker counts in hosted logs on successful runs
  # too; private raw serial output is never copied to stdout/stderr.
  report_marker_summary "$label"
  if [[ "$exercise_export" == yes ]]; then
    log "$label boot completed the shipped Wizard report export"
  elif [[ "$exercise_export" == screen-awake ]]; then
    log "$label kept the screen lit through the erase and restored blanking after it"
  else
    log "$label boot reached the shipped Tk owner screen"
  fi
}

verify_guest_report() {
  local case="$1" report_img="$2" expected_outcome="$3" expected_method="$4"
  local expected_nwipe="$5" expected_title="$6"
  # Target identity: the method journeys erase virtio /dev/vda with the
  # method's serial; the SATA journey passes its sd* name pattern and serial.
  local expected_name="${7:-vda}" expected_serial="${8:-}"
  REPORT_RAW="$report_img"
  REPORT_LOOP_RO=1
  REPORT_LOOP="$(sudo losetup --find --show --read-only "$report_img")"
  prove_unmounted_loop report "$REPORT_LOOP" "$report_img" 1
  # shellcheck disable=SC2024
  sudo fsck.vfat -n "$REPORT_LOOP" >"$EVIDENCE_DIR/guest-${case}-fsck.txt" 2>&1
  prove_unmounted_loop report "$REPORT_LOOP" "$report_img" 1
  sudo mount -t vfat -o ro,nodev,nosuid,noexec,nosymfollow,umask=077 \
    "$REPORT_LOOP" "$REPORT_MOUNT"
  REPORT_MOUNTED=1
  findmnt -rn -M "$REPORT_MOUNT" -S "$REPORT_LOOP" -t vfat \
    -o SOURCE,FSTYPE,OPTIONS,TARGET >"$EVIDENCE_DIR/guest-${case}-mount.txt"
  # shellcheck disable=SC2024
  sudo python3 -sP - "$REPORT_MOUNT" "$expected_outcome" "$expected_method" \
    "$expected_nwipe" "$expected_title" "${BUILD_ID:-local}" "$(git rev-parse HEAD)" \
    "$expected_name" "$expected_serial" \
    >"$EVIDENCE_DIR/guest-${case}-bundle.txt" <<'PY'
import hashlib
import json
import pathlib
import re
import stat
import sys

def unique_report_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise SystemExit("duplicate JSON field in guest report")
        fields[key] = value
    return fields

mountpoint = pathlib.Path(sys.argv[1])
expected_outcome, expected_method, expected_nwipe, expected_title = sys.argv[2:6]
expected_build_id, expected_source = sys.argv[6:8]
# Kernel name pattern and serial of the erased disk (defaults: the method
# journeys' virtio vda and the method's own serial).
expected_name_pattern = sys.argv[8] if len(sys.argv) > 8 else "vda"
expected_target_serial = sys.argv[9] if len(sys.argv) > 9 else ""
reports = mountpoint / "BEAMO-WIPE-REPORTS"
top = sorted(path.name for path in mountpoint.iterdir())
if top != ["BEAMO-WIPE-REPORTS"]:
    raise SystemExit(f"unexpected report filesystem root: {top!r}")
sessions = sorted(reports.iterdir())
if (
    len(sessions) != 1
    or not sessions[0].is_dir()
    or not re.fullmatch(r"report-[0-9a-f]{24}", sessions[0].name)
):
    raise SystemExit("expected exactly one valid report session")
session = sessions[0]
actual = {}
for path in session.iterdir():
    opened = path.lstat()
    if not stat.S_ISREG(opened.st_mode):
        raise SystemExit(f"non-regular report entry: {path.name}")
    actual[path.name] = path.read_bytes()
if "COMPLETE" not in actual or "result.json" not in actual or "result.json.sha256" not in actual:
    raise SystemExit("report completion files are missing")
complete = json.loads(actual["COMPLETE"].decode("utf-8"), object_pairs_hook=unique_report_fields)
expected_complete_keys = {
    "files",
    "log_status",
    "manifest_scope",
    "safe_to_remove",
    "schema_version",
    "result_summary",
    "share_copy",
    "share_summary",
    "privacy_policy_version",
}
if set(complete) != expected_complete_keys:
    raise SystemExit("unexpected report completion schema")
if (
    complete["manifest_scope"] != "content_only"
    or complete["safe_to_remove"] is not False
    or type(complete["schema_version"]) is not int
    or complete["schema_version"] != 1
    or complete["log_status"] not in {"complete", "tail", "unavailable"}
):
    raise SystemExit("invalid report completion marker")
if complete["result_summary"] != "RESULT.txt" or "RESULT.txt" not in actual:
    raise SystemExit("invalid result summary declaration")
sharing = "SHARE.json" in actual
if (
    complete["share_copy"] != ("SHARE.json" if sharing else "")
    or complete["share_summary"] != ("SHARE.txt" if sharing else "")
    or ("SHARE.txt" in actual) != sharing
    or type(complete["privacy_policy_version"]) is not int
    or complete["privacy_policy_version"] != (1 if sharing else 0)
):
    raise SystemExit("invalid privacy summary declaration")
manifest = complete.get("files")
if not isinstance(manifest, dict) or set(actual) != set(manifest) | {"COMPLETE"}:
    raise SystemExit("completion manifest does not match report files")
for name, expected in manifest.items():
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise SystemExit(f"invalid digest for {name}")
    if hashlib.sha256(actual[name]).hexdigest() != expected:
        raise SystemExit(f"report digest mismatch: {name}")
result_digest = hashlib.sha256(actual["result.json"]).hexdigest()
if actual["result.json.sha256"] != f"{result_digest}  result.json\n".encode("ascii"):
    raise SystemExit("result.json sidecar mismatch")
result = json.loads(actual["result.json"].decode("utf-8"), object_pairs_hook=unique_report_fields)
if (
    complete["log_status"] != "complete"
    or "nwipe.log" not in actual
    or "nwipe-tail.log" in actual
    or not actual["nwipe.log"].endswith(b"\n")
):
    raise SystemExit("verified guest report needs a complete nwipe log")
log_digest = hashlib.sha256(actual["nwipe.log"]).hexdigest()
if actual.get("nwipe.log.sha256") != f"{log_digest}  nwipe.log\n".encode("ascii"):
    raise SystemExit("guest nwipe log sidecar mismatch")
if (
    result.get("log_checksum_sha256") != log_digest
    or type(result.get("log_snapshot_size_bytes")) is not int
    or result["log_snapshot_size_bytes"] != len(actual["nwipe.log"])
):
    raise SystemExit("guest nwipe log snapshot differs from result metadata")
if result.get("source_commit") != expected_source or result.get("build_id") != expected_build_id:
    raise SystemExit("guest report is for another source or build")
if result.get("outcome") != expected_outcome:
    raise SystemExit(
        f"guest report outcome {result.get('outcome')!r} != {expected_outcome!r}"
    )
method = result.get("method") if isinstance(result.get("method"), dict) else {}
if method.get("id") != expected_method:
    raise SystemExit(f"guest method id {method.get('id')!r} != {expected_method!r}")
if method.get("nwipe_method") != expected_nwipe:
    raise SystemExit(
        f"guest nwipe method {method.get('nwipe_method')!r} != {expected_nwipe!r}"
    )
if method.get("rounds") != 1:
    raise SystemExit("guest method rounds is not the production value 1")
if method.get("noblank") is not True:
    raise SystemExit("guest method noblank is not the production value True")
if method.get("title") != expected_title:
    raise SystemExit(f"guest method title {method.get('title')!r} != {expected_title!r}")
expected_overwrites = {"prng": 1, "dodshort": 3, "zero": 1}[expected_nwipe]
if method.get("overwrite_passes") != expected_overwrites:
    raise SystemExit(
        f"guest overwrite_passes {method.get('overwrite_passes')!r} != {expected_overwrites!r}"
    )
if expected_outcome == "verified":
    expected_summary = {
        1: "One overwrite, followed by verification.",
        3: "Three overwrites, followed by verification.",
    }[expected_overwrites]
    expected_verify = "last"
    expected_verify_passes = 1
else:
    expected_summary = "One overwrite. Verification is not performed."
    expected_verify = "off"
    expected_verify_passes = 0
if method.get("operation_summary") != expected_summary:
    raise SystemExit(
        f"guest operation_summary {method.get('operation_summary')!r} != {expected_summary!r}"
    )
if method.get("verify") != expected_verify or method.get("verification_passes") != expected_verify_passes:
    raise SystemExit("guest verification fields do not match the production method")
nwipe = result.get("nwipe") if isinstance(result.get("nwipe"), dict) else {}
argv = nwipe.get("argv_redacted") if isinstance(nwipe.get("argv_redacted"), list) else []
device = result.get("device") if isinstance(result.get("device"), dict) else {}
target, boot, logfile = device.get("path"), result.get("boot_device"), result.get("logfile")
if (
    not isinstance(target, str) or not re.fullmatch(r"/dev/[A-Za-z0-9][A-Za-z0-9._-]*", target)
    or not isinstance(boot, str) or not re.fullmatch(r"/dev/[A-Za-z0-9][A-Za-z0-9._-]*", boot)
    or target == boot
    or not isinstance(logfile, str)
    or not re.fullmatch(r"/tmp/beamo-wipe/[A-Za-z0-9._-]+\.log", logfile)
):
    raise SystemExit("guest argv target, boot exclusion, or log path is invalid")
expected_argv = [
    "nwipe", "--autonuke", "--nogui", "--nowait", "--quiet",
    f"--method={expected_nwipe}", f"--verify={expected_verify}",
    "--rounds=1", f"--logfile={logfile}", "--PDFreportpath=noPDF",
    f"--exclude={boot}", "--noblank", target,
]
if argv != expected_argv:
    raise SystemExit("guest argv differs from the single-target production command")
expected_serial = expected_target_serial or {
    "everyday": "7001", "extra": "7002", "quick_zero": "7003",
}[expected_method]
target_name = target.rsplit("/", 1)[-1]
if (
    not re.fullmatch(expected_name_pattern, target_name)
    or target != f"/dev/{target_name}"
    or device.get("realpath") != target
    or device.get("name") != target_name
    or device.get("serial") != expected_serial
    or type(device.get("size_bytes")) is not int
    or device["size_bytes"] != 67108864
):
    raise SystemExit("guest target identity differs from the disposable QEMU disk")
log_text = actual["nwipe.log"].decode("utf-8", "replace")
status_row = rf"^\s*!?\s*(?:{re.escape(target_name)}|{re.escape(target)})\s*\|\s*([^|]+)\|"
statuses = list(re.finditer(status_row, log_text, re.M))
if (
    not statuses
    or statuses[-1][1].strip() != "Erased"
    or any(row[1].strip() in {"-FAILED-", "UABORTED", "INSANITY"} for row in statuses)
):
    raise SystemExit("guest nwipe log has no unambiguous target status row")
success_at = statuses[-1].start()
labels = {"zero": "Fill With Zeros", "prng": "PRNG Stream", "dodshort": "DoD Short"}
def unique_option(name, expected):
    pattern = rf"(?m)^(?:\[[^\]\r\n]*\]\s*)?(?:(?:debug|info|notice|warning):\s*)?\s*{name}\s*=\s*([^\r\n]*)$"
    matches = list(re.finditer(pattern, log_text))
    if len(matches) != 1 or matches[0][1].strip() != expected:
        raise SystemExit(f"guest engine method log has missing or conflicting {name} setting")
    return matches[0]

method_at = unique_option("method", labels[expected_nwipe])
verify_at = unique_option(
    "verify", f"{0 if expected_verify == 'off' else 1} ({'off' if expected_verify == 'off' else 'last pass'})"
)
rounds_at = unique_option("rounds", "1")
if not all(match.start() < success_at for match in (method_at, verify_at, rounds_at)):
    raise SystemExit("guest engine method log configuration follows success")
cursor = max(match.end() for match in (method_at, verify_at, rounds_at))
def phase_at(marker, cursor):
    # Complete nwipe notice lines bind the operation to this exact block node.
    pattern = (r"(?m)^(?:\[[^\]\r\n]+\][ \t]*)?"
               r"(?:(?:debug|info|notice|warning):[ \t]*)?[ \t]*"
               + re.escape(marker) + r"[ \t]*$")
    found = re.search(pattern, log_text[cursor:success_at])
    if not found:
        raise SystemExit("guest engine method log has missing or out-of-order phases")
    return cursor + found.end()

for number in range(1, expected_overwrites + 1):
    cursor = phase_at(f"Starting pass {number}/{expected_overwrites}, round 1/1, on {target}", cursor)
    if number == expected_overwrites and expected_verify == "last":
        cursor = phase_at(
            f"Verifying pass {number} of {expected_overwrites}, round 1 of 1, on {target}", cursor
        )
        cursor = phase_at(
            f"Verified pass {number} of {expected_overwrites}, round 1 of 1, on '{target}'.", cursor
        )
    cursor = phase_at(f"Finished pass {number}/{expected_overwrites}, round 1/1, on {target}", cursor)
if expected_verify == "off" and "Verifying pass" in log_text:
    raise SystemExit("guest engine method log unexpectedly verified an unverified method")
summary = actual.get("RESULT.txt", b"").decode("utf-8", "replace")
if expected_title not in summary:
    raise SystemExit(f"RESULT.txt missing method title {expected_title!r}")
if expected_summary not in summary:
    raise SystemExit("RESULT.txt missing operation summary")
if f"Overwrites: {expected_overwrites}" not in summary:
    raise SystemExit("RESULT.txt missing overwrite count")
if expected_outcome == "verified":
    if "Erase completed; verification passed" not in summary:
        raise SystemExit("RESULT.txt missing verified wording")
else:
    if "verification was not performed" not in summary.lower():
        raise SystemExit("RESULT.txt missing unverified wording")
print(f"session={session.name}")
print(f"outcome={result['outcome']}")
print(f"method={method.get('id')}")
print(f"nwipe_method={method.get('nwipe_method')}")
print(f"overwrite_passes={method.get('overwrite_passes')}")
print(f"files={','.join(sorted(actual))}")
PY
  sudo umount "$REPORT_MOUNT"
  REPORT_MOUNTED=0
  if findmnt -rn -M "$REPORT_MOUNT" | grep -q .; then
    echo "report USB remained mounted after host verification" >&2
    return 1
  fi
  prove_unmounted_loop report "$REPORT_LOOP" "$report_img" 1
  detach_owned_loop report "$REPORT_LOOP" "$report_img" 1
  REPORT_LOOP=""
  REPORT_LOOP_RO=""
  log "guest $case report passed clean-FAT, method, wording, checksum, and unmount checks"
}

method_title() {
  case "$1" in
    everyday) printf '%s\n' "Everyday" ;;
    extra) printf '%s\n' "Three overwrites" ;;
    quick_zero) printf '%s\n' "Quick zero" ;;
    *)
      echo "ABORT: unknown method case $1" >&2
      return 1
      ;;
  esac
}

assert_guest_phases() {
  local label="$1"
  python3 - "$EVIDENCE_DIR/${label}-serial.txt" <<'PY'
import pathlib
import sys

required = (
    "BEAMO_WIPE_SCREEN_KEYBOARD",
    "BEAMO_WIPE_SCREEN_OWNER",
    "BEAMO_WIPE_OWNER_CHECKED",
    "BEAMO_WIPE_SCREEN_PICK",
    "BEAMO_WIPE_SCREEN_CONFIRM",
    "BEAMO_WIPE_CONFIRM_MATCHED",
    "BEAMO_WIPE_SCREEN_METHOD",
    "BEAMO_WIPE_SCREEN_LAST_CHANCE",
    "BEAMO_WIPE_SCREEN_WORKING",
    "BEAMO_WIPE_SCREEN_DONE",
    "BEAMO_WIPE_EXPORT_CONTROLLER_STARTED",
    "BEAMO_WIPE_REPORT_SAVED",
)
path = pathlib.Path(sys.argv[1])
lines = [line.rstrip("\r") for line in path.read_text(encoding="utf-8", errors="replace").splitlines()]
index = 0
for marker in required:
    try:
        found = lines.index(marker, index)
    except ValueError as exc:
        raise SystemExit(f"guest phase {marker} missing or out of order") from exc
    index = found + 1
print("phases=" + ",".join(required))
PY
}

run_guest_method() {
  local case="$1" production_case="$2" key="$3" nwipe_method="$4"
  local outcome="$5" guest_timeout="$6" serial="$7"
  local local_target="$RUN_ROOT/target-${case}.qcow2"
  local local_report="$RUN_ROOT/report-${case}.raw"
  make_guest_target "$local_target"
  make_report_image "$local_report"
  TARGET="$local_target"
  REPORT_RAW="$local_report"
  QEMU_TARGET_SERIAL="$serial"
  boot_probe "bios-${case}" yes "$key" "$serial" "$local_target" "$local_report" "$guest_timeout"
  assert_guest_phases "bios-${case}"
  assert_guest_overwrite "$case" "$nwipe_method" "$local_target"
  verify_guest_report "$case" "$local_report" "$outcome" "$production_case" "$nwipe_method" "$(method_title "$production_case")"
}

EXECUTED_CASES=""
while IFS='|' read -r case key nwipe_method verify outcome host_timeout guest_timeout serial; do
  [[ -n "$case" ]] || continue
  run_guest_method "$case" "$case" "$key" "$nwipe_method" "$outcome" "$guest_timeout" "$serial"
  run_guest_method "${case}-repeat" "$case" "$key" "$nwipe_method" "$outcome" "$guest_timeout" "$serial"
  EXECUTED_CASES="${EXECUTED_CASES:+$EXECUTED_CASES,}$case"
done <<<"$METHOD_CASES"
[[ "$EXECUTED_CASES" == "everyday,extra,quick_zero" ]] || {
  echo "ABORT: executed cases were $EXECUTED_CASES, expected everyday,extra,quick_zero" >&2
  exit 2
}
log "all production methods completed isolated BIOS journeys"

TARGET="$RUN_ROOT/target-uefi.qcow2"
QEMU_TARGET_SERIAL="7001"
make_guest_target "$TARGET"

OVMF_CODE=""
for candidate in /usr/share/OVMF/OVMF_CODE_4M.fd /usr/share/OVMF/OVMF_CODE.fd; do
  if [[ -f "$candidate" ]]; then OVMF_CODE="$candidate"; break; fi
done
[[ -n "$OVMF_CODE" ]] || { echo "OVMF firmware missing" >&2; exit 2; }
OVMF_VARS="${OVMF_CODE/CODE/VARS}"
uefi_boot_probe() {
  local probe_name=$1 vars_name=$2
  if [[ -f "$OVMF_VARS" ]]; then
    cp "$OVMF_VARS" "$RUN_ROOT/$vars_name"
    boot_probe "$probe_name" no \
      -drive "if=pflash,format=raw,readonly=on,file=$OVMF_CODE" \
      -drive "if=pflash,format=raw,file=$RUN_ROOT/$vars_name"
  else
    boot_probe "$probe_name" no -bios "$OVMF_CODE"
  fi
}
uefi_boot_probe uefi ovmf-vars.fd

boot_probe bios-usb no
uefi_boot_probe uefi-usb ovmf-usb-vars.fd

# Ref 185: the full-layout stick must boot, report its layout and still be
# excluded from the disk list, on both firmware types. It boots writable
# (guest writes go to a discarded overlay; its hash is rechecked below), so a
# read-only flag cannot hide it: only its boot identity can.
QEMU_BOOT_WRITABLE=1
boot_probe bios-full-usb no
uefi_boot_probe uefi-full-usb ovmf-full-usb-vars.fd
QEMU_BOOT_WRITABLE=0

# Both real USB boot menus must select the new view, not merely contain its text.
boot_probe bios-speech-usb no
uefi_boot_probe uefi-speech-usb ovmf-speech-vars.fd

# The troubleshoot entry (nomodeset) must boot to the same guide on the
# firmware framebuffer, without a GPU driver, and reach the exact Confirm.
boot_probe bios-troubleshoot-usb no
# UEFI safe video runs last (below) so a failure there still leaves
# evidence for Secure Boot and the SATA/NVMe journeys; it stays required.

# Enrolled Microsoft keys and SMM enforcement. A bare OVMF boot is not
# Secure Boot evidence. The guest must report the actual firmware variable.
SECURE_CODE=/usr/share/OVMF/OVMF_CODE_4M.secboot.fd
SECURE_VARS=/usr/share/OVMF/OVMF_VARS_4M.ms.fd
[[ -f "$SECURE_CODE" && -f "$SECURE_VARS" ]] || { echo "Enrolled Secure Boot firmware missing" >&2; exit 2; }
cp "$SECURE_VARS" "$RUN_ROOT/secureboot-vars.fd"
boot_probe secureboot-usb no \
  -global driver=cfi.pflash01,property=secure,value=on \
  -drive "if=pflash,format=raw,readonly=on,file=$SECURE_CODE" \
  -drive "if=pflash,format=raw,file=$RUN_ROOT/secureboot-vars.fd"

# The bus journeys below replace the target, serial and report; UEFI safe
# video (last) keeps the exact ones the UEFI probes above used.
troubleshoot_uefi_target="$TARGET"
troubleshoot_uefi_serial="$QEMU_TARGET_SERIAL"
troubleshoot_uefi_report="$REPORT_RAW"

# Most owners erase an NVMe or SATA disk from a writable USB stick. Boot the
# USB image writable (guest writes go to a discarded overlay; its hash is
# rechecked below), so the stick is excluded by its boot identity alone, and
# run the default method to a saved report on each controller type. The NVMe
# journey saves to an exFAT report stick, as many new sticks are formatted.
run_bus_journey() {
  local label="$1" bus="$2" serial="$3" report_fs="$4" key nwipe_method outcome guest_timeout
  shift 4
  IFS='|' read -r _ key nwipe_method _ outcome _ guest_timeout _ \
    < <(grep '^everyday|' <<<"$METHOD_CASES")
  local local_target="$RUN_ROOT/target-${label}.qcow2"
  local local_report="$RUN_ROOT/report-${label}.raw"
  make_guest_target "$local_target"
  make_report_image "$local_report" "$report_fs"
  TARGET="$local_target"
  REPORT_RAW="$local_report"
  QEMU_TARGET_SERIAL="$serial"
  QEMU_TARGET_BUS="$bus"
  QEMU_BOOT_WRITABLE=1
  boot_probe "$label" yes "$key" "$serial" "$local_target" "$local_report" "$guest_timeout" "$@"
  QEMU_TARGET_BUS=virtio
  QEMU_BOOT_WRITABLE=0
  assert_guest_phases "$label"
  assert_guest_overwrite "$label" "$nwipe_method" "$local_target"
  if [[ "$report_fs" == exfat ]]; then
    verify_exfat_report "$label" "$local_report"
  else
    # AHCI disks are sd*; the boot stick may take the other sd name.
    verify_guest_report "$label" "$local_report" "$outcome" everyday "$nwipe_method" \
      "$(method_title everyday)" 'sd[a-z]+' "$serial"
  fi
}
# The worker container cannot load the host's exfat.ko, so it checks the
# exFAT report volume in user space. The guest already remounted it read-only
# and verified every report file and digest before BEAMO_WIPE_REPORT_SAVED.
verify_exfat_report() {
  local case="$1" img="$2"
  fsck.exfat -n "$img" >"$EVIDENCE_DIR/guest-${case}-fsck.txt" 2>&1 || {
    echo "exFAT report volume is not clean after the guest export" >&2; return 1; }
  {
    printf 'type=%s\n' "$(blkid -p -o value -s TYPE "$img")"
    printf 'label=%s\n' "$(blkid -p -o value -s LABEL "$img")"
    printf 'readback_markers=%s\n' "$(marker_count "$case" BEAMO_WIPE_EXPORT_READBACK_VERIFIED)"
    printf 'saved_markers=%s\n' "$(marker_count "$case" BEAMO_WIPE_REPORT_SAVED)"
  } >"$EVIDENCE_DIR/guest-${case}-bundle.txt"
  if ! grep -qx 'type=exfat' "$EVIDENCE_DIR/guest-${case}-bundle.txt" ||
      ! grep -qx 'label=BEAMO_RPT' "$EVIDENCE_DIR/guest-${case}-bundle.txt" ||
      grep -qx 'readback_markers=0' "$EVIDENCE_DIR/guest-${case}-bundle.txt" ||
      grep -qx 'saved_markers=0' "$EVIDENCE_DIR/guest-${case}-bundle.txt"; then
    echo "exFAT report journey lacks the guest readback or kept no exFAT volume" >&2
    return 1
  fi
  log "shipped Wizard $case saved and read back its report on exFAT"
}
run_bus_journey bios-sata-usb sata 0004 vfat
if [[ -f "$OVMF_VARS" ]]; then
  cp "$OVMF_VARS" "$RUN_ROOT/ovmf-nvme-vars.fd"
  run_bus_journey uefi-nvme-usb nvme 0005 exfat \
    -drive "if=pflash,format=raw,readonly=on,file=$OVMF_CODE" \
    -drive "if=pflash,format=raw,file=$RUN_ROOT/ovmf-nvme-vars.fd"
else
  run_bus_journey uefi-nvme-usb nvme 0005 exfat -bios "$OVMF_CODE"
fi

TARGET="$troubleshoot_uefi_target"
QEMU_TARGET_SERIAL="$troubleshoot_uefi_serial"
REPORT_RAW="$troubleshoot_uefi_report"
uefi_boot_probe uefi-troubleshoot-usb ovmf-troubleshoot-vars.fd

# BW-168: opt-in only, never on a PR or main push. It takes about 30 minutes:
# an erase that outlasts the 600 s blank timeout, then 11 idle minutes.
# A sparse target with throttled writes keeps the runner's disk use small.
run_screen_awake_journey() {
  local target="$RUN_ROOT/target-screen-awake.qcow2" serial=7008
  local bytes="${QEMU_SCREEN_AWAKE_TARGET_BYTES:-4294967296}"
  local bps="${QEMU_SCREEN_AWAKE_WRITE_BPS:-4194304}"
  [[ "$bytes" =~ ^[1-9][0-9]*$ && "$bps" =~ ^[1-9][0-9]*$ ]] || {
    echo "ABORT: screen-awake target size and write rate must be positive integers" >&2
    return 1
  }
  # The erase must last past the last in-erase frame (645 s) with a 60 s margin.
  (( bytes / bps >= 705 )) || {
    echo "ABORT: screen-awake erase would last $(( bytes / bps )) s; it needs at least 705 s" >&2
    return 1
  }
  qemu-img create -f qcow2 "$target" "$bytes" >>"$EVIDENCE_DIR/qemu-img.txt" 2>&1
  TARGET="$target"
  QEMU_TARGET_SERIAL="$serial"
  QEMU_TARGET_BYTES="$bytes"
  QEMU_TARGET_WRITE_BPS="$bps"
  boot_probe bios-screen-awake screen-awake 3 "$serial" "$target" "$(( bytes * 2 / bps + 600 ))"
  unset QEMU_TARGET_BYTES QEMU_TARGET_WRITE_BPS
  rm -f -- "$target"
}

SCREEN_AWAKE_RAN=0
case "${QEMU_SCREEN_AWAKE:-0}" in
  0) ;;
  1) run_screen_awake_journey; SCREEN_AWAKE_RAN=1 ;;
  *) echo "ABORT: QEMU_SCREEN_AWAKE must be 0 or 1" >&2; exit 2 ;;
esac

if [[ "$(sha256sum "$USB_IMAGE" | awk '{print $1}')" != "$QEMU_USB_SHA" ]]; then
  echo 'ABORT: USB image changed during QEMU verification' >&2
  exit 2
fi
if [[ "$(sha256sum "$USB_FULL_IMAGE" | awk '{print $1}')" != "$QEMU_USB_FULL_SHA" ]]; then
  echo 'ABORT: full-layout USB image changed during QEMU verification' >&2
  exit 2
fi
log "usb_image_sha256=$QEMU_USB_SHA"
log "usb_full_image_sha256=$QEMU_USB_FULL_SHA"
printf 'iso_sha256=%s\nusb_image_sha256=%s\nusb_full_image_sha256=%s\nnwipe_sha256=%s\nsource_commit=%s\nbuild_id=%s\nrepetitions=2\ncases=%s\neveryday=pass\nextra=pass\nquick_zero=pass\nbios=pass\nuefi=pass\nbios_usb=pass\nuefi_usb=pass\nfull_layout_bios_usb=pass\nfull_layout_uefi_usb=pass\nsecureboot_usb=pass\nspeech_bios_usb=pass\nspeech_uefi_usb=pass\ntroubleshoot_bios_usb=pass\ntroubleshoot_uefi_usb=pass\nsata_bios_usb=pass\nnvme_uefi_usb=pass\nexfat_report=pass\nwritable_boot_usb=pass\nreport_export=pass\n' \
  "$(sha256sum "$ISO" | awk '{print $1}')" "$QEMU_USB_SHA" "$QEMU_USB_FULL_SHA" "$shipped_sha" \
  "$(tr -d '\n' <"$EVIDENCE_DIR/source-commit.txt")" \
  "${BUILD_ID:-local}" "${EXECUTED_CASES}" \
  >"$EVIDENCE_DIR/summary.txt"
[[ "$SCREEN_AWAKE_RAN" != 1 ]] || printf 'screen_awake=pass\n' >>"$EVIDENCE_DIR/summary.txt"
log "PASS; evidence=$EVIDENCE_DIR cases=$EXECUTED_CASES"
