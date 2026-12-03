"""The image vulnerability gate retries only a lost security-tracker download.

Main 5474da80 (ci.yml 45696176943) failed once when debsecan could not
download the Debian security tracker. The gate must still stop on every other
debsecan failure, on fixed vulnerabilities, and after three lost downloads.
"""

from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
START = "if command -v debsecan >/dev/null 2>&1; then"
END = 'log "live filesystem package and permission policy verified"'

pytestmark = pytest.mark.skipif(
    sys.platform == "win32" or shutil.which("bash") is None,
    reason="runs the gate's bash block with a fake debsecan",
)


def _gate_block():
    script = (ROOT / "scripts/qemu-verify.sh").read_text(encoding="utf-8")
    start = script.index(START)
    return script[start : script.index(END, start)]


def _run(tmp_path, outcomes):
    """outcomes: one of "ok", "vulnerable", "download", "other" per call."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    plan = tmp_path / "plan"
    plan.write_text("\n".join(outcomes) + "\n")
    fake = bin_dir / "debsecan"
    fake.write_text(
        "#!/bin/bash\n"
        f'calls="{tmp_path}/calls"; echo x >>"$calls"\n'
        f'outcome="$(sed -n "$(wc -l <"$calls")p" "{plan}")"\n'
        'case "$outcome" in\n'
        "  ok) exit 0 ;;\n"
        '  vulnerable) echo "openssl"; exit 0 ;;\n'
        "  download) echo 'error: while downloading https://security-tracker."
        "debian.org/tracker/debsecan/release/1/bookworm:' >&2; exit 1 ;;\n"
        "  *) echo 'error: bad status file' >&2; exit 1 ;;\n"
        "esac\n"
    )
    fake.chmod(0o755)
    harness = (
        "set -Eeuo pipefail\n"
        'log() { echo "[qemu-verify] $*"; }\n'
        "sleep() { :; }\n"
        f'RUN_ROOT="{tmp_path}"; EVIDENCE_DIR="{tmp_path}"; SQUASH_MOUNT="{tmp_path}"\n'
        + _gate_block()
        + 'echo GATE_PASSED\n'
    )
    result = subprocess.run(
        ["bash", "-c", harness],
        capture_output=True,
        text=True,
        env={"PATH": f"{bin_dir}:/usr/bin:/bin"},
        timeout=60,
    )
    calls = (tmp_path / "calls").read_text().count("x") if (tmp_path / "calls").exists() else 0
    return result, calls


@pytest.mark.parametrize(
    "outcomes, passes, calls",
    [
        (["ok"], True, 1),
        (["download", "ok"], True, 2),
        (["download", "download", "ok"], True, 3),
        (["download", "download", "download"], False, 3),
        (["other"], False, 1),
        (["download", "other"], False, 2),
        (["vulnerable"], False, 1),
        (["download", "vulnerable"], False, 2),
    ],
)
def test_only_lost_tracker_downloads_are_retried(tmp_path, outcomes, passes, calls):
    result, made = _run(tmp_path, outcomes)
    assert made == calls, result
    assert ("GATE_PASSED" in result.stdout) is passes, result
    if not passes:
        assert result.returncode != 0
        assert (
            "debsecan failed; the image vulnerability gate did not run" in result.stderr
            or "ISO contains packages with fixed Debian vulnerabilities" in result.stderr
        )
