"""Releases ship without an Authenticode signature (decided 2026-12-01).

Jack's directive (2026-11-30): Beamo Wipe must be releasable without the
Azure signing certificate. The certificate is a later nice-to-have, not a
gate. These checks keep every release step from refusing, holding or
failing a release because `Start Beamo Wipe.exe` is unsigned. Opt-in
signing may come later, but only behind `BEAMO_AUTHENTICODE_ENABLED`
(workflow) and `BEAMO_SIGN_LAUNCHER` (build). See docs/code-signing.md.
The release's own Ed25519 manifest signatures are a different thing and
stay required. Nothing here touches them.
"""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

# Every file that builds, qualifies, stages or publishes a release.
RELEASE_PATH = (
    "scripts/check-release-ready.sh",
    "scripts/ci-blacksmith.sh",
    "scripts/ci-hosted.sh",
    "scripts/ci-desktop.sh",
    "scripts/build-desktop.sh",
    "scripts/build_desktop.py",
    "scripts/build-iso.sh",
    "scripts/build-usb-image.sh",
    "scripts/release_transfer.py",
    "scripts/publish-release-blacksmith.sh",
    "scripts/publish_release_gcs.py",
)

# Authenticode tooling or checks. `sbsigntool` (Secure Boot EFI inspection)
# is a different tool and is not matched.
AUTHENTICODE = re.compile(
    r"authenticode|osslsigncode|\bsigntool\b|sign_windows_launcher|jsign|"
    r"codesigning\.azure|BEAMO_SIGN_",
    re.IGNORECASE,
)


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_release_path_files_exist():
    for rel in RELEASE_PATH:
        assert (ROOT / rel).is_file(), rel


def test_no_release_script_checks_or_requires_authenticode():
    for rel in RELEASE_PATH:
        text = _read(rel)
        hits = [m.group(0) for m in AUTHENTICODE.finditer(text)]
        if rel == "scripts/build_desktop.py" and hits:
            # The future opt-in hook may call the signer, but only when
            # BEAMO_SIGN_LAUNCHER asks for it; without it nothing changes.
            assert "BEAMO_SIGN_LAUNCHER" in text, (rel, hits)
            continue
        assert hits == [], f"{rel} mentions Authenticode signing: {hits}"


def _workflow_steps(text: str) -> list[str]:
    """Split a workflow into its `- name:`/`- uses:` step blocks."""
    starts = [m.start() for m in re.finditer(r"(?m)^\s+- (?:name|uses):", text)]
    return [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def test_release_workflow_signing_steps_are_opt_in_only():
    text = _read(".github/workflows/release.yml")
    for step in _workflow_steps(text):
        if AUTHENTICODE.search(step) or "azure/login" in step:
            assert "if: vars.BEAMO_AUTHENTICODE_ENABLED == 'true'" in step, step
    # No job- or workflow-level condition makes an unsigned run fail.
    assert "BEAMO_AUTHENTICODE_ENABLED != " not in text
    assert not re.search(r"(?m)^\s{2,4}if:.*AUTHENTICODE", text)


def test_ci_workflows_never_sign():
    for rel in (".github/workflows/ci.yml",):
        assert not AUTHENTICODE.search(_read(rel)), rel


def test_policy_is_written_down():
    doc = _read("docs/code-signing.md")
    assert "signing is\noptional and never a release gate" in doc
    assert "tests/test_unsigned_release_path.py" in doc
    # The dropped plan step stays visibly struck through, not silently lost.
    assert "~~Make the release refuse an unsigned launcher" in doc
    # Customer copy keeps the honest unknown-publisher warning.
    assert "unknown publisher" in _read("docs/boot-card.md")
    assert "not code-signed" in _read("docs/claims.md")


def test_release_signatures_still_required():
    """Unsigned launchers never relax the release's own signatures."""
    publisher = _read("scripts/publish_release_gcs.py")
    assert "refuses publication instead of publishing unsigned" in publisher
    workflow = _read(".github/workflows/release.yml")
    assert "Sign, publish, and independently verify every release asset" in workflow
