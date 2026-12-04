# Beamo Wipe — AI agent guide

`AGENTS.md` is the sole guide for all agents.

Prior context: `.ai/memory/MEMORY.md`; read only relevant notes.

## CI, cost and documentation

Read `~/dev/AGENTS.md` for shared checkout, cost, documentation and storage rules.

- Iterate locally; run the applicable full local gate before release. Hosted
  CI is only for necessary final public/customer production verification,
  never routine work, draft PRs, previews or unshipped instruction/doc maintenance. Local
  scripts named `ci` remain local; do not push merely to trigger CI.
- Run the fewest required hosted jobs. Reuse only evidence for the exact final
  SHA, artifacts and config; revalidate after changes. Fix every candidate/gate
  failure and material warning, then rerun until all applicable checks pass.
  Pending, canceled, blocked, timed out and unexpected skips are not passes;
  path skips require workflow evidence. Never weaken tests/coverage or retry blindly.
- Check automatic triggers and gate publication on successful verification.
  Preserve required statuses, branch protection, scheduled security/ops checks,
  native acceptance and approvals; record proof and verify after deployment.
  No hosted CI means retain local/manual gates. Changes to automation or
  publication need task authority. Avoid duplicate providers/runs.

**Project gate:** Use local pytest, preview and focused safety tests while developing. Reserve
Blacksmith's full `ci.yml` ISO/QEMU and native Windows gates for the final public
ISO/launcher candidate; dispatch on a verification ref when needed before
publication. Retain every safety phase and source receipt. `release.yml` is a
separately authorized publisher; ordinary edits do not need an ISO CI build.

## Project

Guided **nwipe** front-end plus a Debian live ISO. Beamo Wipe does not implement a wipe engine. It discovers disks, refuses to target the boot USB, walks a non-technical owner through confirms, then execs pinned **nwipe v0.42**.

Repo: `https://github.com/BeamoTech/beamo-wipe` (old BeamoINT URL redirects) (slug `beamo-wipe`). Branding may say Beamo Wipe; do not rename nwipe.

## Shared-checkout discipline

Other agents may be working here. Stage explicit paths only. Never `git add -A`. Never commit `*.iso`, USB images, or secrets.

## Unattended development host

The owner's Windows development PC has no physical access or independent
firmware/live-environment recovery available. Preserve its running Windows
session and every connected physical USB. This constraint applies to WSL,
containers, helpers and child processes as well as the Windows shell.

- Do not restart, shut down, log off, suspend or hibernate this host; change
  BootNext/BootOrder, firmware, Secure Boot or recovery settings; or disconnect
  its network/remote-access service. Do not weaken UAC or protections to get
  around an inaccessible prompt. A dependency requiring these actions is blocked.
- Do not eject, dismount, offline, reset, unbind, pass through, repartition,
  format or raw-write a connected physical disk, or modify a physical USB for
  development. Keep them connected. Do not use `wsl --mount`, USB/IP or VM
  passthrough on this host's devices. Existing read-only inventory is not
  permission for a write.
- Use `dev.py` fake previews/tests, regular temporary files and fake firmware.
  Privileged ISO/QEMU/loop-device acceptance belongs on a separately authorized,
  disposable isolated worker with no host-disk passthrough. Its cleanup may
  detach only its positively identified fixture, never this PC's USB.
- Use the existing WSL2 distribution if usable; do not install/reconfigure
  virtualization, drivers, remote access or reboot-dependent features here.
  Missing native platforms stay pending; do not relabel cross-builds as acceptance.
- Coordinate local guests with the dual-USB agent's common OS byte-locked
  `%USERPROFILE%\beamo-release-evidence\coordination\vm-slot.lock`, held through
  owned teardown. At most one owned guest, 2 vCPU, 6 GB RAM and 100 GB newly
  allocated internal storage. Unknown active workers or lock contention block
  admission; never stop a peer or delete a lock to take over. No local guest
  is authorized merely by this documentation.
- Physical reconnect/readback, firmware boot, valuable-disk disconnection and
  real-device acceptance remain **NOT TESTED / BLOCKED** as their procedure
  requires. A warm read or virtual hotplug cannot satisfy a physical reconnect.

See [remote-only development](docs/remote-development.md) for commands, evidence
boundaries and coordination. A future physical session requires an explicit
owner update and the original safety/recovery prerequisites; elapsed time or
an earlier USB-write approval does not lift this constraint.

## Canonical commands

```bash
python3 -m pytest
./scripts/test-all.sh
gh workflow run ci.yml --repo BeamoTech/beamo-wipe  # Blacksmith hosted gate
./preview                # Tk window, fake disks, nothing erased
./preview --web          # browser click-through
./scripts/build-iso.sh   # amd64 live image (Blacksmith, not this Mac)
```

Local pytest is the fast gate. Actions/Blacksmith `.github/workflows/ci.yml` runs the `CI gate`: lint/types, Python, preview, launchers, negatives, amd64 ISO, full QEMU and native Windows checks. PR/main triggers run every phase; manually dispatch only necessary final verification branches. See `docs/ci.md`; observe hosted success before claiming it.

ISO/QEMU: disposable Blacksmith x86_64/KVM workers, not Apple silicon amd64 emulation; never attach host disks. `cloudbuild.yaml`, `ci-cloud.sh` and Cloud triggers are legacy; do not invoke GCP CI or request gcloud login. `ci.yml` is secret-free and cannot publish. Authorized `release.yml` needs a tagged, qualified `main`, credential-free build, measured private transfer, protected publisher and narrow GitHub OIDC binding; existing GCP key/bucket are signing/storage only. See `.ai/memory/iso-builds-on-cloud.md`.

## Cloud agent environment

Cloud VMs: x86_64 Ubuntu. `.cursor/environment.json` runs `.cursor/install.sh`, then `.cursor/start.sh` (dockerd, Xvfb `:99`, 72 DPI). Fast smoke: `.cursor/check.sh`.

Tk layout checks need 72 DPI. VNC `DISPLAY=:1` is 96 DPI and clips; keep that computer-use display unchanged. Run:

```bash
dbus-run-session -- xvfb-run -a -s "-screen 0 1600x1000x24 -dpi 72" python3 -m pytest
```

`.cursor/start.sh` launches Xvfb on `:99` at 72 DPI, so `DISPLAY=:99 dbus-run-session -- python3 -m pytest` works. Do not replace `:1` (computer-use / VNC).

`packaging/live/config/{bootstrap,binary}` are gitignored live-build outputs. Two tests in `tests/test_live_image.py` fail until `lb config` has been run inside `./scripts/build-iso.sh`. That is expected on a fresh checkout.

Nested Docker requires `fuse-overlayfs` in `/etc/docker/daemon.json`; `/dev/kvm` is present. `./scripts/build-iso.sh` and QEMU run natively. Use `sudo docker` unless already in the `docker` group. `gcloud`/`aws` are installed but need existing secrets for login; tear down disposable VMs.

## Safety boundaries

- Erasure = the `nwipe` binary only. No ATA/NVMe sanitize engine, no custom overwrite loop.
- No password reset, SAM edits, BitLocker extraction, Secure Boot circumvention, or in-OS wipe of the running Windows disk.
- Boot USB must never be selectable. If it cannot be identified, list no disks.
- Confirm token + 5s delay + owner checkbox. No auto-start wipe on boot.
- Logs under `/tmp/beamo-wipe/`, never the target disk.
- `--autonuke` is allowed only with exactly one positional `/dev/…` target and `--exclude=` the boot device. Never `--force`.
- No Apple Silicon / Chromebook / “certified DoD” / “plug and play” claims. See `docs/claims.md`.

Any change to disk selection or nwipe flags is a `safety:` commit and needs a test.

**Three-mode laws (Ref 184, decided 2026-12-04, `docs/decisions/refs-184-198-decisions.md`).** These apply
as each mode is built. Until a mode exists, the rules above are the whole law for it.

- L3: never erase, partition, format or install onto the boot USB, and never offer it as a target. Beamo Wipe may
  write files only inside its own reserved state and OS-cache file systems (partitions 2 and 3 of the identified
  boot disk on a full-layout stick, Ref 185). It never changes the USB's partition table or partition 1 at runtime.
  One narrow exception (D185-4): when partition 2 or 3 fails its check, and only after a clear prompt, Beamo Wipe
  may re-create the ext4 file system inside that one partition. Nothing else on the stick is ever formatted.
- L4: while boot identity is uncertain there is no erase target, no install target and no backup destination.
- L6: one review screen lists every disk to be erased (model, size, last four of the serial). The owner box, the
  exact token, the five-second countdown and **Erase now** cover that exact set; any change to it cancels the
  authorization. Multi-disk erases run one nwipe process at a time.
- L7: rediscover before every destructive write, including every installer write.
- L11/D11: install only after a verified erase method in the same journey, and after a restart only with
  rediscovery and a fresh **Install now**. Never after a failed or stopped erase, and never after `zero`.
- N1: the replacement OS is verified against the release-embedded catalog before the final authorization screen.
- N2: a backup destination is protected like the boot USB for the whole session.
- N3: saved state is untrusted: integrity-checked, bound to this computer and disks, expiring, discarded on doubt.
  A journal, plan or profile never authorizes anything.
- N4: answer files and first-boot scripts are generated in memory, hold no secrets, and are written only to the
  installed disk during the install step.
- N5: no update, catalog change or download during final authorization, erase, outcome gate or install.
- Network only in Erase and install, off until Connect; no inbound services, telemetry or accounts.

## Layout

- `src/beamo_wipe/` — wizard, discover, safety, nwipe_runner
- `src/beamo_wipe/usb_layout.py` (read-only) and `usb_areas.py` — the boot
  stick's reserved areas (Ref 185). `usb_areas.py` is the only code that
  writes to the boot USB, inside partitions 2 and 3 only (L3, D185-4).
- `./preview` — local Tk / `--web` gallery (not shipped as a wipe tool)
- `helper/index.html` — boot-menu helper (does not wipe)
- `packaging/live/` — live-build config, Dockerized by `scripts/build-iso.sh`
- `docs/claims.md` — Amazon copy
- `docs/ADVANCED.md` — pinned nwipe flags

<!-- BEGIN BEAMO UNFINISHED WORK -->
## Unfinished work

- Read the project's unfinished work record at task start. Use its existing
  canonical backlog, or `.ai/memory/unfinished-work.md` if none exists; link
  the record from `.ai/memory/MEMORY.md` when creating it. Chat is not storage.
- Always save every incomplete requested item, deferred issue, blocked check
  and pending merge/release step as they arise and before ending, pausing,
  handing off or changing tasks. Checkpoint after meaningful progress.
- Each item needs an ID/status, remaining acceptance criteria, exact next
  action, blockers/required approval, date/author, repo/branch/commit/worktree
  and relevant files or links. Separate completed checks and their evidence
  from failed, skipped and unrun checks; distinguish local, pushed and deployed
  state. Preserve partial source work without staging another agent's changes.
- Resume from the record, recheck current source and evidence, and update or
  mark items done only when their acceptance criteria pass. Record reasons for
  canceled/superseded items. Preserve useful history and others' entries; reread
  before editing and append separate items when concurrent work would overwrite
  them.
- Never store credentials or raw personal/customer records. Notes do not grant
  approval or prove deployment. If project writing is blocked, save a durable
  workspace handoff with the exact project/ref, record the blocker, and report
  its location before stopping; do not silently lose unfinished work.
<!-- END BEAMO UNFINISHED WORK -->

## Greptile review rules

### Review before merge
1. Read every Greptile summary and inline comment for the PR, including earlier review rounds.
2. Fix each valid finding in the affected source. Reply to each disputed finding on the PR with evidence; never silently discard a finding.
3. Batch related fixes into one push where practical, then inspect the review for the final head. Repeat as needed and account for every finding.
4. Do not merge with unaddressed findings, failed required checks, or unresolved safety or release gates.

### When automated review is unavailable
- A missing first review or stopped review is not proof of exhausted credits. Check available installation permissions, repository settings, review triggers, service status and quota evidence; record the confirmed cause or say it remains unknown.
- Preserve and address all earlier findings. If automated review cannot complete, require an explicit independent review of the final diff against current main, with reviewer identity, exact head SHA, scope, evidence, findings and remaining limits recorded on the PR. If that review or a required check is unavailable, keep the PR blocked.

### Cost and reporting
- Do not assert numerical credit allowances, reset dates or account billing settings without current evidence. Do not enable paid overflow, buy credits or expand access to obtain a review.
- Avoid redundant review requests and duplicate PRs. Batch pushes without reducing verification.
- Report Greptile findings received, fixed and disputed with reasons, plus review availability, final head, checks performed and outstanding blockers.
- Preserve repository specific instructions, mirrored guides, formatting rules, production freezes and authorization boundaries. Review approval does not authorize deployment, live trading, sending messages or other external effects.
