# SPDX-License-Identifier: GPL-3.0-or-later
"""The embedded OS catalog (Notion Ref 188, D188-1..6).

The catalog is a JSON file inside the live system (os_catalog.json next to
this module). The release signature, manifest and stick check already cover
it, so it needs no key of its own and has no lifetime beyond its release
(D188-2, D188-5). It is still parsed strictly, as if it were untrusted:
anything unexpected makes the whole catalog unusable, and the install
choices are then unavailable. Erasing is unaffected.

Payloads are trusted only through the pinned SHA-256 (and SHA-512 where
the vendor signs one); sources are HTTPS on the listed hosts only (D188-4).
"""

from __future__ import annotations

import datetime as dt
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional, Sequence
from urllib.parse import urlsplit

SCHEMA = "beamo-os-catalog/1"
DEFAULT_PATH = Path(__file__).with_name("os_catalog.json")
MAX_CATALOG_BYTES = 256 * 1024
MAX_ENTRIES = 32
MAX_SOURCES = 4
MAX_ACCEPTED = 64
# The OS cache holds one image at a time (D185-3) in 11 696 MiB of ext4.
MAX_PAYLOAD_BYTES = 11 * 1024**3

KIND_DOWNLOAD = "download"
KIND_OWNER_SUPPLIED = "owner_supplied"
FAMILIES = ("ubuntu", "debian", "windows")
INSTALLERS = ("ubuntu-autoinstall", "debian-preseed", "windows-setup")

_ID_RE = re.compile(r"[a-z0-9][a-z0-9.-]{0,63}")
_FILE_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\.iso")
_HOST_RE = re.compile(r"(?=.{1,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")
_SHA256_RE = re.compile(r"[0-9a-f]{64}")
_SHA512_RE = re.compile(r"[0-9a-f]{128}")
_FPR_RE = re.compile(r"[0-9A-F]{40}")
_TEXT_RE = re.compile(r"[ -~]{1,160}")  # printable ASCII, one line
_UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")


class CatalogError(ValueError):
    """The catalog is unusable; ``code`` is fixed text."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Entry:
    id: str
    name: str
    family: str
    kind: str
    installer: str
    version: str
    arch: str
    secure_boot: str
    licence: str
    support_until: dt.date
    file_name: str = ""
    bytes: int = 0
    sha256: str = ""
    sha512: str = ""
    sources: tuple[str, ...] = ()
    vendor_checksums: str = ""
    vendor_key_fingerprint: str = ""
    redirect_host_suffixes: tuple[str, ...] = ()
    accepted_sha256: tuple[str, ...] = ()

    @property
    def hosts(self) -> frozenset[str]:
        return frozenset(urlsplit(url).hostname or "" for url in self.sources)


@dataclass(frozen=True)
class Catalog:
    built_utc: str
    entries: tuple[Entry, ...]
    revoked_sha256: frozenset[str]

    def entry(self, entry_id: str) -> Optional[Entry]:
        return next((entry for entry in self.entries if entry.id == entry_id), None)


def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise CatalogError("duplicate_key")
        result[key] = value
    return result


def _reject_constant(_value: str) -> Any:
    raise CatalogError("bad_number")


def https_url_ok(url: Any) -> bool:
    """HTTPS, a plain host name, default port, no credentials, query or fragment."""
    if not isinstance(url, str) or len(url) > 512 or not url.isascii():
        return False
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError:
        return False
    host = parts.hostname or ""
    return (
        parts.scheme == "https"
        and parts.netloc == host
        and port is None
        and not parts.query
        and not parts.fragment
        and bool(_HOST_RE.fullmatch(host))
        and parts.path.startswith("/")
        and ".." not in parts.path.split("/")
        and not any(c in url for c in " \\\t\r\n")
    )


def _text(raw: dict[str, Any], key: str, pattern: re.Pattern[str] = _TEXT_RE) -> str:
    value = raw.get(key)
    if not isinstance(value, str) or not pattern.fullmatch(value):
        raise CatalogError(f"bad_{key}")
    return value


def _date(raw: dict[str, Any], key: str) -> dt.date:
    value = raw.get(key)
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise CatalogError(f"bad_{key}")
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise CatalogError(f"bad_{key}") from exc


_COMMON = {"id", "name", "family", "kind", "installer", "version", "arch", "secure_boot",
           "licence", "support_until"}
_DOWNLOAD = _COMMON | {"file_name", "bytes", "sha256", "sources", "vendor_checksums",
                       "vendor_key_fingerprint"}
_DOWNLOAD_OPTIONAL = {"sha512", "redirect_host_suffixes"}
_OWNER = _COMMON | {"accepted_sha256"}


def _entry(raw: Any) -> Entry:
    if not isinstance(raw, dict):
        raise CatalogError("bad_entry")
    kind = raw.get("kind")
    keys = set(raw)
    if kind == KIND_DOWNLOAD:
        if not _DOWNLOAD <= keys <= _DOWNLOAD | _DOWNLOAD_OPTIONAL:
            raise CatalogError("bad_entry_fields")
    elif kind == KIND_OWNER_SUPPLIED:
        if keys != _OWNER:
            raise CatalogError("bad_entry_fields")
    else:
        raise CatalogError("bad_kind")
    common = dict(
        id=_text(raw, "id", _ID_RE),
        name=_text(raw, "name"),
        family=_text(raw, "family"),
        kind=kind,
        installer=_text(raw, "installer"),
        version=_text(raw, "version", re.compile(r"[0-9][0-9.]{0,15}")),
        arch=_text(raw, "arch"),
        secure_boot=_text(raw, "secure_boot"),
        licence=_text(raw, "licence"),
        support_until=_date(raw, "support_until"),
    )
    if common["family"] not in FAMILIES or common["installer"] not in INSTALLERS:
        raise CatalogError("bad_family")
    if common["arch"] != "amd64":
        raise CatalogError("bad_arch")
    if common["secure_boot"] != "signed":  # L12: no Secure Boot bypass, no unsigned OS
        raise CatalogError("bad_secure_boot")
    if kind == KIND_OWNER_SUPPLIED:
        accepted = raw.get("accepted_sha256")
        if (
            not isinstance(accepted, list) or len(accepted) > MAX_ACCEPTED
            or not all(isinstance(h, str) and _SHA256_RE.fullmatch(h) for h in accepted)
            or len(set(accepted)) != len(accepted)
        ):
            raise CatalogError("bad_accepted_sha256")
        return Entry(**common, accepted_sha256=tuple(accepted))
    size = raw.get("bytes")
    if isinstance(size, bool) or not isinstance(size, int) or not 0 < size <= MAX_PAYLOAD_BYTES:
        raise CatalogError("bad_bytes")
    sha256 = _text(raw, "sha256", _SHA256_RE)
    sha512 = _text(raw, "sha512", _SHA512_RE) if "sha512" in raw else ""
    sources = raw.get("sources")
    if (
        not isinstance(sources, list) or not 1 <= len(sources) <= MAX_SOURCES
        or not all(https_url_ok(url) for url in sources) or len(set(sources)) != len(sources)
    ):
        raise CatalogError("bad_sources")
    file_name = _text(raw, "file_name", _FILE_RE)
    if any(url.rsplit("/", 1)[1] != file_name for url in sources):
        raise CatalogError("bad_sources")
    if not https_url_ok(raw.get("vendor_checksums")):
        raise CatalogError("bad_vendor_checksums")
    suffixes = raw.get("redirect_host_suffixes", [])
    if (
        not isinstance(suffixes, list) or len(suffixes) > MAX_SOURCES
        or not all(isinstance(h, str) and _HOST_RE.fullmatch(h) and h.count(".") >= 2 for h in suffixes)
    ):
        raise CatalogError("bad_redirect_host_suffixes")
    return Entry(
        **common, file_name=file_name, bytes=size, sha256=sha256, sha512=sha512,
        sources=tuple(sources), vendor_checksums=raw["vendor_checksums"],
        vendor_key_fingerprint=_text(raw, "vendor_key_fingerprint", _FPR_RE),
        redirect_host_suffixes=tuple(suffixes),
    )


def parse(data: bytes) -> Catalog:
    """Validate a catalog document completely, or raise CatalogError."""
    if not isinstance(data, bytes) or len(data) > MAX_CATALOG_BYTES:
        raise CatalogError("too_large")
    try:
        raw = json.loads(data.decode("utf-8"), object_pairs_hook=_no_duplicates,
                         parse_constant=_reject_constant)
    except CatalogError:
        raise
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise CatalogError("not_json") from exc
    if not isinstance(raw, dict) or set(raw) != {"schema", "built_utc", "entries", "revoked_sha256"}:
        raise CatalogError("bad_fields")
    if raw["schema"] != SCHEMA:
        raise CatalogError("bad_schema")
    built = _text(raw, "built_utc", _UTC_RE)
    entries_raw = raw["entries"]
    if not isinstance(entries_raw, list) or not 1 <= len(entries_raw) <= MAX_ENTRIES:
        raise CatalogError("bad_entries")
    entries = tuple(_entry(item) for item in entries_raw)
    if len({entry.id for entry in entries}) != len(entries):
        raise CatalogError("duplicate_id")
    revoked = raw["revoked_sha256"]
    if not isinstance(revoked, list) or not all(
        isinstance(h, str) and _SHA256_RE.fullmatch(h) for h in revoked
    ):
        raise CatalogError("bad_revoked")
    return Catalog(built_utc=built, entries=entries, revoked_sha256=frozenset(revoked))


def load(path: Path = DEFAULT_PATH) -> Catalog:
    try:
        with path.open("rb") as stream:
            data = stream.read(MAX_CATALOG_BYTES + 1)
    except OSError as exc:
        raise CatalogError("unreadable") from exc
    return parse(data)


def offerable(entry: Entry, catalog: Catalog, today: dt.date) -> bool:
    """Whether an entry may be offered today (D188-5): supported and not revoked."""
    if entry.support_until < today:
        return False
    if entry.kind == KIND_DOWNLOAD:
        return entry.sha256 not in catalog.revoked_sha256
    accepted = set(entry.accepted_sha256) - catalog.revoked_sha256
    return bool(accepted)  # Windows is offered only once official ISO hashes are pinned


def offered(catalog: Catalog, today: dt.date) -> list[Entry]:
    return [entry for entry in catalog.entries if offerable(entry, catalog, today)]


def url_allowed(entry: Entry, url: str, redirect_from: Sequence[str] = ()) -> bool:
    """A URL the downloader may fetch for ``entry`` (D188-4).

    A first request must be one of the entry's exact sources. A redirect
    (``redirect_from`` is the chain so far, at most three hops) may go only
    to a source host or a documented redirect host suffix, over HTTPS, for
    the same file name.
    """
    if entry.kind != KIND_DOWNLOAD or not https_url_ok(url):
        return False
    if not redirect_from:
        return url in entry.sources
    if len(redirect_from) > 3:
        return False
    parts = urlsplit(url)
    host = parts.hostname or ""
    if parts.path.rsplit("/", 1)[-1] != entry.file_name:
        return False
    return host in entry.hosts or any(
        host == suffix or host.endswith("." + suffix) for suffix in entry.redirect_host_suffixes
    )


def owner_iso_accepted(entry: Entry, catalog: Catalog, sha256: str) -> bool:
    """An owner-supplied ISO is accepted only by an exact pinned hash (D1)."""
    return (
        entry.kind == KIND_OWNER_SUPPLIED
        and isinstance(sha256, str)
        and sha256 in entry.accepted_sha256
        and sha256 not in catalog.revoked_sha256
    )
