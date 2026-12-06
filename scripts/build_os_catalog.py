#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the embedded OS catalog from vendor-signed checksum files (Notion Ref 188).

    build_os_catalog.py OUTPUT.json

Run on a maintainer or release worker with network access, never on the
stick. For each v1 entry (D188-6) it:

1. fetches the vendor's signing key and refuses it unless its fingerprint
   is the one pinned here;
2. fetches the vendor's checksum file and detached signature and checks
   them with gpgv against that key alone;
3. picks the image by an exact file-name pattern and records its SHA-256
   (and SHA-512 where the vendor signs one);
4. reads the image size from an HTTPS HEAD of the primary source.

No image is downloaded. The output is reviewed and committed as
src/beamo_wipe/os_catalog.json, so the catalog is covered by the release
signature (D188-2). Windows 11 is owner-supplied (D1); its accepted ISO
hashes are kept from the existing catalog, never invented here.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from beamo_wipe import os_catalog  # noqa: E402

KEYSERVER = "https://keyserver.ubuntu.com/pks/lookup?op=get&options=mr&search=0x{}"
MAX_TEXT = 256 * 1024
TIMEOUT = 60

VENDORS = {
    "ubuntu": {
        # Ubuntu CD Image Automatic Signing Key (2012) <cdimage@ubuntu.com>
        "fingerprint": "843938DF228D22F7B3742BC0D94AA3F0EFE21092",
        "sums": {"sha256": ("https://releases.ubuntu.com/24.04/SHA256SUMS",
                            "https://releases.ubuntu.com/24.04/SHA256SUMS.gpg")},
        "pattern": r"ubuntu-24\.04(?:\.\d+)?-desktop-amd64\.iso",
        "primary": "https://releases.ubuntu.com/{version}/{name}",
        "archive": "https://old-releases.ubuntu.com/releases/{version}/{name}",
        "version": lambda name: name.split("-")[1],
        "redirect_host_suffixes": [],
    },
    "debian": {
        # Debian CD signing key <debian-cd@lists.debian.org>
        "fingerprint": "DF9B9C49EAA9298432589D76DA87E80D6294BE9B",
        "sums": {
            "sha256": ("https://cdimage.debian.org/debian-cd/current/amd64/iso-dvd/SHA256SUMS",
                       "https://cdimage.debian.org/debian-cd/current/amd64/iso-dvd/SHA256SUMS.sign"),
            "sha512": ("https://cdimage.debian.org/debian-cd/current/amd64/iso-dvd/SHA512SUMS",
                       "https://cdimage.debian.org/debian-cd/current/amd64/iso-dvd/SHA512SUMS.sign"),
        },
        "pattern": r"debian-13\.\d+\.\d+-amd64-DVD-1\.iso",
        "primary": "https://cdimage.debian.org/debian-cd/{version}/amd64/iso-dvd/{name}",
        "archive": "https://cdimage.debian.org/cdimage/archive/{version}/amd64/iso-dvd/{name}",
        "version": lambda name: name.split("-")[1],
        # cdimage.debian.org is hosted by Academic Computer Club, Umea
        # University, and redirects each image to one of its ftp.acc.umu.se hosts.
        "redirect_host_suffixes": ["ftp.acc.umu.se"],
    },
}

ENTRIES = {
    "ubuntu": {
        "id": "ubuntu-24.04-desktop",
        "name": "Ubuntu 24.04 LTS Desktop",
        "family": "ubuntu",
        "installer": "ubuntu-autoinstall",
        "licence": "Free software (mostly GPL); some firmware and drivers are proprietary",
        # Canonical: standard security maintenance for 24.04 LTS ends May 2029.
        "support_until": "2029-05-31",
    },
    "debian": {
        "id": "debian-13-desktop",
        "name": "Debian 13 Desktop",
        "family": "debian",
        "installer": "debian-preseed",
        "licence": "Free software (DFSG); non-free firmware only where the PC needs it",
        # Debian LTS for Debian 13 ("trixie") ends 30 June 2030.
        "support_until": "2030-06-30",
    },
}


class CatalogBuildError(SystemExit):
    pass


def fetch(url: str, limit: int = MAX_TEXT) -> bytes:
    if not url.startswith("https://"):
        raise CatalogBuildError(f"refusing non-HTTPS URL {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "beamo-wipe-catalog-builder"})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:  # noqa: S310 - HTTPS only
        data = response.read(limit + 1)
    if len(data) > limit:
        raise CatalogBuildError(f"{url} is larger than {limit} bytes")
    return data


def head_size(url: str, entry: dict) -> int:
    request = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "beamo-wipe-catalog-builder"})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:  # noqa: S310 - HTTPS only
        final = response.geturl()
        length = response.headers.get("Content-Length", "")
    if final != url:
        # The stick will follow the same redirect only to a documented host.
        probe = os_catalog.parse(json.dumps({
            "schema": os_catalog.SCHEMA, "built_utc": "2026-01-01T00:00:00Z",
            "entries": [dict(entry, bytes=1)], "revoked_sha256": [],
        }).encode()).entries[0]
        if not os_catalog.url_allowed(probe, final, redirect_from=[url]):
            raise CatalogBuildError(f"{url} redirected to an undocumented host: {final}")
    if not length.isdigit() or int(length) <= 0:
        raise CatalogBuildError(f"{url} has no usable Content-Length")
    return int(length)


def keyring(fingerprint: str, work: Path) -> Path:
    """A gpgv keyring holding only the pinned key, refused unless it matches."""
    home = work / f"gnupg-{fingerprint[-8:]}"
    home.mkdir(mode=0o700)
    key = work / f"{fingerprint}.asc"
    key.write_bytes(fetch(KEYSERVER.format(fingerprint)))
    env = {"GNUPGHOME": str(home), "PATH": "/usr/bin:/bin", "LC_ALL": "C"}
    subprocess.run(["gpg", "--batch", "--quiet", "--import", str(key)],  # noqa: S603, S607
                   check=True, env=env, capture_output=True)
    listing = subprocess.run(["gpg", "--batch", "--with-colons", "--fingerprint"],  # noqa: S603, S607
                             check=True, env=env, capture_output=True, text=True).stdout
    primaries = []
    lines = listing.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("pub:") and index + 1 < len(lines) and lines[index + 1].startswith("fpr:"):
            primaries.append(lines[index + 1].split(":")[9])
    if primaries != [fingerprint]:
        raise CatalogBuildError(f"key server returned {primaries}, expected only {fingerprint}")
    ring = work / f"{fingerprint}.gpg"
    exported = subprocess.run(["gpg", "--batch", "--export", fingerprint],  # noqa: S603, S607
                              check=True, env=env, capture_output=True).stdout
    ring.write_bytes(exported)
    return ring


def verified_sums(sums_url: str, sig_url: str, ring: Path, work: Path) -> dict[str, str]:
    sums = work / Path(sums_url).name
    sig = work / Path(sig_url).name
    sums.write_bytes(fetch(sums_url))
    sig.write_bytes(fetch(sig_url))
    result = subprocess.run(["gpgv", "--keyring", str(ring), str(sig), str(sums)],  # noqa: S603, S607
                            capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise CatalogBuildError(f"signature check failed for {sums_url}: {result.stderr.strip()}")
    table: dict[str, str] = {}
    for line in sums.read_text(encoding="ascii").splitlines():
        parts = line.split()
        if len(parts) == 2:
            table[parts[1].lstrip("*")] = parts[0].lower()
    return table


def build_entry(vendor: str, work: Path) -> dict:
    spec = VENDORS[vendor]
    ring = keyring(spec["fingerprint"], work)
    digests: dict[str, dict[str, str]] = {}
    for algorithm, (sums_url, sig_url) in spec["sums"].items():
        digests[algorithm] = verified_sums(sums_url, sig_url, ring, work)
    names = [name for name in digests["sha256"] if re.fullmatch(spec["pattern"], name)]
    if not names:
        raise CatalogBuildError(f"{vendor}: no image matches {spec['pattern']}")
    # The vendor may list several point releases; take the newest.
    name = max(names, key=lambda n: tuple(int(p) for p in spec["version"](n).split(".")))
    version = spec["version"](name)
    primary = spec["primary"].format(version=version, name=name)
    entry = dict(ENTRIES[vendor])
    entry.update({
        "redirect_host_suffixes": spec["redirect_host_suffixes"],
        "kind": os_catalog.KIND_DOWNLOAD,
        "version": version,
        "arch": "amd64",
        "secure_boot": "signed",
        "file_name": name,
        "bytes": 1,
        "sha256": digests["sha256"][name],
        "sources": [primary, spec["archive"].format(version=version, name=name)],
        "vendor_checksums": spec["sums"]["sha256"][0],
        "vendor_key_fingerprint": spec["fingerprint"],
    })
    if "sha512" in digests:
        entry["sha512"] = digests["sha512"][name]
    entry["bytes"] = head_size(primary, entry)
    return entry


def windows_entry(existing: Optional[dict]) -> dict:
    accepted = list(existing.get("accepted_sha256", [])) if existing else []
    return {
        "id": "windows-11",
        "name": "Windows 11 Home or Pro",
        "family": "windows",
        "kind": os_catalog.KIND_OWNER_SUPPLIED,
        "installer": "windows-setup",
        "version": "11",
        "arch": "amd64",
        "secure_boot": "signed",
        # Hashes of official Microsoft ISOs, copied by a person from Microsoft's
        # download page (D1). Empty means Windows 11 is not offered yet.
        "accepted_sha256": accepted,
        "licence": "Proprietary; needs a valid Windows licence",
        # Home and Pro are serviced per feature version (25H2: until 2027-10-12).
        # Whoever adds ISO hashes sets this to that version's end of servicing.
        "support_until": existing.get("support_until", "2027-10-12") if existing else "2027-10-12",
    }


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        raise CatalogBuildError("usage: build_os_catalog.py OUTPUT.json")
    output = Path(args[0])
    existing_windows = None
    try:
        current = json.loads(os_catalog.DEFAULT_PATH.read_text(encoding="utf-8"))
        existing_windows = next((e for e in current.get("entries", []) if e.get("id") == "windows-11"), None)
    except (OSError, ValueError):
        pass
    with tempfile.TemporaryDirectory() as temporary:
        work = Path(temporary)
        entries = [build_entry("ubuntu", work), build_entry("debian", work), windows_entry(existing_windows)]
    catalog = {
        "schema": os_catalog.SCHEMA,
        "built_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "entries": entries,
        "revoked_sha256": [],
    }
    data = (json.dumps(catalog, indent=2, sort_keys=True) + "\n").encode("utf-8")
    os_catalog.parse(data)  # the stick's own validator must accept it
    with output.open("xb") as stream:
        stream.write(data)
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
