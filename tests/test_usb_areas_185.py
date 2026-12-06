# SPDX-License-Identifier: GPL-3.0-or-later
"""Notion Ref 185 part 2: mounting, file I/O and the D185-4 re-create of the reserved areas.

Everything here runs on fake lsblk data, fake mount tables, fake tool runners
and regular files. No device is mounted, formatted or written.
"""

from __future__ import annotations

import os
import shutil
import stat
import subprocess
from pathlib import Path

import pytest

from beamo_wipe import usb_areas as A
from beamo_wipe import usb_layout as L

SIG = "a1b2c3d4"
BOOT = "/dev/sda"


STARTS = {spec.number: spec.start for spec in L.FULL_LAYOUT}


def part(number: int, *, label: str, fstype: str, mbr_type: str, size: int, sig: str = SIG,
         name: str = "sda") -> dict:
    return {
        "name": f"{name}{number}", "path": f"/dev/{name}{number}", "type": "part",
        "label": label, "fstype": fstype, "parttype": mbr_type, "size": size,
        "partuuid": f"{sig}-{number:02d}", "start": STARTS.get(number, 0) // L.SECTOR,
    }


def system_part(**kw) -> dict:
    for key, value in (("label", L.SYSTEM_LABEL), ("fstype", "vfat"), ("mbr_type", "0x0c"),
                       ("size", L.SYSTEM_BYTES)):
        kw.setdefault(key, value)
    return part(1, **kw)


def state_part(**kw) -> dict:
    kw.setdefault("label", L.STATE_LABEL)
    kw.setdefault("fstype", "ext4")
    kw.setdefault("size", L.STATE_BYTES)
    return part(2, mbr_type="0x83", **kw)


def cache_part(**kw) -> dict:
    kw.setdefault("label", L.CACHE_LABEL)
    kw.setdefault("fstype", "ext4")
    kw.setdefault("size", L.CACHE_BYTES)
    return part(3, mbr_type="0x83", **kw)


def disk(children: list[dict], *, path: str = BOOT) -> list[dict]:
    name = path.rsplit("/", 1)[1]
    return [{"name": name, "path": path, "type": "disk", "size": 16_000_000_000,
             "children": children}]


def full() -> list[dict]:
    return disk([system_part(), state_part(), cache_part()])


class Tools:
    """Records every tool call; answers with fixed return codes."""

    def __init__(self, codes: dict[str, int] | None = None, after=None) -> None:
        self.calls: list[list[str]] = []
        self.codes = codes or {}
        self.after = after

    def __call__(self, argv):
        argv = list(argv)
        self.calls.append(argv)
        if self.after:
            self.after(argv)
        return self.codes.get(argv[0], 0)


def mountinfo_row(source: str, mountpoint: str, *, fstype: str = "ext4",
                  options: str = "rw,nosuid,nodev,noexec,noatime", dev: str = "8:2",
                  mount_id: int = 40, super_options: str = "rw") -> str:
    # As the kernel prints it: tune2fs -o journal_data made journal the file
    # system's default, so the mount table shows no data= option at all.
    return f"{mount_id} 1 {dev} / {mountpoint} {options} shared:1 - {fstype} {source} {super_options}"


def journaled(_device: str) -> frozenset[str]:
    """/proc/fs/ext4/<partition>/options of a data=journal mount."""
    return frozenset({"rw", "data=journal", "barrier", "user_xattr"})


READ_EXT4_OPTIONS = A.read_ext4_options  # the real reader, before the fixture below


@pytest.fixture(autouse=True)
def _kernel_ext4_options(monkeypatch):
    """File access re-proves the journal mode; nothing here is really mounted."""
    monkeypatch.setattr(A, "read_ext4_options", journaled)


def never(_path: str) -> bool:
    return False


def always(_path: str) -> bool:
    return True


def alive(_target: A.Area) -> bool:
    """The live sysfs/MBR re-check, answered "still the same partition"."""
    return True


def no_prepare(_mountpoint: Path) -> None:
    return None


def mount(target, **kw):
    kw.setdefault("live", alive)
    kw.setdefault("ext4_options", journaled)
    return A.mount(target, **kw)


def recreate(*args, **kw):
    kw.setdefault("live", alive)
    kw.setdefault("prepare", no_prepare)
    kw.setdefault("ext4_options", journaled)
    return A.recreate(*args, **kw)


# --- finding the areas --------------------------------------------------------


def test_area_requires_a_full_layout_on_the_boot_disk():
    areas = L.resolve(full(), BOOT)
    state = A.area(areas, A.STATE, BOOT)
    assert state == A.Area(A.STATE, "/dev/sda2", A.MOUNT_ROOT / "state", BOOT, SIG)
    assert A.area(areas, A.CACHE, BOOT).device == "/dev/sda3"
    with pytest.raises(A.AreaError) as error:
        A.area(L.resolve(disk([system_part()]), BOOT), A.STATE, BOOT)
    assert error.value.code == A.E_NOT_FULL_LAYOUT
    with pytest.raises(A.AreaError) as error:
        A.area(areas, "system", BOOT)
    assert error.value.code == A.E_BAD_AREA


def test_area_device_must_be_that_partition_of_the_boot_disk():
    forged = L.Areas(L.LAYOUT_FULL, state="/dev/nvme0n1p2", cache="/dev/sda3", signature=SIG)
    with pytest.raises(A.AreaError) as error:
        A.area(forged, A.STATE, BOOT)
    assert error.value.code == A.E_NOT_ON_BOOT_DISK
    nvme = L.Areas(L.LAYOUT_FULL, state="/dev/nvme0n1p2", cache="/dev/nvme0n1p3", signature=SIG)
    assert A.area(nvme, A.STATE, "/dev/nvme0n1").device == "/dev/nvme0n1p2"
    swapped = L.Areas(L.LAYOUT_FULL, state="/dev/sda3", cache="/dev/sda2", signature=SIG)
    with pytest.raises(A.AreaError):
        A.area(swapped, A.STATE, BOOT)
    unsigned = L.Areas(L.LAYOUT_FULL, state="/dev/sda2", cache="/dev/sda3")
    with pytest.raises(A.AreaError) as error:
        A.area(unsigned, A.STATE, BOOT)
    assert error.value.code == A.E_NOT_FULL_LAYOUT


@pytest.mark.parametrize(
    ("device", "boot", "number", "ok"),
    [
        ("/dev/sda2", "/dev/sda", 2, True),
        ("/dev/nvme0n1p2", "/dev/nvme0n1", 2, True),
        ("/dev/mmcblk0p3", "/dev/mmcblk0", 3, True),
        ("/dev/loop1p2", "/dev/loop1", 2, True),
        ("/dev/sdap2", "/dev/sda", 2, False),  # partition 2 of another disk, sdap
        ("/dev/sdap2", "/dev/sdap", 2, True),
        ("/dev/nvme0n12", "/dev/nvme0n1", 2, False),  # namespace 12, a whole disk
        ("/dev/loop12", "/dev/loop1", 2, False),  # another loop device
        ("/dev/sdap2", "/dev/sda", 2, False),
        ("/dev/sda2", "/dev/sda", 3, False),
        ("/dev/sda22", "/dev/sda", 2, False),
        ("sda2", "sda", 2, False),
        ("/dev/2", "/dev/", 2, False),
    ],
)
def test_a_partition_name_is_exactly_that_partition_of_the_boot_disk(device, boot, number, ok):
    assert A._on_boot_disk(device, boot, number) is ok


def test_area_partition_finds_a_damaged_area_by_shape_only():
    damaged = disk([system_part(), state_part(fstype="vfat", label="NEW VOLUME"), cache_part()])
    assert L.area_partition(damaged, BOOT, L.STATE) == "/dev/sda2"
    assert L.area_partition(damaged, BOOT, L.CACHE) == "/dev/sda3"
    assert L.area_partition(damaged, BOOT, L.SYSTEM) is None
    assert L.area_partition(damaged, None, L.STATE) is None
    assert L.area_partition(damaged, "/dev/sdb", L.STATE) is None


@pytest.mark.parametrize(
    "children",
    [
        [system_part(), state_part(size=L.STATE_BYTES - L.MIB), cache_part()],
        [system_part(), {**state_part(), "parttype": "0x07"}, cache_part()],
        [system_part(), {**state_part(), "start": L.STATE_START // L.SECTOR + 2048}, cache_part()],  # moved
        [{**system_part(), "start": 4096}, state_part(), cache_part()],
        [system_part(), {**state_part(), "start": None}, cache_part()],
        [system_part(), state_part(sig="ffffffff"), cache_part()],
        [system_part(fstype="ntfs"), state_part(), cache_part()],
        # The system partition is checked as fully as resolve() checks it.
        [system_part(label="EVIL"), state_part(), cache_part()],
        [{**system_part(), "type": "disk"}, state_part(), cache_part()],
        [system_part(), {**state_part(), "type": "disk"}, cache_part()],
        [system_part(), state_part()],
        [system_part(), state_part(), cache_part(), part(4, label="", fstype="", mbr_type="0x83", size=L.MIB)],
    ],
)
def test_area_partition_refuses_a_changed_partition_table(children):
    assert L.area_partition(disk(children), BOOT, L.STATE) is None


# --- mounting -----------------------------------------------------------------


def _target(tmp_path: Path) -> A.Area:
    return A.Area(A.STATE, "/dev/sda2", tmp_path / "beamo" / "state")


def test_mount_uses_fixed_safe_options_and_verifies_the_result(tmp_path):
    target = _target(tmp_path)
    table = {"text": ""}

    def after(argv):
        if argv[0] == "mount":
            table["text"] = mountinfo_row(target.device, str(target.mountpoint))

    tools = Tools(after=after)
    assert mount(target, run=tools, mountinfo=lambda: table["text"], block=always) == target.mountpoint
    assert tools.calls == [[
        "mount", "-t", "ext4", "-o", "nosuid,nodev,noexec,noatime,data=journal",
        "--", "/dev/sda2", str(target.mountpoint),
    ]]
    info = os.stat(target.mountpoint)
    assert oct(info.st_mode & 0o777) == oct(0o700)


@pytest.mark.parametrize(
    "row",
    [
        lambda t: "",
        lambda t: mountinfo_row("/dev/sdb2", str(t.mountpoint)),
        lambda t: mountinfo_row(t.device, str(t.mountpoint), fstype="vfat"),
        lambda t: mountinfo_row(t.device, str(t.mountpoint), options="rw,nodev,noexec"),
        lambda t: mountinfo_row(t.device, str(t.mountpoint)) + "\n"
        + mountinfo_row("tmpfs", str(t.mountpoint), fstype="tmpfs", mount_id=41),
        # The mount table shows a data= mode that differs from the default.
        lambda t: mountinfo_row(t.device, str(t.mountpoint), super_options="rw,data=ordered"),
    ],
)
def test_an_unverified_mount_is_undone_and_refused(tmp_path, row):
    target = _target(tmp_path)
    table = {"text": ""}

    def after(argv):
        if argv[0] == "mount":
            table["text"] = row(target)

    tools = Tools(after=after)
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=lambda: table["text"], block=always)
    assert error.value.code == A.E_MOUNT_NOT_VERIFIED
    assert tools.calls[-1] == ["umount", "--", str(target.mountpoint)]


@pytest.mark.parametrize(
    ("options", "ok"),
    [
        (journaled, True),
        (lambda device: frozenset({"rw", "data=ordered"}), False),
        (lambda device: frozenset(), False),  # /proc unreadable: not proven
    ],
)
def test_the_journal_mode_is_proven_from_the_kernel_not_the_mount_table(tmp_path, options, ok):
    """A correct data=journal mount shows no data= in the mount table (it is the default)."""
    target = _target(tmp_path)
    table = {"text": ""}
    asked = []

    def after(argv):
        if argv[0] == "mount":
            table["text"] = mountinfo_row(target.device, str(target.mountpoint))
        elif argv[0] == "umount":
            table["text"] = ""

    def ext4_options(device):
        asked.append(device)
        return options(device)

    tools = Tools(after=after)
    if ok:
        assert mount(target, run=tools, mountinfo=lambda: table["text"], block=always,
                     ext4_options=ext4_options) == target.mountpoint
    else:
        with pytest.raises(A.AreaError) as error:
            mount(target, run=tools, mountinfo=lambda: table["text"], block=always,
                  ext4_options=ext4_options)
        assert error.value.code == A.E_MOUNT_NOT_VERIFIED
        assert tools.calls[-1] == ["umount", "--", str(target.mountpoint)]
    assert asked == ["/dev/sda2"]


def test_ext4_options_are_read_from_the_kernel_list(tmp_path):
    proc = tmp_path / "ext4"
    (proc / "sda2").mkdir(parents=True)
    # The kernel's format: one option per line, the data= mode always present.
    (proc / "sda2" / "options").write_text("rw\nbsddf\nbarrier\ndata=journal\ncommit=5\n", encoding="ascii")
    (proc / "nvme0n1p2").mkdir()
    (proc / "nvme0n1p2" / "options").write_text("ro\nbarrier\ndata=journal\n", encoding="ascii")
    assert "data=journal" in READ_EXT4_OPTIONS("/dev/sda2", proc_root=proc)
    assert {"ro", "data=journal"} <= READ_EXT4_OPTIONS("/dev/nvme0n1p2", proc_root=proc)
    assert READ_EXT4_OPTIONS("/dev/sda3", proc_root=proc) == frozenset()
    for bad in ("/dev/../sda2", "sda2", "/dev/sda2/../x", ""):
        assert READ_EXT4_OPTIONS(bad, proc_root=proc) == frozenset()


def test_mount_refuses_a_non_block_device_or_a_busy_area(tmp_path):
    target = _target(tmp_path)
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=lambda: "", block=never)
    assert error.value.code == A.E_NOT_BLOCK_DEVICE
    elsewhere = mountinfo_row(target.device, "/media/somewhere")
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=lambda: elsewhere, block=always)
    assert error.value.code == A.E_ALREADY_MOUNTED
    assert tools.calls == []


def test_mount_failure_is_reported(tmp_path):
    target = _target(tmp_path)
    with pytest.raises(A.AreaError) as error:
        mount(target, run=Tools({"mount": 32}), mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_MOUNT_FAILED
    # Any other exit (permissions, a missing tool, a timeout) is not the area's doing.
    for code in (1, 2, 127):
        with pytest.raises(A.AreaError) as error:
            mount(target, run=Tools({"mount": code}), mountinfo=lambda: "", block=always)
        assert error.value.code == A.E_MOUNT_ERROR


@pytest.mark.parametrize(("code", "expected"), [(32, A.E_MOUNT_ERROR), (16, A.E_MOUNT_ERROR)])
def test_a_failed_mount_that_still_mounted_is_undone(tmp_path, code, expected):
    """mount can exit non-zero after the kernel mounted (a later step failed).

    The kernel accepted the file system then, so even exit 32 is a mount
    error, never a refused (failed) area.
    """
    target = _target(tmp_path)
    table = {"text": ""}

    def after(argv):
        if argv[0] == "mount":
            table["text"] = mountinfo_row(target.device, str(target.mountpoint))
        elif argv[0] == "umount":
            table["text"] = ""

    tools = Tools({"mount": code}, after=after)
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=lambda: table["text"], block=always)
    assert error.value.code == expected
    assert tools.calls[-1] == ["umount", "--", str(target.mountpoint)] and table["text"] == ""
    # Something else at the mountpoint is never unmounted on the area's behalf.
    other = Tools({"mount": code}, after=lambda argv: table.update(
        text=mountinfo_row("/dev/sdb1", str(target.mountpoint))) if argv[0] == "mount" else None)
    table["text"] = ""
    with pytest.raises(A.AreaError):
        mount(target, run=other, mountinfo=lambda: table["text"], block=always)
    assert [call[0] for call in other.calls] == ["mount"]


def test_mountpoint_must_be_a_private_empty_directory(tmp_path):
    target = _target(tmp_path)
    target.mountpoint.parent.mkdir()
    (tmp_path / "elsewhere").mkdir()
    target.mountpoint.symlink_to(tmp_path / "elsewhere")
    with pytest.raises(A.AreaError) as error:
        mount(target, run=Tools(), mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_UNSAFE_MOUNTPOINT
    target.mountpoint.unlink()
    target.mountpoint.mkdir()
    (target.mountpoint / "leftover").write_bytes(b"x")
    with pytest.raises(A.AreaError) as error:
        mount(target, run=Tools(), mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_UNSAFE_MOUNTPOINT


def test_unmount_only_its_own_mount(tmp_path):
    target = _target(tmp_path)
    tools = Tools()
    A.unmount(target, run=tools, mountinfo=lambda: "")
    assert tools.calls == []
    A.unmount(target, run=tools, mountinfo=lambda: mountinfo_row(target.device, str(target.mountpoint)))
    assert tools.calls == [["umount", "--", str(target.mountpoint)]]
    with pytest.raises(A.AreaError) as error:
        A.unmount(target, run=tools, mountinfo=lambda: mountinfo_row("/dev/sdb1", str(target.mountpoint)))
    assert error.value.code == A.E_UNEXPECTED_MOUNT
    with pytest.raises(A.AreaError) as error:
        A.unmount(target, run=Tools({"umount": 32}),
                  mountinfo=lambda: mountinfo_row(target.device, str(target.mountpoint)))
    assert error.value.code == A.E_UNMOUNT_FAILED


def test_check_is_read_only_and_refuses_a_mounted_area(tmp_path):
    target = _target(tmp_path)
    tools = Tools()
    assert A.check(target, run=tools, mountinfo=lambda: "", block=always) is True
    assert tools.calls == [["e2fsck", "-f", "-n", "--", "/dev/sda2"]]
    # Exit codes are flags: errors left (4), also when e2fsck stopped part way (4|8 = 12),
    # as e2fsck 1.47 -f -n reports a cleared root or journal inode.
    for code in (4, 12):
        assert A.check(target, run=Tools({"e2fsck": code}), mountinfo=lambda: "", block=always) is False
    # An e2fsck that could not run, or whose run says nothing, never means damage.
    for code in (1, 2, 8, 16, 32, 127, 4 | 16, 4 | 32, 4 | 128, 12 | 128, 256 + 4, -4):
        with pytest.raises(A.AreaError) as error:
            A.check(target, run=Tools({"e2fsck": code}), mountinfo=lambda: "", block=always)
        assert error.value.code == A.E_CHECK_NOT_RUN
    with pytest.raises(A.AreaError):
        A.check(target, run=tools, mountinfo=lambda: mountinfo_row("/dev/sda2", "/x"), block=always)


def test_mountinfo_parser_handles_escapes_and_bad_rows():
    text = "\n".join([
        r"40 1 8:2 / /run/beamo/state\040x rw,nosuid shared:1 - ext4 /dev/sda2 rw,data=journal",
        "garbage",
        "41 1 bad / /x rw - ext4 /dev/sdb1 rw",
    ])
    (entry,) = A.parse_mountinfo(text)
    assert entry.mountpoint == "/run/beamo/state x"
    assert entry.dev == (8, 2) and "data=journal" in entry.options and "nosuid" in entry.options


# --- D185-4 re-create ------------------------------------------------------------


def consent(name=A.STATE, boot=BOOT, signature=SIG):
    return A.RecreateConsent(area=name, boot_path=boot, signature=signature)


def test_recreate_damaged_area_runs_exactly_the_format_commands():
    damaged = disk([system_part(), state_part(fstype="vfat", label="NEW VOLUME"), cache_part()])
    tools = Tools()
    assert recreate(damaged, BOOT, A.STATE, consent(), run=tools, mountinfo=lambda: "", block=always) == "/dev/sda2"
    assert tools.calls == [
        A.mkfs_argv(A.STATE, "/dev/sda2"),
        ["tune2fs", "-o", "journal_data", "--", "/dev/sda2"],
        ["e2fsck", "-f", "-n", "--", "/dev/sda2"],
    ]
    written = [call[-1] for call in tools.calls]
    assert set(written) == {"/dev/sda2"}  # never the disk, partition 1 or the cache


@pytest.mark.parametrize("damage", [4, 12])
def test_recreate_of_an_intact_looking_area_needs_a_failed_check(damage):
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_AREA_HEALTHY
    assert tools.calls == [["e2fsck", "-f", "-n", "--", "/dev/sda3"]]
    corrupt = Tools({"e2fsck": damage, "mount": 32})
    with pytest.raises(A.AreaError) as error:
        # The check fails, the area refuses to mount for the journal replay, the
        # check fails again, mkfs runs, and the final verification also fails here.
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=corrupt, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_RECREATE_NOT_VERIFIED
    assert [call[0] for call in corrupt.calls] == ["e2fsck", "mount", "e2fsck", "mkfs.ext4", "tune2fs", "e2fsck"]
    assert corrupt.calls[3] == A.mkfs_argv(A.CACHE, "/dev/sda3")


def test_a_refused_replay_mount_that_still_replayed_the_journal_is_not_damage():
    """util-linux 2.39+ may roll back a mount (exit 32) after ext4 replayed the journal."""
    answers = iter([4, 0])  # failed before the replay attempt, clean after it
    tools = Tools({"mount": 32})

    def run(argv):
        code = tools(argv)
        return next(answers) if list(argv)[0] == "e2fsck" else code

    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_AREA_HEALTHY
    assert [call[0] for call in tools.calls] == ["e2fsck", "mount", "e2fsck"]


def test_a_cleanup_umount_that_fails_still_never_formats(tmp_path):
    table = {"text": ""}
    tools = Tools({"e2fsck": 4, "mount": 32, "umount": 32}, after=lambda argv: table.update(
        text=mountinfo_row("/dev/sda3", str(tmp_path / "cache"), dev="8:3")) if argv[0] == "mount" else None)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path)
    assert error.value.code == A.E_MOUNT_ERROR
    assert [call[0] for call in tools.calls] == ["e2fsck", "mount", "umount"]
    # The area is still mounted, so a retry stops before anything is checked or written.
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path)
    assert error.value.code == A.E_ALREADY_MOUNTED


def test_an_unreadable_mount_table_never_reads_as_nothing_mounted(tmp_path):
    with pytest.raises(A.AreaError) as error:
        A.read_mountinfo(str(tmp_path / "absent"))
    assert error.value.code == A.E_MOUNT_TABLE_UNREADABLE
    empty = tmp_path / "empty"
    empty.write_bytes(b"")
    with pytest.raises(A.AreaError):
        A.read_mountinfo(str(empty))
    huge = tmp_path / "huge"
    huge.write_bytes(b"x" * (4 * L.MIB + 1))
    with pytest.raises(A.AreaError):
        A.read_mountinfo(str(huge))
    # A mountpoint with bytes that are not UTF-8 never hides the other rows.
    table = tmp_path / "mountinfo"
    table.write_bytes(b"30 1 8:1 / /media/caf\xe9 rw - vfat /dev/sdb1 rw\n"
                      + mountinfo_row("/dev/sda3", "/run/beamo/cache", dev="8:3").encode() + b"\n")
    entries = A.parse_mountinfo(A.read_mountinfo(str(table)))
    assert A._device_mounted("/dev/sda3", entries) and A._device_mounted("/dev/sdb1", entries)


@pytest.mark.parametrize("char", ["\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x1f", "\x85", " ", "\r"])
def test_only_a_newline_ends_a_mount_table_row(char):
    """The kernel escapes only space, tab, newline and backslash in a mountpoint."""
    row = f"30 1 8:3 / /media/a{char}b rw,nosuid - ext4 /dev/sda3 rw"
    (entry,) = A.parse_mountinfo(row + "\n")
    assert entry.source == "/dev/sda3" and entry.mountpoint == f"/media/a{char}b"
    assert A._device_mounted("/dev/sda3", A.parse_mountinfo(row))
    # The same character in the source of another row never shifts its fields.
    other = f"31 1 8:1 / /x rw - ext4 /dev/sdb1{char}x rw"
    (entry,) = A.parse_mountinfo(other)
    assert entry.mountpoint == "/x" and entry.source == f"/dev/sdb1{char}x"


def _unreadable_after(calls: int):
    """A mount table that reads normally ``calls`` times, then cannot be read."""
    state = {"n": 0}

    def read():
        state["n"] += 1
        if state["n"] > calls:
            raise A.AreaError(A.E_MOUNT_TABLE_UNREADABLE)
        return ""

    return read


def test_a_mount_whose_table_cannot_be_read_afterwards_is_undone(tmp_path):
    target = _target(tmp_path)
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=_unreadable_after(1), block=always)
    assert error.value.code == A.E_MOUNT_TABLE_UNREADABLE
    assert [call[0] for call in tools.calls] == ["mount", "umount"]
    # A failed mount whose table then cannot be read: undone too, and a mount error.
    failed = Tools({"mount": 32})
    with pytest.raises(A.AreaError) as error:
        mount(target, run=failed, mountinfo=_unreadable_after(1), block=always)
    assert error.value.code == A.E_MOUNT_ERROR
    assert [call[0] for call in failed.calls] == ["mount", "umount"]


@pytest.mark.parametrize("readable", [0, 1, 2, 3])
def test_recreate_never_formats_when_the_mount_table_cannot_be_read(tmp_path, readable):
    tools = Tools({"e2fsck": 4, "mount": 32})
    with pytest.raises(A.AreaError):
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=_unreadable_after(readable),
                 block=always, mount_root=tmp_path)
    assert not any(call[0] == "mkfs.ext4" for call in tools.calls)


def test_a_refused_replay_mount_then_a_check_that_cannot_run_never_formats():
    answers = iter([4, 8])  # damage first, then e2fsck could not run
    tools = Tools({"mount": 32})

    def run(argv):
        code = tools(argv)
        return next(answers) if list(argv)[0] == "e2fsck" else code

    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_CHECK_NOT_RUN
    assert [call[0] for call in tools.calls] == ["e2fsck", "mount", "e2fsck"]


def _replay_tools(mountpoint: Path, *, clean_after_replay: bool, second_check: int = 4):
    """Fake tools: e2fsck -n fails until a mount has replayed the journal.

    Returns the table, the calls, the runner and the kernel's per-file-system
    options (ro or rw as last mounted).
    """
    table = {"text": "", "replayed": False, "formatted": False, "mode": "rw"}
    calls: list[list[str]] = []
    checks = {"n": 0}

    def run(argv):
        argv = list(argv)
        calls.append(argv)
        if argv[0] == "mkfs.ext4":
            table["formatted"] = True
        if argv[0] == "mount":
            options = argv[argv.index("-o") + 1]
            table["text"] = mountinfo_row("/dev/sda3", str(mountpoint), dev="8:3",
                                          options=f"{options.split(',')[0]},nosuid,nodev,noexec,noatime",
                                          super_options=options.split(",")[0])
            table["mode"] = options.split(",")[0]
            table["replayed"] = True
        elif argv[0] == "umount":
            table["text"] = ""
        if argv[0] == "e2fsck":
            checks["n"] += 1
            if table["formatted"]:
                return 0
            if table["replayed"]:
                return 0 if clean_after_replay else second_check
            return 4
        return 0

    def kernel(_device):
        return frozenset({table["mode"], "data=journal"})

    return table, calls, run, kernel


def test_an_unreplayed_journal_is_not_damage(tmp_path, monkeypatch):
    """e2fsck -n skips journal recovery; one verified read-only mount replays it first."""
    table, calls, run, kernel = _replay_tools(tmp_path / "cache", clean_after_replay=True)
    cleaned = []
    monkeypatch.setattr(A, "clean_temporary", lambda *a, **k: cleaned.append(a) or 0)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path, ext4_options=kernel)
    assert error.value.code == A.E_AREA_HEALTHY
    assert [call[0] for call in calls] == ["e2fsck", "mount", "umount", "e2fsck"]
    # Read-only: the kernel still replays the journal, and nothing else is written.
    assert calls[1][:5] == ["mount", "-t", "ext4", "-o", "ro,nosuid,nodev,noexec,noatime,data=journal"]
    assert cleaned == []
    assert not any(call[0] == "mkfs.ext4" for call in calls)


def test_a_replay_mount_that_is_not_read_only_is_refused(tmp_path):
    table = {"text": ""}
    tools = Tools({"e2fsck": 4}, after=lambda argv: table.update(
        text=mountinfo_row("/dev/sda3", str(tmp_path / "cache"), dev="8:3")) if argv[0] == "mount" else None)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path)
    assert error.value.code == A.E_MOUNT_NOT_VERIFIED
    assert not any(call[0] == "mkfs.ext4" for call in tools.calls)


@pytest.mark.parametrize("second_check", [4, 12])
def test_a_replay_still_failing_its_check_allows_the_re_create(tmp_path, second_check):
    table, calls, run, kernel = _replay_tools(tmp_path / "cache", clean_after_replay=False,
                                              second_check=second_check)
    assert recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: table["text"],
                    block=always, mount_root=tmp_path, ext4_options=kernel) == "/dev/sda3"
    assert [call[0] for call in calls] == [
        "e2fsck", "mount", "umount", "e2fsck", "mkfs.ext4", "tune2fs", "e2fsck"]


@pytest.mark.parametrize("second_check", [8, 127])
def test_a_check_that_cannot_run_after_the_replay_never_formats(tmp_path, second_check):
    """A healthy area replayed cleanly, then e2fsck hit an operational error or timed out."""
    table, calls, run, kernel = _replay_tools(tmp_path / "cache", clean_after_replay=False,
                                              second_check=second_check)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path, ext4_options=kernel)
    assert error.value.code == A.E_CHECK_NOT_RUN
    assert [call[0] for call in calls] == ["e2fsck", "mount", "umount", "e2fsck"]


def test_a_replay_mount_the_kernel_does_not_show_read_only_is_refused(tmp_path):
    """A read-only flag on the mount alone is not enough: the file system itself must be ro."""
    table, calls, run, _kernel = _replay_tools(tmp_path / "cache", clean_after_replay=True)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=run, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path, ext4_options=journaled)  # the kernel says rw
    assert error.value.code == A.E_MOUNT_NOT_VERIFIED
    assert [call[0] for call in calls] == ["e2fsck", "mount", "umount"]


def test_a_replay_mount_that_exits_32_but_mounted_never_formats(tmp_path):
    """The kernel mounted (and replayed the journal) though mount(8) exited 32."""
    table = {"text": ""}

    def after(argv):
        if argv[0] == "mount":
            table["text"] = mountinfo_row("/dev/sda3", str(tmp_path / "cache"), dev="8:3")
        elif argv[0] == "umount":
            table["text"] = ""

    tools = Tools({"e2fsck": 4, "mount": 32}, after=after)
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, mountinfo=lambda: table["text"],
                 block=always, mount_root=tmp_path)
    assert error.value.code == A.E_MOUNT_ERROR
    assert [call[0] for call in tools.calls] == ["e2fsck", "mount", "umount"]


def _unsafe(_mountpoint: Path) -> None:
    raise A.AreaError(A.E_UNSAFE_MOUNTPOINT)


@pytest.mark.parametrize(
    ("kw", "code"),
    [
        # Something else sits on the mountpoint: says nothing about the area.
        ({"mountinfo": lambda: mountinfo_row("tmpfs", str(A.MOUNT_ROOT / "cache"), fstype="tmpfs")},
         A.E_ALREADY_MOUNTED),
        ({"prepare": _unsafe}, A.E_UNSAFE_MOUNTPOINT),
        # The replay mount succeeded but cannot be proven: stop, never format.
        ({"ext4_options": lambda device: frozenset()}, A.E_MOUNT_NOT_VERIFIED),
        # The device changed between the first check and the replay mount.
        ({"live": (lambda answers: lambda target: next(answers))(iter([True, False]))}, A.E_DEVICE_CHANGED),
        # mount itself could not run (permissions, a missing tool, a timeout).
        ({"tools": {"e2fsck": 4, "mount": 1}}, A.E_MOUNT_ERROR),
        ({"tools": {"e2fsck": 4, "mount": 127}}, A.E_MOUNT_ERROR),
        # The first e2fsck could not run at all: nothing is known about the area.
        ({"tools": {"e2fsck": 8}}, A.E_CHECK_NOT_RUN),
    ],
)
def test_only_a_refused_replay_mount_counts_as_a_failed_area(kw, code):
    kw = dict(kw)
    tools = Tools(kw.pop("tools", {"e2fsck": 4}))
    kw.setdefault("mountinfo", lambda: "")
    with pytest.raises(A.AreaError) as error:
        recreate(full(), BOOT, A.CACHE, consent(A.CACHE), run=tools, block=always, **kw)
    assert error.value.code == code
    assert not any(call[0] == "mkfs.ext4" for call in tools.calls)


def test_recreate_consent_is_bound_to_the_disk_signature():
    damaged = disk([system_part(), state_part(fstype=""), cache_part()])
    tools = Tools()
    for bad in (consent(signature="ffffffff"), consent(signature="")):
        with pytest.raises(A.AreaError) as error:
            recreate(damaged, BOOT, A.STATE, bad, run=tools, mountinfo=lambda: "", block=always)
        assert error.value.code == A.E_NO_CONSENT
    assert tools.calls == []


def test_recreate_stops_if_the_device_is_no_longer_that_partition():
    """A stick re-enumerated, or another disk now named /dev/sda: never format it."""
    damaged = disk([system_part(), state_part(fstype=""), cache_part()])
    tools = Tools()
    seen = []
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, consent(), run=tools, mountinfo=lambda: "", block=always,
                 live=lambda target: seen.append(target) or False)
    assert error.value.code == A.E_DEVICE_CHANGED and tools.calls == []
    assert seen[0] == A.Area(A.STATE, "/dev/sda2", A.MOUNT_ROOT / "state", BOOT, SIG)
    # Still the same at the start, changed by the time mkfs would run.
    answers = iter([True, False])
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, consent(), run=tools, mountinfo=lambda: "", block=always,
                 live=lambda target: next(answers))
    assert error.value.code == A.E_DEVICE_CHANGED and tools.calls == []


def test_mount_stops_if_the_device_is_no_longer_that_partition(tmp_path):
    target = _target(tmp_path)
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        mount(target, run=tools, mountinfo=lambda: "", block=always, live=lambda t: False)
    assert error.value.code == A.E_DEVICE_CHANGED and tools.calls == []
    # The real check refuses an Area that does not carry its boot disk and signature.
    assert A.live_partition_ok(target) is False


def _sysfs(tmp_path: Path, *, disk: str = "sda", part: str = "sda2", number: int = 2,
           start: int = L.STATE_START, size: int = L.STATE_BYTES, dev: str = "8:2") -> Path:
    node = tmp_path / "devices" / "block" / disk / part
    node.mkdir(parents=True)
    for key, value in (("partition", number), ("start", start // L.SECTOR), ("size", size // L.SECTOR),
                       ("dev", dev)):
        (node / key).write_text(f"{value}\n", encoding="ascii")
    links = tmp_path / "class"
    links.mkdir(exist_ok=True)
    (links / part).symlink_to(node)
    return links


class Node:
    st_mode = 0o060600  # a block device
    st_rdev = os.makedev(8, 2)


@pytest.mark.parametrize(
    ("change", "ok"),
    [
        ({}, True),
        ({"disk": "sdb"}, False),  # the name now belongs to a partition of another disk
        ({"number": 3}, False),
        ({"start": L.STATE_START + L.MIB}, False),
        ({"size": L.STATE_BYTES - L.MIB}, False),
        ({"dev": "8:18"}, False),  # the node is not this partition
    ],
)
def test_live_partition_check_reads_the_kernel_and_the_disk_now(tmp_path, change, ok):
    links = _sysfs(tmp_path, **change)
    target = A.Area(A.STATE, "/dev/sda2", tmp_path / "m", BOOT, SIG)
    signature = {BOOT: SIG}
    assert A.live_partition_ok(target, sys_block=links, signature_of=signature.get,
                               stat_of=lambda path: Node) is ok


def test_live_partition_check_needs_the_same_disk_signature_and_a_block_node(tmp_path):
    links = _sysfs(tmp_path)
    target = A.Area(A.STATE, "/dev/sda2", tmp_path / "m", BOOT, SIG)
    assert not A.live_partition_ok(target, sys_block=links, signature_of=lambda p: "ffffffff",
                                   stat_of=lambda path: Node)
    assert not A.live_partition_ok(target, sys_block=links, signature_of=lambda p: None,
                                   stat_of=lambda path: Node)

    class File(Node):
        st_mode = 0o100600

    assert not A.live_partition_ok(target, sys_block=links, signature_of=lambda p: SIG,
                                   stat_of=lambda path: File)
    missing = A.Area(A.STATE, "/dev/sda2", tmp_path / "m", BOOT, SIG)
    assert not A.live_partition_ok(missing, sys_block=tmp_path / "nothing", signature_of=lambda p: SIG,
                                   stat_of=lambda path: Node)
    wrong_name = A.Area(A.STATE, "/dev/sdap2", tmp_path / "m", BOOT, SIG)
    assert not A.live_partition_ok(wrong_name, sys_block=links, signature_of=lambda p: SIG,
                                   stat_of=lambda path: Node)


def test_disk_signature_is_read_from_the_mbr(tmp_path):
    image = tmp_path / "disk.img"
    sector = bytearray(512)
    sector[440:444] = bytes.fromhex(SIG)[::-1]  # stored little-endian
    sector[510:512] = b"\x55\xaa"
    image.write_bytes(bytes(sector) + bytes(512))
    assert A.disk_signature(str(image)) == SIG
    image.write_bytes(bytes(1024))
    assert A.disk_signature(str(image)) is None  # no MBR boot signature
    assert A.disk_signature(str(tmp_path / "absent")) is None


@pytest.mark.parametrize(
    "bad_consent",
    [None, consent(A.CACHE), consent(A.STATE, "/dev/sdb"), consent(A.STATE, "")],
)
def test_recreate_needs_consent_for_exactly_this_area_and_boot_disk(bad_consent):
    damaged = disk([system_part(), state_part(fstype=""), cache_part()])
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, bad_consent, run=tools, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_NO_CONSENT
    assert tools.calls == []


@pytest.mark.parametrize(
    ("devices", "boot", "name", "code"),
    [
        # Resized, retyped or moved partitions are never formatted.
        (disk([system_part(), state_part(size=L.STATE_BYTES * 2), cache_part()]), BOOT, A.STATE,
         A.E_RECREATE_NOT_ALLOWED),
        (disk([system_part(), {**state_part(), "parttype": "0x07"}, cache_part()]), BOOT, A.STATE,
         A.E_RECREATE_NOT_ALLOWED),
        # A system-only stick has no area to repair.
        (disk([system_part()]), BOOT, A.STATE, A.E_RECREATE_NOT_ALLOWED),
        # A look-alike layout on another disk is never touched.
        (disk([system_part(), state_part(fstype=""), cache_part()], path="/dev/sdb"), BOOT, A.STATE,
         A.E_RECREATE_NOT_ALLOWED),
        # Partition 1 is never a target.
        (full(), BOOT, "system", A.E_BAD_AREA),
    ],
)
def test_recreate_refuses_anything_but_an_intact_partition(devices, boot, name, code):
    tools = Tools()
    with pytest.raises(A.AreaError) as error:
        recreate(devices, boot, name, consent(name), run=tools, mountinfo=lambda: "", block=always)
    assert error.value.code == code
    assert tools.calls == []


def test_recreate_refuses_a_mounted_or_missing_device():
    damaged = disk([system_part(), state_part(fstype=""), cache_part()])
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, consent(), run=Tools(),
                   mountinfo=lambda: mountinfo_row("/dev/sda2", "/media/x"), block=always)
    assert error.value.code == A.E_ALREADY_MOUNTED
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, consent(), run=Tools(), mountinfo=lambda: "", block=never)
    assert error.value.code == A.E_NOT_BLOCK_DEVICE


def test_mkfs_failure_stops_before_anything_else():
    damaged = disk([system_part(), state_part(fstype=""), cache_part()])
    tools = Tools({"mkfs.ext4": 1})
    with pytest.raises(A.AreaError) as error:
        recreate(damaged, BOOT, A.STATE, consent(), run=tools, mountinfo=lambda: "", block=always)
    assert error.value.code == A.E_MKFS_FAILED
    assert len(tools.calls) == 1


def test_mkfs_argv_matches_the_image_builder_format():
    state = A.mkfs_argv(A.STATE, "/dev/sda2")
    cache = A.mkfs_argv(A.CACHE, "/dev/sda3")
    assert state[-2:] == ["--", "/dev/sda2"] and cache[-2:] == ["--", "/dev/sda3"]
    assert state.count("-F") == 1  # one -F still refuses a mounted device
    assert L.EXT4_FEATURES in state and L.STATE_LABEL in state and "-i" not in state
    assert cache[cache.index("-i") + 1] == str(L.EXT4_CACHE_BYTES_PER_INODE)


@pytest.mark.skipif(shutil.which("mkfs.ext4") is None or shutil.which("blkid") is None,
                    reason="needs e2fsprogs and blkid")
def test_recreated_file_system_is_what_the_resolver_expects(tmp_path):
    """Run the real mkfs command on a regular file the size of the state area."""
    image = tmp_path / "state.img"
    with image.open("xb") as stream:
        stream.truncate(L.STATE_BYTES)
    env = {"PATH": os.environ.get("PATH", "/usr/sbin:/usr/bin:/sbin:/bin"), "LC_ALL": "C",
           "MKE2FS_CONFIG": "/dev/null"}
    subprocess.run(A.mkfs_argv(A.STATE, str(image)), check=True, env=env)  # noqa: S603
    subprocess.run(["tune2fs", "-o", "journal_data", "--", str(image)],  # noqa: S603, S607
                   check=True, env=env, stdout=subprocess.DEVNULL)
    subprocess.run(["e2fsck", "-f", "-n", "--", str(image)], check=True, env=env,  # noqa: S603, S607
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    probe = subprocess.run(["blkid", "-p", "-o", "export", str(image)],  # noqa: S603, S607
                           capture_output=True, text=True, check=True).stdout
    assert "TYPE=ext4" in probe and f"LABEL={L.STATE_LABEL}" in probe


@pytest.mark.skipif(any(shutil.which(tool) is None or shutil.which(tool, path=A._TOOL_ENV["PATH"]) is None
                        for tool in ("mkfs.ext4", "e2fsck", "debugfs")),
                    reason="needs e2fsprogs, also on run_tool's fixed PATH")
def test_real_e2fsck_reports_a_damaged_area_as_failed(tmp_path):
    """On a regular file: e2fsck -n exits 12 (4|8) for a cleared root inode, which is damage."""
    image = tmp_path / "state.img"
    with image.open("xb") as stream:
        stream.truncate(64 * L.MIB)
    env = {"PATH": os.environ.get("PATH", "/usr/sbin:/usr/bin:/sbin:/bin"), "LC_ALL": "C",
           "MKE2FS_CONFIG": "/dev/null"}
    subprocess.run(A.mkfs_argv(A.STATE, str(image)), check=True, env=env)  # noqa: S603
    target = A.Area(A.STATE, str(image), tmp_path / "m")
    assert A.check(target, mountinfo=lambda: "", block=always) is True
    subprocess.run(["debugfs", "-w", "-R", "clri <2>", str(image)], check=True, env=env,  # noqa: S603, S607
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert A.check(target, mountinfo=lambda: "", block=always) is False


# --- file I/O on a mounted area ---------------------------------------------------


def _mounted(tmp_path: Path) -> tuple[A.Area, callable]:
    root = tmp_path / "area"
    root.mkdir()
    info = os.stat(root)
    dev = f"{os.major(info.st_dev)}:{os.minor(info.st_dev)}"
    target = A.Area(A.STATE, "/dev/sda2", root)
    row = mountinfo_row(target.device, str(root), dev=dev)
    return target, (lambda: row)


def test_write_read_and_remove_round_trip(tmp_path):
    target, table = _mounted(tmp_path)
    A.write_file(target, "journal.json", b'{"v":1}', mountinfo=table)
    A.write_file(target, "journal.json", b'{"v":2}', mountinfo=table)
    assert A.read_file(target, "journal.json", limit=64, mountinfo=table) == b'{"v":2}'
    assert sorted(os.listdir(target.mountpoint)) == ["journal.json"]  # no temporary left
    assert oct(os.stat(target.mountpoint / "journal.json").st_mode & 0o777) == oct(0o600)
    assert A.read_file(target, "absent", limit=64, mountinfo=table) is None
    A.remove_file(target, "journal.json", mountinfo=table)
    A.remove_file(target, "journal.json", mountinfo=table)
    assert os.listdir(target.mountpoint) == []
    assert A.free_bytes(target, mountinfo=table) > 0


@pytest.mark.parametrize("name", ["", "../x", "a/b", ".hidden", "x.tmp", "-x", "a" * 129, "naïve"])
def test_file_names_are_plain_names_only(tmp_path, name):
    target, table = _mounted(tmp_path)
    with pytest.raises(A.AreaError) as error:
        A.write_file(target, name, b"x", mountinfo=table)
    assert error.value.code == A.E_BAD_NAME


def test_links_and_special_files_are_never_followed(tmp_path):
    target, table = _mounted(tmp_path)
    outside = tmp_path / "outside"
    outside.write_bytes(b"private")
    (target.mountpoint / "link").symlink_to(outside)
    with pytest.raises(A.AreaError) as error:
        A.read_file(target, "link", limit=64, mountinfo=table)
    assert error.value.code == A.E_IO
    A.write_file(target, "link", b"new", mountinfo=table)  # replaces the link itself
    assert outside.read_bytes() == b"private"
    (target.mountpoint / "folder").mkdir()
    with pytest.raises(A.AreaError) as error:
        A.read_file(target, "folder", limit=64, mountinfo=table)
    assert error.value.code == A.E_NOT_REGULAR


def test_read_limit(tmp_path):
    target, table = _mounted(tmp_path)
    A.write_file(target, "big", b"x" * 100, mountinfo=table)
    with pytest.raises(A.AreaError) as error:
        A.read_file(target, "big", limit=99, mountinfo=table)
    assert error.value.code == A.E_TOO_LARGE


def test_io_requires_the_verified_mount(tmp_path):
    target, _table = _mounted(tmp_path)
    for table in (
        lambda: "",
        lambda: mountinfo_row("/dev/sdb2", str(target.mountpoint)),
        lambda: mountinfo_row(target.device, str(target.mountpoint), dev="250:250"),
        lambda: mountinfo_row(target.device, str(target.mountpoint), options="rw"),
        # Every promised option, not just the safety three.
        lambda: mountinfo_row(target.device, str(target.mountpoint), options="rw,nosuid,nodev,noexec"),
    ):
        with pytest.raises(A.AreaError) as error:
            A.write_file(target, "x", b"x", mountinfo=table)
        assert error.value.code == A.E_NOT_MOUNTED
    dev = _table().split()[2]
    for row in (
        # A bind mount of a directory inside the partition, not its root.
        f"40 1 {dev} /sub {target.mountpoint} rw,nosuid,nodev,noexec,noatime shared:1 - ext4 /dev/sda2 rw",
        # Another data= mode than journal.
        f"40 1 {dev} / {target.mountpoint} rw,nosuid,nodev,noexec,noatime shared:1 - ext4 /dev/sda2 rw,data=ordered",
    ):
        with pytest.raises(A.AreaError) as error:
            A.write_file(target, "x", b"x", mountinfo=lambda row=row: row)
        assert error.value.code == A.E_NOT_MOUNTED
    assert os.listdir(target.mountpoint) == []


@pytest.mark.parametrize(
    "kernel",
    [
        frozenset({"rw", "data=ordered"}),  # another default mode: the mount table shows no data=
        frozenset({"rw"}),  # journal-less: no data= anywhere
        frozenset(),  # /proc unreadable
    ],
)
def test_io_requires_the_journal_mode_from_the_kernel(tmp_path, monkeypatch, kernel):
    """A mount that mount() did not make, with no data= in the mount table, is never used."""
    target, table = _mounted(tmp_path)
    asked = []
    monkeypatch.setattr(A, "read_ext4_options", lambda device: asked.append(device) or kernel)
    with pytest.raises(A.AreaError) as error:
        A.write_file(target, "x", b"x", mountinfo=table)
    assert error.value.code == A.E_NOT_MOUNTED
    assert asked == ["/dev/sda2"] and os.listdir(target.mountpoint) == []
    with A.area_directory(target, mountinfo=table, ext4_options=journaled):
        pass  # the same mount, proven journaled, is used


def test_a_power_cut_leftover_never_blocks_a_write_and_is_cleaned(tmp_path, monkeypatch):
    target, table = _mounted(tmp_path)
    monkeypatch.setattr(A.os, "getpid", lambda: 4242)  # a kiosk's PID repeats every boot
    leftover = target.mountpoint / ".journal.json.0123456789abcdef.tmp"
    leftover.write_bytes(b"half")
    old_style = target.mountpoint / ".journal.json.4242.tmp"
    old_style.write_bytes(b"half")
    A.write_file(target, "journal.json", b"whole", mountinfo=table)
    assert A.read_file(target, "journal.json", limit=64, mountinfo=table) == b"whole"
    keep = target.mountpoint / "notes"
    keep.write_bytes(b"x")
    (target.mountpoint / ".x.fedcba9876543210.tmp").mkdir()  # not a regular file: left alone
    assert A.clean_temporary(target, mountinfo=table) == 1
    assert sorted(os.listdir(target.mountpoint)) == sorted(
        ["journal.json", "notes", ".journal.json.4242.tmp", ".x.fedcba9876543210.tmp"])


def test_a_write_that_is_in_place_but_not_durable_says_so(tmp_path, monkeypatch):
    target, table = _mounted(tmp_path)
    real_fsync = A.os.fsync
    state = {"files": 0}

    def fsync(fd):
        if stat.S_ISDIR(os.fstat(fd).st_mode):
            raise OSError("directory fsync failed")
        state["files"] += 1
        return real_fsync(fd)

    monkeypatch.setattr(A.os, "fsync", fsync)
    with pytest.raises(A.AreaError) as error:
        A.write_file(target, "journal.json", b"new", mountinfo=table)
    assert error.value.code == A.E_WRITTEN_NOT_DURABLE
    assert (target.mountpoint / "journal.json").read_bytes() == b"new" and state["files"] == 1


def test_write_keeps_a_free_space_reserve(tmp_path, monkeypatch):
    target, table = _mounted(tmp_path)

    class Full:
        f_bavail = 1
        f_frsize = A.FREE_RESERVE_BYTES

    monkeypatch.setattr(A.os, "fstatvfs", lambda fd: Full)
    with pytest.raises(A.AreaError) as error:
        A.write_file(target, "x", b"x", mountinfo=table)
    assert error.value.code == A.E_NO_SPACE
    assert os.listdir(target.mountpoint) == []


def test_module_never_names_partition_one_or_a_partition_tool():
    source = Path(A.__file__).read_text(encoding="utf-8")
    for tool in ("sfdisk", "parted", "fdisk", "wipefs", "dd", "mkfs.vfat", "mkfs.fat", "blkdiscard", "nwipe"):
        assert f'"{tool}"' not in source
    assert "LABEL=" not in source and "by-label" not in source
