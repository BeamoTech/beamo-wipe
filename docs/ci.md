# Continuous integration gates

**Blacksmith through GitHub Actions is the current CI platform.** This follows
the operator's 2026-09-26 correction and supersedes the Google Cloud guidance.
The workflow is `.github/workflows/ci.yml`; the stable check name is `CI gate`.
See [the migration audit](evidence/ci-audit-20260926/README.md) for measured
rollout status. A configured workflow is not proof of a successful hosted run.

## Execution

GTK bindings (`gi`, GTK 3 and ATK 1) are optional on the macOS development
setup. Mixed test modules skip only their GTK runtime tests when `gi` is
absent, using the existing `pytest.importorskip` pattern before GTK imports;
their non-GTK tests still run. An installed but broken binding, wrong GTK
version, initialization error or assertion failure is not a dependency skip.

Linux qualification requires the declared `python3-gi` and `gir1.2-gtk-3.0`
packages (including ATK). The shared `ci-hosted.sh` test gate imports the
required namespaces before pytest and checks its JUnit report with
`scripts/check-gtk-test-results.py`: both mixed-module GTK regressions must
execute and pass exactly once. Missing, skipped, failed or duplicated cases
fail the gate. This applies to both CI and release qualification through
`ci-blacksmith.sh sources`; local skips are not Linux qualification evidence.

Local Orca tests start a private Xvfb at 72 DPI and use `xdpyinfo` from
`x11-utils` to check that an X11 client can connect. This also works when WSL
provides a read-only `/tmp/.X11-unix` and Xvfb serves an abstract socket.
The test never replaces the desktop's X server or changes that mount.

Start with [local development and operation-specific doctor checks](development.md).
PRs targeting `main` and pushes to `main` run every gate. Pushing a branch with
an open PR updates that PR and triggers CI; only branches without a PR avoid
automatic qualification. Opening a PR, pushing its updates, merging to main,
or manually dispatching is consequential hosted execution. Do none of these
during a local-only task.

Local checks (no hosted execution):

```bash
python3 -m pytest
./scripts/test-all.sh
```

Inspect existing runs through GitHub's web UI or the optional authenticated
GitHub CLI (read-only):

```bash
gh run list --repo BeamoTech/beamo-wipe --workflow ci.yml
```

Only when a new hosted run is authorized and no equivalent run exists, dispatch
the current verification branch explicitly:

```bash
gh workflow run ci.yml --repo BeamoTech/beamo-wipe --ref "$(git branch --show-current)"
```

Record the actual tested SHA: PR runs use GitHub's merge revision and its
base/head parents; main runs use the pushed main revision. Release readiness
requires a successful main `push` run for the exact tagged commit. Neither
local checks, PR qualification nor a manual branch run replaces it.

The Linux image runner is GitHub's standard `ubuntu-24.04` runner (free for this public repository; Blacksmith was retired on 2026-12-01 under the no-paid-CI policy). An earlier full
[qualification run](https://github.com/BeamoTech/beamo-wipe/actions/runs/36293739547)
passed on source commit `6feba1e50ad7d668f6e5b84b13fb32cd3795ec5d`,
including the ISO, all seven Linux receipts, and 12 KVM guest commands. The
single completed run took 17m38s; see the [optimization audit](evidence/ci-optimization-20260926.md)
for its scope and cost comparison. Native Windows launcher tests run
independently on GitHub's standard `windows-2025` runner; both jobs
must succeed for the aggregate `CI gate` check to pass. Each source gate runs in its own
container using the content-addressed Debian bookworm image already pinned
by the ISO builder. The shared checkout has the same absolute path inside
and outside Docker so sibling ISO bind mounts resolve correctly. No developer
credentials, signing keys, environment secrets, or GitHub token are passed to
these containers. Checkout does not retain Git credentials.

| Phase | Validation |
| --- | --- |
| Workflow | actionlint 1.7.7, including shell validation |
| lint | Python compile, blocking Ruff including security rules, existing developer-tool formatting gate, ShellCheck and blocking mypy |
| tests | Full fake-device pytest at Xvfb 72 DPI; Orca in a separate clean D-Bus/X session; both groups run concurrently with private runtime directories and both JUnit reports counted in the receipt; Node, Playwright/Chromium, QR decoder and pinned Go installed so their tests execute |
| preview | Web, console, helper and embedded JavaScript syntax |
| desktop-launchers | Pinned Go 1.26.11, Linux race/vet/fuzz, shipped Windows and Linux launcher builds, tested bundle |
| Windows | Native Go tests/vet including Win32 and PowerShell fixtures, on pinned Go 1.26.11 |
| negative | Private safety mutation must produce the expected failing fake-device test, followed by a passing unmodified-source test |
| iso | Tested launchers, pinned nwipe v0.42, build provenance, ISO size/PVD/checksums |
| qemu | ISO and USB image inspection, installed-package inventory, fixed-vulnerability scan, BIOS boot files bound to Debian 12 syslinux, isolated shipped-nwipe tests, BIOS/UEFI/Secure Boot checks, full erase journeys per method (virtio) plus SATA (AHCI, BIOS, FAT32 report) and NVMe (UEFI, exFAT report) journeys from a writable USB stick, manifest finalization |

The five source phases run concurrently; every process is waited for and any
failure stops image building. ISO waits for all source gates. QEMU follows ISO
on the same disposable worker. There are no ISO/QEMU skip inputs in the
workflow. PRs receive full QEMU coverage, including image vulnerability checks.
KVM is required; an early privileged API probe checks capability before costly
source/build work. It also initializes loop, squashfs and FAT support and proves a
read-only private-file loop pool before Docker enumerates devices. Blacksmith
guest commands require KVM without a software-emulation fallback.
Runner-user group membership is not used as a proxy for container access. Mac emulation cannot substitute for this gate. QEMU receives
only newly created regular-file images. Host-side ISO inspection uses xorriso
on a hash-bound private snapshot, avoiding dependence on the worker kernel
having an ISO9660 driver; the live SquashFS is inspected read-only. No host `/dev` tree is bound into a
container, and the QEMU script rejects `/dev/` guest-drive arguments.

The image build uses privileged Docker as before. The QEMU container needs
privileges for private file-backed loop mounts; its loop identity checks must
remain intact. Run this only on isolated disposable workers.

## Caches, concurrency and evidence

The workflow explicitly persists only pip download caches; the key binds the Debian architecture,
CI dependency-install script, and project manifest. A fallback can restore an
older trusted pip download cache when the script changes, subject to cache
branch access. Only a successful push to
`main` saves a cache. PRs may restore it but cannot update the trusted key.
Compiled launchers, manifests, test results and images are never cached.
The organization's existing Blacksmith Docker image cache is enabled separately;
it may reuse the pinned Debian base image. It does not replace execution of
these containerized gates or the freshly generated artifact receipts.
The ISO builder omits disposable pip, test, type-check, virtualenv and preview
caches when it copies the checkout into its private live-build filesystem.

New PR runs cancel older runs for the same PR. Main and manually dispatched runs are not cancelled by
concurrency policy. Linux image work is bounded at 120 minutes, Windows at 20, and aggregation at five. Action references use
immutable commit hashes. No path filters can leave an unchanged required
check missing. `pull_request_target` is not used.

Build IDs are UUIDv5 values derived from repository/run ID/attempt. All phases
share that ID and source commit; receipts also record `runner=blacksmith`,
GitHub run ID, attempt and repository. Artifact names contain source SHA, run
ID and attempt. Logs, receipts, JUnit and checksum/manifest/USB-metadata sidecars are kept
for seven days even on failure. The private QEMU temporary-path receipt is
excluded. ISO/USB binaries are not uploaded by this verification workflow.
Gate receipts report execution duration; GitHub step timings additionally
include dependency/bootstrap time. Never compare those two timings as if they
were the same measurement.

## Required checks and rollout

Require `CI gate` on `main`, with up-to-date branches, no force pushes and no
deletion. Administrator enforcement remains enabled, and the required check
stays bound to the GitHub Actions app. Changes to workflow and protection files
use the same PR and CI gate.

On 2026-10-01 the sole maintainer removed the separate non-author approval
requirement. A qualified PR may be merged with maintainer authorization,
including an agent-authored PR opened through the maintainer's account. No
approving-review count or alternate PR author is required. CI has no bypass.
Review comments and automated findings still need assessment; their resolution
does not replace the exact-commit `CI gate`. Publication remains separately
authorized. The [policy verification](evidence/sole-maintainer-policy-20261001.md)
records the owner decision and actual protection settings. It supersedes the
review requirement in older dated audits.

The optional `.github/workflows/agent-pr.yml` authoring route is retained; it
is not a prerequisite for this sole-maintainer workflow. Its historical setup
and unverified App/environment dependencies remain in the
[dated review audit](evidence/pr-review-enforcement-20260928.md).

The manual `.github/workflows/screen-awake.yml` runs the BW-168 screen-awake
probe (#168): the screen stays lit through an erase longer than the 600 s
blank timeout and blanks again after Done. It is `workflow_dispatch` only, so
it is not a required check, a PR or main gate, or a release gate. It runs the
same source gates as `ci.yml` (the QEMU gate's provenance step needs every
gate's receipt), builds the ISO, runs every QEMU journey, then the probe with
`QEMU_SCREEN_AWAKE=1`, and keeps `qemu-evidence/` (frames and
`screen-awake-verdict.json`) as a 7-day artifact. Run it with
`gh workflow run screen-awake.yml --repo BeamoTech/beamo-wipe --ref main`; it
takes about two hours of Blacksmith time.

At the initial CI migration audit, GitHub reported no classic protection or
ruleset on `main`, and no custom Actions workflow. By 2026-09-28, classic
protection required the strict `CI gate` but no approving review; this later
state is recorded in the dated review audit. Blacksmith is installed in the organization
with selected repository access; repository enrollment is demonstrated by hosted Linux and Windows execution. Current canonical repository is `BeamoTech/beamo-wipe`;
`BeamoINT/beamo-wipe` redirects there. Current rollout evidence belongs in the
linked dated audit, not in claims inferred from this configuration.

## Publication, provenance and rollback

CI never publishes. The ordinary `ci.yml` has no signing secret, write
permission or cloud identity. A green check does not authorize a release.
The separately authorized `release.yml` is manual on `main`; it requires a
tag at the exact commit of a successful main `CI gate` (including native
Windows), then reruns all seven Linux gates in a credential free Blacksmith
job. A short-lived artifact transfers only verified image bytes and evidence
to a separate protected publisher job. That job rechecks every transfer hash
and all publisher evidence before it obtains GitHub OIDC credentials. The
dedicated GCP account reads the existing
signing secret and writes immutable objects to the existing release bucket;
GCP does not run the CI. GitHub receives a draft whose every asset digest is
checked before it becomes public.

The retained `cloudbuild.yaml`, `ci-cloud.sh` and trigger installer are legacy
tooling, not the current CI route. Do not invoke Google Cloud for current CI.
The GCS publisher remains the signed-release byte verifier and now supports
renewable workload identity credentials from the manual Blacksmith job. The
GitHub workload identity provider is restricted to this repository ID, the
manual release workflow and `main`; its service-account impersonation binding
must be approved and configured before that workflow can publish.

Existing publisher checks remain required for any authorized publication:
clean/tagged source, all passing gates, exact artifact hashes and package
inventory, detached Ed25519 signature, no-overwrite upload, remote byte
verification, and completion marker last. Build inputs are pinned where the
project currently pins them, but Debian package repositories remain mutable;
this does **not** establish bit-for-bit reproducible ISO bytes. Record installed
package versions and hashes for each build.

Each release manifest records its prior-stable rollback target in
`prior_stable` (`PRIOR_STABLE` in `src/beamo_wipe/release_manifest.py`).
The current source records the signed `beamo-wipe-0.2.11-amd64.iso`, SHA-256
`9694068e4d70824b316f12da9bd4c0ee964809d15ce5ad4d406333f710176305`. For a
rollback, use the `prior_stable` record in the signed manifest of the release
being rolled back.
See [release verification](release-verification.md) and [runbook](runbook.md).
Do not relabel a fresh build as the old verified artifact.

## Failure triage

- Queued Blacksmith job: verify App enrollment for this repository; do not
  silently fall back to Google Cloud or an untrusted self-hosted machine.
- Missing KVM: fix the Blacksmith x86_64 worker capability; do not weaken the
  gate or wait on local Mac TCG.
- Tk clipping: use Xvfb 72 DPI, never VNC at 96 DPI.
- Missing live-build generated config: source checks still run; image tests
  requiring actual build outputs run against the image in the hosted phase.
- Failed tests, security scan or negative test: fix the cause; do not mask the
  exit code or weaken coverage to obtain a green check.
- Stale receipt/output: rerun on a fresh worker; never overwrite provenance to
  disguise a partial run.

## Desktop and regular-file packaging checks

Use the repository-pinned Go 1.26.11 for shipped builds. From `desktop/`,
`go test -race ./...` and `go vet ./...` run the local launcher gate.
The Blacksmith Windows job compiles and runs the actual Win32 and Windows
PowerShell fixtures, so the Linux Blacksmith gate skips its duplicate Windows
test-binary cross-compilation. Standalone and legacy callers retain that check.
The Linux desktop gate still builds the shipped Windows launcher. The Windows
fixtures include Unicode identities and 512-byte/4096-byte sector layouts.

The Linux utility integration test enumerates disks only when
`BEAMO_DESKTOP_NATIVE_INVENTORY_TEST=1`; `scripts/ci-desktop.sh` opts in on its
isolated hosted runner. Leave it unset on developer machines. All other local
launcher tests use fixture data and fake firmware. No test requests a host
restart.

The hosted Python phase installs `dosfstools` and `mtools`. With those tools on PATH, `tests/test_usb_image_readback.py` builds
64 MiB regular-file FAT32 fixtures, embeds them at the image's 1 MiB partition
offset, and checks manifest/launcher readback and failure cases. No mount,
loop device, or physical device is used. This does not replace ISO provenance,
Syslinux/GRUB boot, or the full 2 GiB image gate. The image builder assembles
and reads back a private staged image on the output filesystem, then publishes
the image and its checksum and ISO-binding sidecars with no-overwrite links.
A failed assembly or readback leaves no final image or sidecars, so a corrected
build can be retried without deleting an unverified artifact by hand.
