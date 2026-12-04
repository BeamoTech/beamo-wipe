# SPDX-License-Identifier: GPL-3.0-or-later
"""Notion Ref 188: the embedded OS catalog (D188-1..6). Pure data; no network."""

from __future__ import annotations

import copy
import datetime as dt
import json

import pytest

from beamo_wipe import os_catalog as C

TODAY = dt.date(2026, 12, 4)


def shipped() -> dict:
    return json.loads(C.DEFAULT_PATH.read_text(encoding="utf-8"))


def encode(doc: dict) -> bytes:
    return json.dumps(doc).encode("utf-8")


def test_shipped_catalog_is_valid_and_matches_the_v1_list():
    catalog = C.load()
    assert [entry.id for entry in catalog.entries] == [
        "ubuntu-24.04-desktop", "debian-13-desktop", "windows-11"]
    ubuntu, debian, windows = catalog.entries
    assert (ubuntu.family, ubuntu.installer, ubuntu.kind) == ("ubuntu", "ubuntu-autoinstall", C.KIND_DOWNLOAD)
    assert (debian.family, debian.installer, debian.kind) == ("debian", "debian-preseed", C.KIND_DOWNLOAD)
    assert windows.kind == C.KIND_OWNER_SUPPLIED and windows.sources == ()
    for entry in (ubuntu, debian):
        assert entry.arch == "amd64" and entry.secure_boot == "signed"
        assert entry.bytes < C.MAX_PAYLOAD_BYTES
        assert all(url.startswith("https://") for url in entry.sources)
    # The vendors' own signing keys, pinned in scripts/build_os_catalog.py.
    assert ubuntu.vendor_key_fingerprint == "843938DF228D22F7B3742BC0D94AA3F0EFE21092"
    assert debian.vendor_key_fingerprint == "DF9B9C49EAA9298432589D76DA87E80D6294BE9B"
    assert debian.sha512 and debian.redirect_host_suffixes == ("ftp.acc.umu.se",)


def test_offered_today_excludes_windows_until_iso_hashes_are_pinned():
    catalog = C.load()
    assert [entry.id for entry in C.offered(catalog, TODAY)] == [
        "ubuntu-24.04-desktop", "debian-13-desktop"]
    doc = shipped()
    doc["entries"][2]["accepted_sha256"] = ["a" * 64]
    assert "windows-11" in [entry.id for entry in C.offered(C.parse(encode(doc)), TODAY)]


def test_entries_past_support_or_revoked_are_not_offered():
    catalog = C.load()
    assert C.offered(catalog, dt.date(2031, 1, 1)) == []
    doc = shipped()
    doc["revoked_sha256"] = [doc["entries"][0]["sha256"]]
    assert [e.id for e in C.offered(C.parse(encode(doc)), TODAY)] == ["debian-13-desktop"]
    doc["entries"][2]["accepted_sha256"] = ["b" * 64]
    doc["revoked_sha256"].append("b" * 64)
    windows = C.parse(encode(doc)).entry("windows-11")
    assert windows is not None and not C.offerable(windows, C.parse(encode(doc)), TODAY)


def _mutated(path: list, value) -> bytes:
    doc = shipped()
    target = doc
    for key in path[:-1]:
        target = target[key]
    if value is KeyError:
        del target[path[-1]]
    else:
        target[path[-1]] = value
    return encode(doc)


@pytest.mark.parametrize(
    ("path", "value", "code"),
    [
        (["schema"], "beamo-os-catalog/2", "bad_schema"),
        (["extra"], 1, "bad_fields"),
        (["entries"], [], "bad_entries"),
        (["entries", 0, "arch"], "arm64", "bad_arch"),
        (["entries", 0, "secure_boot"], "unsigned", "bad_secure_boot"),
        (["entries", 0, "kind"], "script", "bad_kind"),
        (["entries", 0, "family"], "arch", "bad_family"),
        (["entries", 0, "sha256"], "A" * 64, "bad_sha256"),
        (["entries", 0, "sha256"], "a" * 63, "bad_sha256"),
        (["entries", 1, "sha512"], "a" * 64, "bad_sha512"),
        (["entries", 0, "bytes"], 0, "bad_bytes"),
        (["entries", 0, "bytes"], True, "bad_bytes"),
        (["entries", 0, "bytes"], 20 * 1024**3, "bad_bytes"),
        (["entries", 0, "sources"], [], "bad_sources"),
        (["entries", 0, "sources", 0], "http://releases.ubuntu.com/24.04.4/ubuntu-24.04.4-desktop-amd64.iso", "bad_sources"),
        (["entries", 0, "sources", 0], "https://user@releases.ubuntu.com/24.04.4/ubuntu-24.04.4-desktop-amd64.iso", "bad_sources"),
        (["entries", 0, "sources", 0], "https://releases.ubuntu.com:8443/24.04.4/ubuntu-24.04.4-desktop-amd64.iso", "bad_sources"),
        (["entries", 0, "sources", 0], "https://releases.ubuntu.com/24.04.4/other.iso", "bad_sources"),
        (["entries", 0, "sources", 0], "https://10.0.0.1/24.04.4/ubuntu-24.04.4-desktop-amd64.iso", "bad_sources"),
        (["entries", 0, "sources", 0], "https://releases.ubuntu.com/x/../ubuntu-24.04.4-desktop-amd64.iso", "bad_sources"),
        (["entries", 0, "file_name"], "../x.iso", "bad_file_name"),
        (["entries", 0, "support_until"], "2029-13-01", "bad_support_until"),
        (["entries", 0, "name"], "Ubuntu\nInjected", "bad_name"),
        (["entries", 0, "vendor_key_fingerprint"], "843938df228d22f7b3742bc0d94aa3f0efe21092", "bad_vendor_key_fingerprint"),
        (["entries", 0, "redirect_host_suffixes"], ["com"], "bad_redirect_host_suffixes"),
        (["entries", 0, "unexpected"], 1, "bad_entry_fields"),
        (["entries", 0, "sha256"], KeyError, "bad_entry_fields"),
        (["entries", 2, "accepted_sha256"], ["a" * 64, "a" * 64], "bad_accepted_sha256"),
        (["entries", 2, "sources"], [], "bad_entry_fields"),
        (["revoked_sha256"], ["zz"], "bad_revoked"),
    ],
)
def test_any_unexpected_value_makes_the_catalog_unusable(path, value, code):
    with pytest.raises(C.CatalogError) as error:
        C.parse(_mutated(path, value))
    assert error.value.code == code


def test_duplicate_ids_keys_and_non_json_are_refused():
    doc = shipped()
    doc["entries"][1]["id"] = doc["entries"][0]["id"]
    with pytest.raises(C.CatalogError) as error:
        C.parse(encode(doc))
    assert error.value.code == "duplicate_id"
    with pytest.raises(C.CatalogError) as error:
        C.parse(b'{"schema": 1, "schema": 2}')
    assert error.value.code == "duplicate_key"
    for raw in (b"\xff", b"[", b'{"a": NaN}'):
        with pytest.raises(C.CatalogError):
            C.parse(raw)
    with pytest.raises(C.CatalogError) as error:
        C.parse(b" " * (C.MAX_CATALOG_BYTES + 1))
    assert error.value.code == "too_large"


def test_missing_catalog_is_unusable(tmp_path):
    with pytest.raises(C.CatalogError) as error:
        C.load(tmp_path / "absent.json")
    assert error.value.code == "unreadable"


def test_first_request_must_be_an_exact_source():
    catalog = C.load()
    ubuntu = catalog.entry("ubuntu-24.04-desktop")
    assert ubuntu is not None
    assert C.url_allowed(ubuntu, ubuntu.sources[0])
    assert C.url_allowed(ubuntu, ubuntu.sources[1])
    other = ubuntu.sources[0].replace("24.04.4/", "24.04.3/")
    assert not C.url_allowed(ubuntu, other)
    assert not C.url_allowed(ubuntu, "https://evil.example/ubuntu-24.04.4-desktop-amd64.iso")


def test_redirects_only_to_documented_hosts_for_the_same_file():
    catalog = C.load()
    debian = catalog.entry("debian-13-desktop")
    assert debian is not None
    start = [debian.sources[0]]
    good = "https://saimei.ftp.acc.umu.se/debian-cd/13.8.0/amd64/iso-dvd/debian-13.8.0-amd64-DVD-1.iso"
    assert C.url_allowed(debian, good.replace("13.8.0", debian.version), redirect_from=start)
    for bad in (
        "https://ftp.acc.umu.se.evil.example/x/" + debian.file_name,
        "https://evilftp.acc.umu.se/x/" + debian.file_name,
        "http://saimei.ftp.acc.umu.se/x/" + debian.file_name,
        "https://saimei.ftp.acc.umu.se/x/other.iso",
    ):
        assert not C.url_allowed(debian, bad, redirect_from=start), bad
    assert not C.url_allowed(debian, debian.sources[0], redirect_from=start * 4)
    ubuntu = catalog.entry("ubuntu-24.04-desktop")
    assert ubuntu is not None
    assert not C.url_allowed(ubuntu, "https://mirror.example.org/x/" + ubuntu.file_name, redirect_from=[ubuntu.sources[0]])


def test_owner_supplied_iso_is_accepted_only_by_an_exact_pin():
    doc = copy.deepcopy(shipped())
    doc["entries"][2]["accepted_sha256"] = ["c" * 64]
    catalog = C.parse(encode(doc))
    windows = catalog.entry("windows-11")
    assert windows is not None
    assert C.owner_iso_accepted(windows, catalog, "c" * 64)
    assert not C.owner_iso_accepted(windows, catalog, "C" * 64)
    assert not C.owner_iso_accepted(windows, catalog, "d" * 64)
    ubuntu = catalog.entry("ubuntu-24.04-desktop")
    assert ubuntu is not None and not C.owner_iso_accepted(ubuntu, catalog, ubuntu.sha256)
    assert not C.url_allowed(windows, "https://example.org/x.iso")
