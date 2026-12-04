# Unfinished work

## BW-GO-2026-6859-LAUNCHER-20261112 — DONE: MERGED AS aecf8456; SIGNED 0.2.14 PUBLISHED 2026-11-12 (all acceptance lines verified 2026-11-14; desktop-build.json read directly from the published ISO 14:46Z)

- 2026-11-14 ~14:46Z DIRECT READ (Claude, WIN, 8:27 AM CST pass; no disk
  space used beyond the 433-byte file, nothing deleted, no CI): read
  desktop-build.json from the published v0.2.14 ISO asset
  (github.com/BeamoTech/beamo-wipe/releases/download/v0.2.14/beamo-wipe-0.2.14-amd64.iso)
  by HTTP Range requests: ISO9660 PVD sector 16, volume BEAMO_WIPE, root
  dir LBA 35, entry desktop-build.json (DESKTOP_BUILD.JSON;1) LBA 6291,
  433 bytes, sha256 5ebd5bc1...c61e43f. Contents: "go": "go1.26.11",
  version 0.2.14, source_commit aecf84569b27..., source_dirty false,
  source_sha256 bf7ac437...463663, Linux launcher d1ace5f7...2467f, exe
  43e0c19c...c9239. Then streamed the whole ISO through SHA-256 in memory
  (846200832 bytes): b3851439...82c2564 = the published
  beamo-wipe-0.2.14-amd64.iso.sha256 sidecar, and the same 433-byte extent
  taken from that stream matched the ranged bytes (True). Acceptance line
  "the release's desktop-build.json says go1.26.11" now VERIFIED DIRECTLY.
  Script: scratchpad iso_range_read.py; copy at
  scratchpad\iso0214-read\desktop-build.json (session scratch, not durable).
  Not read: the .img.gz (gzip, not range-readable); same staging source.

- 2026-11-14 ~03:30Z verify sweep (Claude, from gh/git on this host; the
  heading above said "PR OPEN" on this worktree and on origin/main):
  PR #101 MERGED 2026-11-12T14:59:20Z by jallieson as aecf8456 (head
  3cd70a0c); PR ci.yml 43233742236 SUCCESS, CodeQL 43233730684 SUCCESS;
  independent reviews of first and final diff posted on the PR
  (12:12Z, 13:52Z) plus the 43215418988 cause/fix note; main push ci.yml
  43242919979 SUCCESS (16:28:53Z), CodeQL 43242918626 SUCCESS. Tag
  v0.2.14 (annotated f7211d6a) now -> aecf8456. release.yml run
  43259400038 (workflow_dispatch by jallieson, sha aecf8456) SUCCESS
  18:05:39Z; release "Beamo Wipe 0.2.14" Latest, published
  2026-11-12T18:05:27Z by github-actions, not draft; assets include
  manifest.json.sig and release-downloads.json.sig. BUILD-RECEIPT.json
  and manifest source_commit = aecf8456. Launcher gate receipt (from
  verification-evidence.tar.gz, sha256 f75882e1... matches
  RELEASE_COMPLETE.txt) run 43259400038, source aecf8456, 1 passed.
  "desktop-build.json says go1.26.11": INDIRECT only - at aecf8456
  scripts/build_desktop.py refuses to build unless `go version` reports
  GO_VERSION "go1.26.11" (line 563) and writes "go": GO_VERSION into
  desktop-build.json (line 780); fetch-ci-go.sh pins go1.26.11 with a
  checksum; no go1.26.8 left in scripts/desktop go.mod/.github. Reading
  the built desktop-build.json needs the 0.85-0.96 GB ISO/IMG (not
  downloaded: C: ~11 GB free). Earlier cancelled release run 43157568393
  (34c3ab30) matches line 9 below.

- Date/author: 2026-11-12 / Claude, beamo-wipe-usb BWU-001 thread. Branch `fix/launcher-go1.26.11-20261112` from main
  `7681c53`, worktree `C:\Users\USERNAME\beamo-wipe-usb-work\20261109-bwu001\beamo-wipe-go1.26.11`.
- Why: GO-2026-6859 / CVE-2026-97054 (net/http HTTP/1 server crash, MaxBytesReader header race) affects every Go
  before 1.26.11. The desktop launcher (`desktop/main.go`) serves HTTP with `http.MaxBytesReader` and was built with
  go1.26.8. Signed-release run 43157568393 (tag `v0.2.14` on `34c3ab3`) was cancelled before publish for this reason;
  nothing was published. Owner approvals (Jack, 2026-11-12): publish signed 0.2.14; USB Easy Use companion rebuilt on
  go1.26.11 (manifest `b7cb4f7f…bbe922`) approved.
- Change: every current go1.26.8 pin -> go1.26.11 (`scripts/build_desktop.py`, `scripts/fetch-ci-go.sh` URL and
  go.dev SHA-256 `9849f4e0…c710ec`, `desktop/go.mod`, ci.yml Windows setup-go and check, THIRD_PARTY.md, docs/ci.md,
  docs/development.md, test fixtures). Historical evidence/audit files keep their recorded go1.26.8. Go LICENSE and
  PATENTS are byte-identical in go1.26.11, so `desktop/GO-*.txt` are unchanged.
- Local (Windows, go1.26.11 from go.dev, `go.exe` c0ea949d…a6af): `go vet ./...` 0, `go test -count=1 ./...` ok,
  govulncheck v1.7.0 "No vulnerabilities found". Touched Python tests on Windows: 92 passed, 3 skipped, 24 failed,
  48 errors — the identical failure set on unchanged main `7681c53` (POSIX-only `fcntl` and Windows file-handle
  paths). Linux pytest, race, fuzz, launcher build, ISO and QEMU are NOT run locally; the hosted `CI gate` covers them.
- Acceptance: hosted `CI gate` green on the PR head; independent review recorded on the PR (Greptile unavailable);
  merge; main push ci.yml green; `v0.2.14` re-tagged on that main commit; release.yml re-dispatched and published
  signed; the release's `desktop-build.json` says `go1.26.11`.
- PR #101. First head `3477dac`: CI run 43215418988 failed only `ruff format --check` on
  developer_tests/test_dev.py (the longer version string pushed one line past the limit); all
  other phases passed (15888 passed, 16 skipped; negative, preview, launchers). Fixed with ruff
  0.9.2 format; CI lint block and `mypy --platform linux` pass locally (shellcheck not local).
- Tag note: `v0.2.14` is an existing pushed, unreleased annotated tag (`daa2fd2` -> `34c3ab3`);
  publishing 0.2.14 moves it again (owner-approved). Post the move in the coordination note first.
- Next action: CI gate green on the new head; independent review of the final diff; merge;
  re-tag and dispatch. Blockers: CI and review.

## BW-UEU340-DUPLICATES-20261108 — HANDOFF (owner decision recorded; no builder code changed)

- Date/author: 2026-11-08 / Claude, for USB Easy Use task UEU-340 ("Remove the duplicates: two apps on the Wipe USB, and two driver tools on the combo USB", owner-tagged). Branch `claude/ueu-340-duplicates-handoff`, base main `9764d93`, sparse worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-ueu340-20261108` (only `.ai/memory/`). Local only; not pushed.
- Owner decision (Jack, 2026-11-08): on the Wipe USB that also carries USB Easy Use, keep USB Easy Use's apps (`USB Easy Use (Windows app).exe`, `USB Easy Use (Linux app)`) and its start page `START HERE - USB Easy Use.html`; drop Beamo Wipe's own `Start Beamo Wipe.exe`, `Start Beamo Wipe Linux` and `START-HERE.html` from that USB. Hand off without code.
- Today: `scripts/build_desktop.py` (`LAUNCHERS`) builds both Wipe launchers; `scripts/build-usb-image.sh` requires "exactly both desktop launchers" in the USB manifest and reads them back; `helper/index.html` is copied to the data partition as `START-HERE.html`. USB Easy Use is added to the Wipe USB root with its own copy tool (usb-easy-use `docs/integration.md`, row "Beamo Wipe writable USB image", now updated to this decision).
- Check before removing: `START-HERE.html` and the Wipe launcher help hold things USB Easy Use does not (separate Windows 10/11 Recovery Environment steps, kiosk recovery, the Intel Mac Option key, the beamosupport.com card and code); the printed card says "open START-HERE.html". Whether any of that moves to USB Easy Use, and the card wording, are not decided here.
- Acceptance: a manufactured Wipe USB that carries USB Easy Use has one Windows app, one Linux app and one start page (USB Easy Use's); builder manifest/readback checks and tests updated; the USB still starts Beamo Wipe; evidence retained.
- Exact next action: in a reviewed beamo-wipe task, remove the two launchers and `START-HERE.html` from the Wipe USB build that carries USB Easy Use and update its checks/tests/docs. Blockers: owner scheduling; that task's own gates. No physical write, push or release here.

## BW-SECURITY-PR93-G1 - FIXED IN SOURCE / FINAL-HEAD REVIEW AND CI PENDING

2026-10-27 UTC / Codex; BeamoTech/beamo-wipe,
fix/security-audit-handoff-20261027, isolated 20261027-main-handoff checkout.
Greptile's first review at7f2f2a4 scored4/5 and raised one valid P2:
handoff close errors skip later handles and mask primary failures. No finding
was disputed. The corrected ownership/cleanup and member-write paths are in
scripts/handoff_ci_outputs.py; portable regressions are in
developer_tests/test_ci_handoff_cleanup.py. Original192-case matrix:
148 failures /44 controls; corrected240-case matrix:240 passes, no skips.
Canonical follow-up: docs/evidence/security-main-handoff-20261027/greptile-r1.json.
Next: verify the pushed correction, read the final-head review and all required
CI results, and merge only after current protections and safety gates pass.
First-head native Windows CI passed; Linux was still running when read.
That result does not qualify the corrected head. No release or physical action.

## BW-SECURITY-MAIN-HANDOFF-20261027 - CHECKPOINT / MERGE PENDING

Date/author: 2026-10-27 UTC / Codex. Canonical current status and exact next
actions: [security review handoff](../../docs/security-review-handoff.md).
Repo BeamoTech/beamo-wipe; integration branch
fix/security-audit-handoff-20261027, base
58c677f7316b5e2fc0cbb3ee4b502681c80338c1; isolated checkout
C:/Users/USERNAME/beamo-release-work/20261027-main-handoff. This new checkpoint
preserves the R1-R16 source fixes and the newer security regressions. Original
worktrees/indices and the historical records below remain intact.

Latest owner authorization requests a resumable commit/push toward main.
Acceptance remains pending: exact-final-head Greptile/independent review,
required CI gate, actual full Linux/GTK/Orca/shell/native/image/KVM checks and
exact main-push evidence. Do not bypass branch protection or publish a release.
Next: inspect the pushed branch/PR, retain all findings and actual check
results, resolve failures, merge only through the protected path when ready.
Source binding and credential-free evidence are committed under
docs/evidence/security-main-handoff-20261027. Local static checks and portable
Windows developer tests passed (473 passed / 4 platform skips); 41 security
test-body model cases passed after a journal-fixture integration correction.
These are not Linux/native/image acceptance. Original failed replay retained.

Hostinger access/isolation/capacity/KVM admission is still BLOCKED; do not retry
authentication without owner-confirmed authorization. No physical device,
Windows-session, firmware or host security changes are authorized. Task119
remains NOT TESTED/BLOCKED under its original physical-session prerequisites.
No release, artifact signing/publication or historical release mutation.


## BW-COMPREHENSIVE-REPASS-20261026-R16

The available R16 source/model review is finished (2026-10-26T18:25:23.518965+00:00). No new actionable defect was established. Full Linux, native, artifact and physical acceptance remains incomplete or blocked.

The three independent reviews and parent validation are complete. Safety covered24 final model cases, lifecycle26 and build35. Parent checks verified269,447 and72 AST binding records respectively, two exact ISO heredocs, all67 reviewer packet files and retained original failures. These are bounded source/model observations, not native tests or proof of all branches. No production or test edits were made in R16.

Root checked three exact-source compatibility-export controls: the current path, an explicit unsafe unlink mutation and ordinary export. All matched their oracles. The current path has no final-name rollback; its inactive unlink hook alone is not a new coverage defect because the unchanged test rejects the unsafe mutation. Other active publication callbacks were inspected. No new source correction is requested.

All939 functional inputs match sealed R15 and R16 entry identity 0a099f5f59c78a1fb9937c29ef792dfd81b6b3ade89ceef693c87661e5faaccc. Owned checkout C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus pre-existing dirty work. Peer/Lab refs and status and guide bytes remain unchanged. Nothing was staged, committed, pushed or published. Earlier signed/released bytes were not changed. All236 R15 raw records, its canonical records and historical backlog bytes were read back and preserved.

Lab doctor, sync, plan, report and four verifiers passed at preparation/integrity level. Report UTF8/CSP/offline checks and all five isolated-renderer filters passed. Only4000 of9561 report CSS pixels were visually captured; this is not full/native visual acceptance. Earlier collaborative-browser error remains retained: Preview automation evaluate timed out after15000ms. Historical syntax/lint/type evidence is retained only for unchanged target/configuration bytes and checked tool executable pins; no new R16 static or runtime gate was run. Prior untyped-body notes and the build review's unavailable App Execution Alias executable hash remain explicit.

Every original reviewer setup/adapter failure and parent validator bookkeeping failure is retained with its corrected check. Lifecycle corrected only None-fromlist handling, typing.cast and output labels, preserving all26 case functions/assertions/oracles. Build preserved every assertion while correcting fake import timing. Parent guide-path, wrapped-error and pending-exit schema assumptions were corrected without changing a product oracle or replaying product cases. Source no-objection does not relabel those failures as original passes.

Remaining acceptance requires controlled main/Orca containment and the original ten finite selftests, plus applicable actual full/Linux/native/platform/shell/artifact/ISO/QEMU/required hosted gates on separately authorized isolated resources. Entry disk7541608448bytes was below the unchanged8GiB floor; the1GiB available-RAM floor also remains unchanged. No host cleanup, lower threshold, WSL/admission retry, installation, guest/container/mount or hosted spend was used to remove blockers. Capacity-change causes are not inferred.

Task119 remains NOT TESTED/BLOCKED. It requires an explicit new owner physical session, dedicated spare machine, valuable disks disconnected, authenticated cold media reconnect/readback, independent firmware/live recovery and evidence access, and complete actual firmware trust/revocation/SBAT/enforcement evidence. A successful boot alone is insufficient. Preserve the running Windows session, security, network and every connected physical disk/USB.

R11-C1, initial-reader, optional callback, terminal-leaf and arbitrary-opcode/native close/signal hypotheses retain their prior unproved qualifications. Accepted conservative recovery/export refusal outside retained windows and the withdrawn unrelated-controller NVMe hypothesis remain unchanged. Evidence is retained in C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r16; reviews.json and verification.json beside this report give the review identities and limits. Available source work is complete; release and physical qualification are not.

Earlier records (historical bytes preserved):

# Unfinished work

## BW-COMPREHENSIVE-REPASS-20261026-R15

The available R15 source review is finished (2026-10-26T17:53:12.889997+00:00). Full Linux, native, artifact and physical acceptance remains incomplete or blocked.

The review found and corrected one pre-existing P3 coverage defect. A QEMU directory-replacement test patched Path.iterdir even though the reader uses os.listdir(fd), so its intended race never ran. The test now swaps the directory at the active descriptor boundary and asserts that exactly one swap occurred. It preserves the original private-file digest assertion and cleanup. A suppressed trigger or an earlier refusal can no longer make the test pass without exercising the race. The causal model changed from three failures plus one passing control to four passes. No unsafe production read was demonstrated.

R15 changes only tests/test_ci_qemu_directory_race_pass31.py. Production code is unchanged. All three broad independent reviews and the fresh correction review are complete, with their source bindings, original failures, actual exits, manifests and evidence bytes independently validated by the parent. R14's production cleanup correction received bounded source/model no-objection. These conclusions do not qualify native filesystem races or a release.

The owned checkout is C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus pre-existing dirty work. Final source identity for 939 functional inputs: 0a099f5f59c78a1fb9937c29ef792dfd81b6b3ade89ceef693c87661e5faaccc. Nothing is staged, committed or pushed.

The local checks passed 40 application/session cases, 42 GUI input/overlay cases and 26 full launcher-JavaScript cases with fake server/restart transport. The corrected race test passed four causal model controls. Syntax checks covered 750 Python files before the test-only change and the final edited test afterward. Focused Ruff passed. Earlier mypy results for 52 unchanged source files, with unchanged configuration and tool bytes, were reused; their untyped-body notes remain explicit. None of these is a native test count.

Lab doctor, sync, plan, report and four integrity verifiers passed at preparation level. The report's offline parser/CSP and isolated renderer checks passed. The collaborative-browser timeout and inactive controls, fixture-token omission, recorder truncation and parent schema/order assumptions remain retained with their corrected checks. Replays add no new cases. Earlier packets, released artifacts and historical backlog bytes were preserved.

Remaining acceptance requires the original controlled main/Orca containment and ten finite selftests, and the applicable actual full/Linux/native/platform/shell/artifact/ISO/QEMU/hosted gates on separately authorized isolated resources. Entry disk and available RAM were below the unchanged 8 GiB/1 GiB admission floors. No host cleanup, reduced threshold, WSL retry, installation, guest, mount or hosted spend was used to remove those blockers.

Task119 remains NOT TESTED/BLOCKED. It still requires an explicit owner physical session, spare machine, valuable disks disconnected, authenticated cold media reconnect/readback, independent firmware/live recovery and evidence access, and actual trust/revocation/SBAT/enforcement evidence. A successful boot alone is insufficient. Preserve the running Windows session, security, network and all physical disks/USBs.

Evidence is retained in C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r15; see reviews.json and verification.json beside this report. R11-C1 and the initial-reader, optional callback, terminal-leaf and arbitrary-opcode/native-release candidates retain their prior unproved qualifications. Source review is complete; release and physical qualification are not.

Earlier records (historical bytes preserved):

# Unfinished work

## BW-COMPREHENSIVE-REPASS-20261026-R14

Available local R14 pass FINISHED, root,2026-10-26T16:26:15.863576+00:00. Conditional P3 R14-QEMU-MEMBER-CLEANUP locally corrected; candidate source/model validation passed. Independent source approval and full/Linux/native/platform/artifact/physical acceptance remain INCOMPLETE/BLOCKED.
Owned C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branchcodex/wipe-audit-20261024, base9764d93ac21273aa79ae4618629b0a30e3eda271+pre-existing dirty work. Final939 functional inputs:
b4458b5c06099ca927a11b06b5f0b9509b350b8031a721fe97ba05f2950088e0.
Exactly3 R14 changes: src/beamo_wipe/ci_evidence.py, tests/test_qemu_member_cleanup.py, tests/test_ci_qemu_directory_race_pass31.py. Local/unstaged/uncommitted/unpushed.

Finding: QEMU member stream cleanup can replace a primary read/cancellation; post-open line interruption can leave a fake member FD. Conditional source/model P3 only: native close/read fault co-occurrence, FD release and signal timing remain unqualified; no false gate pass or unsafe wipe shown. Correction reuses protected double-read hash/cleanup and returns the authenticated opened metadata for final directory checks. Hardlink/non-regular diagnostic preserved. A->B->A inode-rebinding refusal tested. Existing hash checks/cleanup, all other production declarations and QEMU outer directory/name checks preserved. Fixture digest()/uid/nlink additions preserve every original assertion and emulate actual stat/hash interfaces.

Validation at final source:19 new regressions pass (original14 failures/5controls);4 causal probes match after original3counterexamples;3 legacy fixture contracts pass after frozen3counterexamples. Replays add zero cases. Eight unchanged reader groups pass,485ownership checks; actual parser->outcome13 and audio ticket18 cases pass. All fake/selected source only, no product modules/process/thread/native/device execution. Focused Ruff0, mypy52 Linux3.11 stubs0,3 changed-file syntax checks0. Existing untyped-body notes retained. Full Linux pytest and native shell/filesystem/race acceptance remain pending.

All3 independent reviews FAILED before review: HTTP429 Too Many Requests; zero independent findings/cases/approval. No blind retry/provider switch; correction review NOT RUN/PENDING due availability. Original red tests, adapter failures, missing import alias, report evaluate timeout, validator failure, corrected unchanged-oracle replays and exact actual exits retained. Initial green/source identities are superseded, not relabeled final. Root final snapshot/source/AST/oracle validation0.

Lab doctor/sync/plan/report PASS/preparation only, all4 receipt verifiers0; new report offline UTF8/CSP/parser and5 DOM filters checked. Initial evaluate timeout retained; focused read confirmed new report then short interaction succeeded. No screenshot/native visual acceptance. Prior R13 packets/canonical audits unchanged; historical backlog is preserved in full. See canonical README/reviews/verification and rawC:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r14.

Remaining criteria/next actions: obtain independent review of this exact939-input candidate when provider availability allows; run actual required full/Linux/main/Orca/native/platform/shell/artifact/ISO/QEMU/final hosted gates only on separately authorized isolated resources. Unchanged8GiB disk/1GiB RAM floors: entry disk1232388096bytes below floor; capacity-loss cause unknown. No WSL/admission retry/cleanup/floor reduction. Controlled main/Orca containment and original10 finite selftests unqualified. Source work is not release approval.
Task119 NOT TESTED/BLOCKED until explicit owner physical-session update/sparePC/valuable disks disconnected/authenticated cold reconnect-readback/independent firmware-live recovery and actual trust/revocation/SBAT/enforcement. Successful boot insufficient. Preserve Windows remote session/network/security/allUSB. No stage/commit/push/release/CI-spend/install/guest/container/mount/engine/device/USB/power/firmware actions. R11-C1/optional callback/terminal-leaf/native opcode candidates keep their unproved limits.

Earlier records (historical bytes preserved):

# Unfinished work

## BW-COMPREHENSIVE-REPASS-20261026-R13

Available R13 source audit FINISHED, 2026-10-26T14:40:19.767406+00:00. No new actionable product defect established; no production/test edits.
Overall independent coverage remains INCOMPLETE. Independent safety review FAILED HTTP429 before review; root coverage does not replace it. Required full/Linux/native/platform/artifact/physical acceptance remains BLOCKED/INCOMPLETE. Task119 NOT TESTED/BLOCKED.

Owned worktree C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus pre-existing dirty work. All938 functional inputs unchanged from entry and sealed R12:
f9383493f8bcc6002a7f1d95534ffac1ae7a968cfb1b78081829c8e23fae686e.

Root:60/60 distinct bounded selected-AST/fake cases match (25 refresh/UI,35 authorization -> rediscovery -> argv);71 binding records/69 unique bindings. Live/block/rdev/size/log/transport/metadata and lexical aliases are fake. No actual engine, discovery producer, kernel race, thread, native GUI or device qualification.
Build independent review:13 resolved snapshots,57 bindings,18 inputs plus one static supplemental input; original diagnostic oracle failure exit1 retained. Corrected comparison performs no product replay.
Recovery independent review:14 resolved snapshots plus5 static notes,244 binding records/135 unique bindings,12 inputs. Initial setup1 and adapter1 retained;3 original unchanged-oracle cases replayed0, zero additional cases. Root independently validated both complete drivers/fakes/oracles/snapshots/source/exits and every packet byte, exit0.
Safety delegate failed before review: exceeded retry limit, last status429 Too Many Requests. No blind retry or provider switch. This is a missing review, never a no-objection or pass.

R12 payloads271/3347567bytes and canonical/post receipts fully reread unchanged. Historical R12 source17/Ruff4/types52/syntax749 remain exact-source historical evidence, not new R13 executions. Interpreter/Ruff pins checked earlier; entire current tool-package environment not recensused. No duplicate unchanged gate run.
Lab doctor/sync/plan/report preparation PASS and integrity VALID, actual exits0. Offline report UTF-8/CSP/parser check0 and5 browser filters match, no external resource entries. Screenshot timeout retained; visual verification INCOMPLETE. Lab integrity/planning cannot qualify a product or candidate.

Closing validator v1 failed exit1 while incorrectly comparing the historical R12 backlog hash with the current R13 prefix. V2 verifies the exact preserved preR13 backlog against the old hash and confirms the current backlog retains those full bytes. Original driver/failure remain intact; no product/gate change. Root read-only recovery receipt lookup failed exit1 because commands.json does not exist; separate actual attempt/replay/seal/post/closure receipts were then read. All original failures/truncated-display limits retained; complete raw objects/source bytes, rather than truncated displays, support validation. Current source/peer/Lab refs/status/guides reconciled. No staging, commits, pushes, PR, release, CI/spend, installs or host/device actions.

Remaining criteria and exact next actions: fresh independent safety review when provider availability permits, without blind retry; exact-final required full/Linux/main/Orca/native/platform/shell/artifact/ISO/QEMU gates on separately authorized isolated resources. Unchanged8GiB disk/1GiB RAM floors: entry disk1290539008bytes below floor; capacity-loss cause unknown. No WSL/admission retry, cleanup or floor reduction. Controlled main/Orca containment and all original10 finite selftests remain unqualified. Preserve the running Windows session, network/security settings and every physical USB/disk.
Task119 requires explicit owner physical-session update, spare machine, valuable disks disconnected, authenticated cold media reconnect/readback, independent firmware/live recovery/evidence route and full actual trust/revocation/SBAT/enforcement evidence. Boot alone insufficient. R11-C1 and prior optional callback/terminal-leaf/native-opcode candidates retain their unproved reachability limits.

Canonical docs/evidence/bug-audit-20261026-pass13/README.md, reviews.json, verification.json.
Raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r13; evidence-seal.json and postseal-verification.json bind final bytes. This available-source closure is not release qualification.

Earlier records (historical bytes preserved):

# Unfinished work

## BW-COMPREHENSIVE-REPASS-20261026-R12-RESUME1

Available source audit FINISHED. Root,2026-10-26T13:33:57.134928+00:00.
Full/Linux/native/platform/artifact/physical acceptance remains BLOCKED/INCOMPLETE.
Read docs/evidence/bug-audit-20261026-pass12-resume1/README.md,verification.json,
reviews.json and raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r12-resume1.
Owned C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2,branchcodex/wipe-audit-20261024,base9764d93ac21273aa79ae4618629b0a30e3eda271+dirty.
Final938 inputs:f9383493f8bcc6002a7f1d95534ffac1ae7a968cfb1b78081829c8e23fae686e. Exactly4functional changes listed in final-reconciliation.json;
P3 R12-JOURNAL-CLEANUP corrected at source/model level, native occurrence unknown.
R3 report/lifecycle/build and R4/R5 correction reviews complete,parent-validated.
Final17portable groups0failures/errors/skips;Ruff4checks0,mypy52files0,syntax749.
Existing assertions preserved; all original provider/harness/candidate/type/receipt
failures retained. All evidence bytes/source/oracles reconciled. No staging,
commit,push,PR,release,CI/spend,host/device/security/network/firmware actions.
Original sealed R12 checkpoint and historical backlog bytes preserved.

Remaining acceptance: unchanged8GiB disk/1GiB RAM floors; entry disk1133289472bytes,
capacity-loss cause unknown. No WSL/admission retry/cleanup/floor reduction/guest.
Main/Orca containment+ten finite selftests unqualified; authorized isolated worker
and exact-final full/Linux/native/platform/shell/artifact/ISO/QEMU/hosted gates
still required. Next action on separate authorized resources only; no host remedy.
Task119 NOT TESTED/BLOCKED until explicit new owner physical session,sparePC,
valuable disks disconnected,authenticated cold reconnect/readback,independent
recovery/evidence and complete trust/revocation/SBAT/enforcement. Boot insufficient.
R11-C1 remains unproved synthetic; optional sound callback and terminal log leaf/
arbitrary opcode native timing remain unqualified/outside correction. See canonical
remaining criteria and original evidence before any future disposition.
Peer and Lab refs/status/guides unchanged. Lab4preparation VALID, report offline/
UTF8/DOM checked,visual NOT QUALIFIED(timeout15000ms;prior fallback unavailable).
No source-audit review or correction work remains; release/full qualification
must not be relabeled pass. Preserve Windows/session/network/security/allUSB.

## BW-COMPREHENSIVE-REPASS-20261026-R12

INCOMPLETE. Available local work FINISHED; fresh independent review BLOCKED.
Root,2026-10-26 UTC. Owned C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2,
branchcodex/wipe-audit-20261024,base9764d93ac21273aa79ae4618629b0a30e3eda271 plus pre-existing dirty.
Source936 unchanged:682501409de92473b4cdb44505358a4dda83a24514b75bb4fd0eec5b7e8d77f7. No production/test edits.
Read canonical pass12 README.md/verification.json/reviews.json and raw
C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r12. Root43 distinct finite AST/fake cases match,
41bindings;3extra static inputs/10bindings. No new confirmed defect. Root is not
independent review. Original harness failures retained:exits1/1/0,37+6 final cases,
not49new cases. R10 exact-source portable13+29/Ruff4/types52/syntax747 reused,
not rerun. R11 seal160members/2708918bytes fully reread; history retained.

R12-FRESH-REVIEW BLOCKED:three429 rate-limit task failures; one alternate-provider
session-open failure;zero fresh successful reviews,no pending children. No more
retry/account/tool/security changes this pass. Next only when provider state
changes:resume R12,recheck source,send fresh bounded three-scope reviews with
original briefs/prior failures; parent independently validates and handles proved
findings,necessary gates and exact final source/evidence reconciliation. This
criterion remains pending; do not call R12 comprehensive review complete or start
a duplicate pass. No owner approval is missing for ordinary review; external
provider availability blocks it. See provider-failure-checkpoint.json and briefs.

Lab4preparation exit0/verifiedVALID; offlineDOM/text checked, visualBLOCKED after
two snapshot timeouts and no fallback browser. No adapter/guest/full test pass.
Full/Linux/native/platform/artifact acceptance remains incomplete. Unchanged8GiB
disk/1GiB RAM floors; checkpoint disk1136787456bytes.
Full main/Orca containment andten finite selftests remain unqualified. No WSL/
admission retry/cleanup/floor reduction/guest. C1 remains unproved per R11.
Physical119 NOT TESTED/BLOCKED:explicit new physical session,sparePC,valuable disks
disconnected,authenticated coldreadback,recovery/evidence and full firmware trust/
revocation/SBAT/enforcement required. Boot alone insufficient. No stage/commit/
push/PR/release/CI/spend/hostpower/device/firmware/security/network/service/guest/
mount/realengine or peer operations. HistoricalR11-and-earlier bytes follow intact.

## BW-COMPREHENSIVE-REPASS-20261026-R11

Available source audit FINISHED. Root,2026-10-26 UTC. Required Linux/full/native/
artifact/physical acceptance remains BLOCKED/INCOMPLETE. Read canonical pass11
README.md,verification.json,reviews.json and raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r11.
Owned codex/wipe-audit-20261024,base9764d93ac21273aa79ae4618629b0a30e3eda271 plus existing dirty.
No production/test changes this pass. Source936 unchanged from R10:
682501409de92473b4cdb44505358a4dda83a24514b75bb4fd0eec5b7e8d77f7.
Four terminal reviews parentvalidated:launcher30,completion43cases/87observations,
safety24distinctcases/22matchingcontrols/2syntheticmismatches,focused C1 disposition.
Safety probe exits1/1 remain failures; zero new focused product probes. Root39
finite fake observations plus6fresh path fixtures; failed harness attempt retained.
R10 portable13+29/Ruff4/types52/syntax747 reused at exact unchanged source/tool
bytes, not rerun. Lab4validpreparation; reportDOM/text checked; visualBLOCKED.

R11-SAFETY-C1 status UNPROVED SYNTHETIC CANDIDATE. No production-reachable unsafe
wipe, universal malformed-input contract breach or required fix established.
Literal cross-owner crypt/partition PATH plus unlisted read-only peer reaches
fake launch only. Parent and primary producer inspection support disposition(b).
Remaining criteria:authentic same-device kernel association, exact built package/
kernel binding and complete reachable producer/race trace. Next action only on a
separately authorized isolated worker: qualify actual producer/topology against
saved case and coherent aliases/mounted controls, then decide narrow hardening.
Do not promote fake Popen to real erasure or patch merely to satisfy an impossible
synthetic oracle. See path-parent-validation.json and path-disposition-review.
Optional sound duplicate-destroy callback remains unproved without shipped GTK
reachability; preserve optional-static-review.json, no code change requested.

Remaining full acceptance:separately authorized capacity/worker admission,
controlled full main/Orca containment andten finite selftests, then exact-final
Linux/full/native/platform/artifact/public ISO/QEMU/hosted gates as authorized.
Disk closure1499353088bytes; unchanged8GiB disk/1GiB
RAM floors. No WSL/admission retry/cleanup/floor reduction/guest occurred.
Physical119 NOT TESTED/BLOCKED:explicit new physical session,sparePC,valuable
disks disconnected,authenticated coldreadback,recovery/evidence and full firmware
trust/revocation/SBAT/enforcement. Boot alone insufficient. No stage/commit/push/
PR/release/CI/spend/hostpower/device/firmware/security/network/service/guest/mount/
realengine/peer operations. HistoricalR10-and-earlier bytes follow intact.

## BW-COMPREHENSIVE-REPASS-20261026-R10

Available source audit FINISHED. Required Linux/full/native/artifact/physical
acceptance remains BLOCKED/INCOMPLETE. Read canonical pass10 README.md,
verification.json,reviews.json and raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r10.
Owned branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus existing dirty work.
Two P3 diagnostic/sound cleanup findings corrected; only diagnostics.py,sound.py
and new developer_tests/test_optional_helper_cleanup.py changed.936 inputs:
682501409de92473b4cdb44505358a4dda83a24514b75bb4fd0eec5b7e8d77f7.
Fresh portable13pytest+29subtests/unittest13/Ruff4/types52/syntax747 pass. Four
terminal reviews parentvalidated at bounded fake/source scope: runtime49,
artifact74,truth29,helper114 before/after/controls. No concrete scoped objection.
Original failures19+4errors retained; no release qualification. R9/history intact.
Lab4preparationvalid; offlineDOM/textchecked; visualBLOCKED after screenshot
timeouts and unavailable fallback. No native/product adapter acceptance.
Next: separately authorized capacity/worker admission; complete reviewed full
main/Orca containment and ten finite selftests, then exact-final-source original
Linux/full/native/platform/artifact/public ISO/QEMU/hosted gates as authorized.
Disk observed 1,618,214,912 bytes; unchanged8GiB disk/1GiB
RAM floors. No WSL/admission retry, cleanup/floor reduction or guest occurred.
Physical119 NOT TESTED/BLOCKED: explicit new owner physical session, sparePC,
valuable-disks disconnected, authenticated coldreadback, recovery/evidence and
complete firmware trust/revocation/SBAT/enforcement required. Boot aloneinsufficient.
No stage/commit/push/PR/release/CI/spend/hostpower/device/firmware/security/network/
service/guest/mount/realengine or peer operations. Historical R9 bytes follow intact.

## BW-COMPREHENSIVE-REPASS-20261026-R9

Available source audit FINISHED. Required Linux/full/native/artifact/physical
acceptance remains BLOCKED/INCOMPLETE. Root,2026-10-26 UTC. Read canonical pass9
README.md,verification.json,reviews.json and raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r9.
Owned C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus
pre-existing dirty. Two P3 build_identity cleanup defects corrected; only that
module and new developer_tests/test_build_identity_cleanup.py changed.935 inputs:
4f3ddeaf0f57af82174537992d635c022b8f273e09e65c7ca705d25b2f0da7fc.
Fresh11 portable pytest nodes+21 subtests, Ruff4, types52, syntax746 pass.
All4 reviews terminal and parent-validated at bounded source/fake scope. Original
startup INCOMPLETE/SOURCE DRIFT retained; current21-case/16-node replay and fresh
correction review reconcile changed readers. Old passes retain original scope.
No remaining concrete scoped implementation objection; no release qualification.
Next: separately authorized capacity restoration and worker/peer admission,
complete reviewed full main/Orca containment and ten finite selftests, then
exact-final-source Linux/full/native/platform/artifact and separately authorized
public ISO/QEMU/hosted gates with original assertions and limits. Disk observed
1,548,914,688 bytes; unchanged8GiB floor. No WSL/admission
retry, cleanup or lowered floor occurred. Full/native/module integration unrun.
Physical119 NOT TESTED/BLOCKED pending explicit new physical session, spare PC,
valuable-disk disconnection, verified cold readback, recovery/evidence and complete
firmware trust/revocation/SBAT/enforcement prerequisites. Boot alone insufficient.
Commit/push/merge/release still awaits applicable verification and authorization.
No host power/device/media/firmware/security/network/service/guest/engine/CI/spend/
publication, staging or peer edits. Historical R8-and-earlier bytes follow intact.

## BW-COMPREHENSIVE-REPASS-20261026-R8

Available source re-audit FINISHED; required Linux/full/native/artifact/physical
acceptance BLOCKED/INCOMPLETE. Root, 2026-10-26 UTC. Read canonical pass8 README,
verification.json and reviews.json in docs/evidence/bug-audit-20261026-pass8/.
Owned worktree C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2,
branch codex/wipe-audit-20261024, base 9764d93ac21273aa79ae4618629b0a30e3eda271 plus existing dirty bytes.
Raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261026-r8.
No concrete new actionable product defect established; no product/test edits.
Three fresh bounded reviews terminal and independently validated. Root66 safety
+55 confirmation observations match; fresh745 Python syntax parses. Prior254+37
portable, kiosk2+10, Ruff4 and types52 rebound to identical source/config, NOT
rerun. Current934 identity 25ff560c06cbba0ce405603e71a735af452c13a0afb81f77d23ecdf5a191dc9e.
Next: independently authorized capacity restoration, current peer/worker admission,
finish reviewed full main/Orca containment plus ten finite selftests, then exact-
identity Linux/full/native/platform/artifact/final public ISO/QEMU/hosted gates at
original assertions and limits. Disk1,436,913,664<8GiB;
capacity-loss cause unknown. No WSL/admission retry, cleanup or threshold reduction.
Physical119 NOT TESTED/BLOCKED pending explicit owner physical session, spare PC,
valuable-disk disconnection, verified cold media readback, recovery and complete
firmware trust/revocation/SBAT/enforcement evidence. Boot alone is insufficient.
Commit/push/merge/release still awaits applicable verification and authorization.
No host power/device/media/firmware/security/network/service/guest/real-engine/
CI/spend/publication, staging or peer edits. Historical R7+suffix follows intact.

## BW-COMPREHENSIVE-REPASS-20261025-R7

Available audit finished; required Linux/full/native/artifact/physical acceptance
BLOCKED/INCOMPLETE. Root,2026-10-26 UTC. Owned worktree/branch/base and exact
checks/reviews are in docs/evidence/bug-audit-20261025-pass7/README.md,
verification.json,reviews.json. Raw:C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261025-r7.

- R7-POWER-2 pre-existing P2 live fallback skipped external-engine inspection.
  Full app/store/UI fake chain:6red/28controls; minimal runner-type exemption
  removed, independent correction review no concrete objection. Parent10/10
  current fake cases. New30-case Linux regression remains UNRUN.
- R7-POWER-1 kiosk guard now also requires explicit executable-identity absence;
  scoped correction no objection. Native descriptor/pgrep/kiosk/import evidence
  remains unqualified,11 new shell cases unrun. R7-LIFE-DOC-1 procedure corrected.
- Eight review tasks terminal; packets/source independently checked, every failed/
  superseded adapter and earlier incomplete gate retained at original scope.
- Current934 identity:25ff560c06cbba0ce405603e71a735af452c13a0afb81f77d23ecdf5a191dc9e.
  Overlay:92d62cc727f14153dfcedff626cfdc54ee51f7a0db409ccc8cb9b400dadc8510. Fresh portable254+37subtests,
  kiosk2+10 current-bound, Ruff4, static types52pass. No full/native acceptance.
- Next:restore capacity through separately authorized work, current peer/worker
  admission; complete reviewed full containment+ten selftests and final-identity
  gate chain at original limits. Disk2,150,330,368<8GiB,
  cause unknown; no WSLretry/cleanup/floor reduction. Native/import/shell/platform/
  artifact/final public ISO/QEMU/hosted gates still required before publication.
- Physical119 NOT TESTED/BLOCKED pending explicit owner physical session and all
  original cold-readback/disk-disconnection/recovery/trust/revocation/SBAT checks.
  Boot alone is insufficient. Commit/push/merge/release awaits gates/authority.
- No host power/device/media/firmware/security/network/service/guest/real-engine/
  CI/spend/publication actions, staged paths or peer edits. Prior R6+suffix
  preserved byte-for-byte. Do not publish from bounded fake/static checks.

## BW-COMPREHENSIVE-REPASS-20261025-R6

Available review/checks finished; full/native/artifact/physical acceptance remains
BLOCKED / INCOMPLETE. Read docs/evidence/bug-audit-20261025-pass6/README.md,
verification.json and reviews.json. Raw evidence is C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261025-r6.

- One proved pre-existing P3, R6-SOUND-1: known mute state ignored on failed
  volume query. Minimal dialog fix + new action/label regressions. Root causal
  before 4 failures/4 controls, after 8 matching observations. Fresh independent
  review: 55 current matches; 51 historical cases separate, bounded no objection.
- All four tasks are terminal: safety-r1, outcomes-r1, build-r1 and
  sound-fix-review-r2. Full task identities/briefs/limits and root packet/source
  validation are preserved. No new proved wipe-safety/completion defect emerged.
- New portable pytest 2 nodes +14 subtests; four Ruff checks; Windows-hosted
  Linux-stub mypy52 pass. Not actual-Linux/native acceptance. Prior R5 portable
  254+37 subtests only rebound to unchanged inputs, not rerun. All harness failures,
  annotation/AST binding and gate limits remain disclosed.
- Final source 932 inputs: 7e14f2ffb55ab8323365aeb06a34d284277efc6ae1df3a9b72905c6e0b382376.
  Only sound dialog/new test differ from entry. Verified overlay:
  e18cb63cdd7f89c3b1f2473b8479810caa01e4efd3e52437e676f79f0e52561d. No staging or peer changes.
- Linux/full admission blocked by disk 2,360,705,024
  bytes <8 GiB; no WSL gate/retry, cleanup or floor reduction. Need adequate
  capacity/current peer admission and reviewed final-identity controller chain.
  Full containment design +ten selftests remains unimplemented/unqualified.
- Unproved native question: fd-based engine launch versus kiosk pgrep name check.
  Primary-source concern retained in native-process-name-question.md; no native
  observation/speculative edit. Resolve with harmless owned fixtures/inert power
  recorder before publication. Other prior unproved candidates remain unproved.
- Native GTK/audio/Go/startup/platform/artifact/final ISO/QEMU gates pending;
  fresh Lab preparation0/VALID is not this product's qualification. Physical
  Task119 remains NOT TESTED/BLOCKED pending explicit physical-session update and
  all original disk/recovery/trust/revocation/SBAT/enforcement prerequisites.
- No host power/firmware/security/network/service/device/media change, real
  nwipe, guest, hosted spend, stage/commit/push/release. Existing backlog below
  preserved byte-for-byte. Next: unblock required acceptance; do not publish
  from bounded review/model checks alone.

## BW-COMPREHENSIVE-REPASS-20261025-R5 — BLOCKED / SOURCE FIXES SAVED

- Date/author: 2026-10-25 local / Codex (UTC2026-10-26). Repo BeamoTech/beamo-wipe,
  branch `codex/wipe-audit-20261024`, base `9764d93ac21273aa79ae4618629b0a30e3eda271` dirty,
  worktree `C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2`. No stage/commit/push/merge/hosted/release.
- Canonical `docs/evidence/bug-audit-20261025-pass5/README.md`, verification.json
  and reviews.json bind findings, actual checks, dispositions and remaining gates.
  Raw `C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261025-r5`. Final931-input identity
  `2a6260d711af5f78442d8a2728fbfe663859ee5d94cea778f196ba6a95b31333`; 79-path readback overlay
  `2d86f20f4c784ff7373df4883efaa09886f24719d8bced2895e64dcd122930f9`. Source/peer/guides/index stable.
- Source findings CORRECTED / BOUNDED REVIEW NO OBJECTION: preference acquisition/
  primary cleanup; matching-stage ETA; accepted finalizer manifest/ISO bytes;
  original checksum snapshot/absence; atomic writer and reader/caller ownership.
  R5 leaf named-stat disappearance/hidden cleanup regression and optional cleanup-
  origin absence contract corrected via private operation-level marker. Native
  close-ENOENT feasibility remains UNPROVEN; several paths predate this work.
  Foreign checksum bytes retained; accepted snapshots are not an atomic visible
  multi-file bundle; downstream verification remains required.
- COMPLETED scope: all13 delegated tasks terminal/no live children; R7 independently
  reproduces prior objections and has bounded no objection, 224current/186historical
  fake observations, zero failed oracles. This is not410productpasses. Entire
  finalizer/close helper/RM bytes, all other CI AST and old20testbodies preserved.
  Parent46newleaf controls and retained11/20/12/16/six matrices pass; counts overlap.
- Final available checks: portable AST-only pytest254pass+37subtests in three
  disjoint batches, zero fail/error/skip, actual exits0; Ruff4x0/809stable inputs;
  Windows-hosted mypy/Linux3.11stubs52files0 with five old untyped-body notes;
  742Python+embedded syntax; all931source/79overlay readback, whitespace/index/
  peer/guides checks. Evidence r6-check-reconciliation.json and r7-final-observation.json.
  Expanded reader attempt45stimeout/outer124/testexitnull retained INCOMPLETE;
  all26groups then split into two13-group batches with every assertion/deadline
  unchanged. Preserve prior style/oracle/setup failures/timeouts and exact old
  b310/R4 passes; none relabeled as current full/native qualification.
- R5-G1 BLOCKED: actualLinux adjacent/build/shell/completion/preview/negative/
  types/newmodule/21checksum fixture gates. No R5 WSL test started. Latest Cfree
  2790412288bytes/RAM8449486848;
  disk below unchanged8GiBfloor, cause UNKNOWN. Next: adequatecapacity/current
  peer/ownership admission, new reviewed finalidentity controller and unique
  phase chain fromr4v2-new-regressions. Retain1GiBRAM/8GiBdisk/300sphase/420stransport.
  No peer/cache cleanup, floor relaxation, consumed-name reuse or blind retry.
- R5-G2 BLOCKED: fullmain/Orca mode disabled. Next: implement/independently qualify
  R4 PID-init/reaping/lifeline/private-proc/service/interop/aggregateCPU-memory-task/
  boundedstorage-log containment plus ten finite selftests before any fullrun.
  Earlier timeouts remain incomplete; observer[] is not universal cleanup proof.
- R5-G3 INCOMPLETE: native Go/startup/Windows/macOS/platform/artifact and separately
  authorized final-public isolated ISO/QEMU/hosted gates. Next: actual required
  platform/worker evidence after safe controlled startup resolution. No guest,
  new spend, cross-build relabeling or publication authority from this audit.
- R5-G4 NOT TESTED/BLOCKED: physicalTask119 reconnect/coldreadback/valuable-disk
  disconnection/firmware/SecureBoot trust/revocation/SBAT/enforcement. Next: explicit
  owner physical-session update and original equipment/recovery prerequisites.
  Windows/remoteaccess and every physicalUSB/disk remain protected; no realnwipe.
- R5-G5 PENDING: commit/push/merge/release only after all required gates/authority.
  Labd3d0959... unchanged with pre-existing notes; preparationPASS/VALID only.
  AppinitialreaderSIGINT/QEMUfdopenMemoryError/nativeerrno/signal timing remain
  qualified UNPROVEN candidates; no arbitrary-bytecode/native/hardware acceptance.

## BW-COMPREHENSIVE-REPASS-20261025-R4 — BLOCKED / SOURCE FIXES SAVED

- Date/author: 2026-10-25 / Codex. Owner requested another comprehensive pass.
  Owned repo BeamoTech/beamo-wipe, worktree
  C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2, branch
  codex/wipe-audit-20261024, base9764d93ac21273aa79ae4618629b0a30e3eda271 dirty.
  No staging/commit/push/hosted CI/release. Peer captured inputs unchanged.
- Six independently reproduced defects corrected: engine/wipe-lock acquisition
  ownership; launch primary-error masking; concurrent SHA256SUMS clobber; French
  curses UTF-8 confirmation; evidence directory acquisition leak; evidence close
  masking cancellation. Defensive collision-origin handling preserves the writer
  two-argument boundary; ordinary Linux close EEXIST remains unproved.
- Final926-input identity fc2d15fdfeebe3aa9d3352f752bf5f1dba0d7deff34042e223b879d2212b829b;
  72-path readback-verified overlay SHA256
  6b81da679f125d044a57d81c897963b7547d4cdd88141d022338c52e37645777.
  Canonical docs/evidence/bug-audit-20261025-pass4/README.md, verification.json
  and reviews.json; raw C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261025-r4.
- Completed: all8 delegated tasks terminal; root causal probes; source/overlay
  readback;737Python and embedded-Python parse; git diff --check. Exact-source
  Linux r4v2-lint actual0 (syntax/shell/security/lint/types52files), followed by
  r4v2-new-regressions504pass/0fail/errors/skips, actual0, namespace/source/group
  cleanup guards valid. Portable Windows AST-only124pass/0fail/errors/skips,
  actual0 with process/network creation refused; these124 overlap Linux504.
  This is no full/native application or real-engine acceptance.
- Failed/incomplete receipts retained: initial Ruff style/annotations and two
  mypy optional returns were corrected without assertions/global-rule changes;
  latest lint passes. Earlier native child45s startup/report timeouts and R3
  full/1106-case300s timeout remain incomplete. Reporter-local hostname fallback
  corrected only in inert harness; other native startup cause remains unproved.
  No blind Go retry. Provisional final-verification.json/erratum retained;
  completion-verification.json is the reconciled current record.
- R4-V1 BLOCKED: next adjacent batch refused before WSL/test startup, controller2,
  testexitnull, Cfree6432006144/RAM811606016. Final report observation Cfree3996053504
  /RAM998588416 below unchanged8GiB/1GiB floors; resource cause UNKNOWN. Remaining
  adjacent, evidence/build (including21checksum fixtures), completion-a/b,
  preview/negative batches. Next: fresh adequate capacity/peer preflight, then
  a new reviewed/pinned controller based on candidate-checks-r4-v2.py with unique
  names and explicit source chain from r4v2-new-regressions; v2 names are hardcoded,
  and consumed r4v2-adjacent cannot be overwritten/retried.
  Acceptance: exact-source actual0, complete required assertions/JUnit, no
  unexpected skips, source stability and valid owned cleanup. No floor relaxed.
- R4-V2 BLOCKED: full source main+Orca gate. Full mode remains disabled; resource
  admission additionally needs2GiB available RAM and proved aggregate limits.
  Next: satisfy full-containment-review/review.md, independently review PID-init/
  lifeline/private-proc/service-endpoint isolation, bounded storage/log transport
  and aggregate memory/task/CPU controls, then ten finite inert selftests before
  any full execution. These are NOT IMPLEMENTED/NOT TESTED. Same-UID exact owned
  namespace observer returned0, observations[]/inaccessible[] without signals;
  limited observation does not prove universal descendants or capacity cause.
- R4-V3 INCOMPLETE: native Go/startup, native launcher/macOS/platform/artifact and
  separately authorized final-public isolated ISO/QEMU/hosted gates. Next: resolve
  native startup safely and obtain actual required worker/platform evidence;
  preserve original gates/approvals, no AST/cross-build substitute or blind retry.
- R4-V4 NOT TESTED/BLOCKED: physical reconnect/cold readback, valuable-disk
  disconnection, firmware/SecureBoot trust/revocation/SBAT/enforcement matrix.
  Next: explicit owner physical-session update plus original safe equipment and
  independent recovery prerequisites. No host restart/USB/disk/firmware action,
  real nwipe, guest or host-service change. No physical case marked Pass.
- Lab code unchanged d3d0959bb26b17531464dbd1ba233d4d842ad581, pre-existing memory
  dirty paths preserved. Doctor/sync/plan/report are preparation PASS/VALID only,
  candidate_acceptance=false. Saved coordination note is not acknowledgement.

## BW-COMPREHENSIVE-REPASS-20261025-R3 — BLOCKED / SOURCE FIXES SAVED

- Date/author:2026-10-25 / Codex. Comprehensive pass implemented and reviewed;
  final qualification incomplete. Repo BeamoTech/beamo-wipe, base
  `9764d93ac21273aa79ae4618629b0a30e3eda271`, branch `codex/wipe-audit-20261024`, worktree
  `C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2`.
- Final922-input identity `1016e41e61b2f78a4cf84841c8657b5cc55a4ae09a2553668ffb5635a909df51`.
  Four production modules/nine regression modules changed this pass. Fixed P1
  stale malformed-progress completion, reader ownership/primary-error cleanup,
  activity provenance, invalid-journal shutdown, raw/reverse boot ancestry,
  surviving head/private NVMe transport lookup and normalized projection budget.
  Added defensive terminal snapshot ownership; shipped wizard race reachability
  remains unproved. General large-log suffix limitation and unrelated controller
  reuse bypass remain withdrawn as new findings.
- Canonical report `docs/evidence/bug-audit-20261025-repass/README.md`, companions
  verification.json/reviews.json. Raw evidence
  `C:/Users/USERNAME/beamo-release-evidence/wipe-comprehensive-repass-20261025-r3`.
  Readback-verified63-path source overlay SHA256
  `f5deda9e5ffa882cefd8fd02faa4e652980b82d1f94b0f7b0a73954d46317a9e`. Prior checkpoints retained there.
- All14 delegated tasks terminal. Final budget review: no objection,2306
  exact-AST fake-I/O checks; final private-NVMe review:43/43 fake cases. Root
  independent old/current causal probes pass. Final cache-free native Windows
  Ruff code/security/developer-format commands all exit0, bound bytes unchanged.
  Eight unchanged-input Windows regular-file helper tests remain narrow evidence.
- Earlier actual Linux receipts: c4 new332/adjacent694 passes, no failures/errors/
  skips, exact source and owned cleanup valid; entry470 and intermediate134
  passes. These predate the latest two fixes and do not qualify final v2.
  The1106-case expanded run timed out300s, queried test exit null/no final JUnit.
  Older full gate incomplete; no pending/canceled/observed-dot result is a pass.
- Final v2 r3-v2-lint BLOCKED before WSL startup:8,464,756,736 free C:bytes below
  8GiB; controller exit2, gate exit null. Subsequent final selected/large-log and
  canonical types/shell/lint/preview/negative phases unrun. Lossless compression
  of15 owned old JSON receipts preserved every hash/identity/mtime; no deletion
  or peer cleanup. Linux retirement plan only, never executed. No floor lowered.
- Next/acceptance: with safely available capacity prepare NEW uniquely named
  source-bound phases (preserve refused receipts), verify922 inputs, run all new
  regressions including76 NVMe/20 budget cases, adjacent, large-log A/B and
  canonical lint/types/shell/preview/negative. Fix all failures/material warnings.
  Complete full source/GTK/Orca gate with reviewed service ownership. Native Go
  startup remains BLOCKED after45s no-output version timeout; diagnose safely
  before native Go/vet/launcher checks. Native/macOS/artifact/isolated ISO/QEMU and
  separately authorized final public gates remain open. Physical readback,
  reconnect, disk removal, firmware/Secure Boot and real devices NOT TESTED /
  BLOCKED. No host or USB action authorized by these model/source checks.
- Lab report20261025T214341Z-b627490ee204 preparation PASS/VALID (6files/3events),
  candidate_acceptance=false. Local-file preview unsupported; visual QA pending.
  Peer source/status unchanged, index empty, changed Python AST/diff checks pass.
  LOCAL ONLY: no stage, commit, push, hosted job, guest, release or device write.
  Stage explicit paths after applicable gates; disk selection needs safety:
  commit plus tests. Publication/merge acceptance remains separate.

## BW-INTEGRATED-AUDIT-20261025 — BLOCKED / INTEGRATED LOCAL FIXES SAVED

- Date/author: 2026-10-25 / Codex. Owner requested another comprehensive pass
  and review of newer work first. Base `9764d93ac21273aa79ae4618629b0a30e3eda271`,
  branch `codex/wipe-audit-20261024`, worktree
  `C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2`.
- Snapshotted the separate development checkout without modifying it, then
  integrated its 42 functional changed/added paths. Preserved this audit's
  report cleanup, parser and causal audio fixes. Cancellation conflict was
  formatting only; newer terminal-evidence checks are retained. Changed Python
  AST and Git whitespace checks pass. Combined runtime remains unqualified.
- Canonical continuation: `docs/evidence/bug-audit-20261025/README.md`.
  Exact source/merge/raw receipts and the preserved peer backlog:
  `C:/Users/USERNAME/beamo-release-evidence/wipe-integrated-audit-20261025`.
  Prior audit and newer peer passing selections remain separate evidence.
- Current doctor/sync/Wipe plan are preparation PASS, all three receipts VALID.
  Entry resources: C: 16,061,997,056 bytes free, available RAM 277,200,896 bytes.
  Full gate blocked by the 2 GiB available-RAM admission floor; no broad gate
  started. Two bounded read-only integration/build reviews are running.
- Next: finish reviews and safe causal probes, fix only proven defects, freeze
  combined inputs, then complete applicable source/GUI/native gates with
  adequate resources and owned teardown. Existing GUI/service, packaging,
  framework, isolated ISO/QEMU and physical acceptance items remain open.
  No stage/commit/push/hosted job/guest/release/device operation. Commit/push
  remain gated on applicable verification; publication is separate authority.
- Continuation: reproduced a further reader acquisition ownership gap using
  the exact extracted session function (eight failing interruption cases/four
  controls). Protected current ownership across replacement; all twelve probes
  and twelve native inert pytest cases pass (5.60s, no services/platform claim).
  Added `tests/test_reader_acquisition_interrupt.py`. Full configured Ruff and
  diff checks pass. First build/evidence review found no new actionable defect;
  eight inert controls passed. Remaining two reviews pending. 20:21 UTC resource
  snapshot: C: 9,093,091,328 free bytes, RAM 1,159,487,488 available; full gate
  remains inadmissible. No peer cleanup or process control.
- Final continuation: all four bounded reviews are complete. The overlap
  reviewer also found an Orca-test audio acquisition gap; root reproduced two
  failures/two controls and moved startup into the existing protected block.
  Added eight inert cases. Final 20 new cases plus seven existing ownership
  cases pass, zero failures/errors/skips; these use AST-extracted exact
  functions and fake handles, not product/platform imports. Reader review:
  93 probes; final Orca review: 36 extracted invocations, with overlap.
- Full Ruff/configured security/developer formatting, XML/exits, limited AST
  changes, all 42 integrated paths, prior audit preservation, all 913 final
  source/config inputs, peer status/bytes, empty index and whitespace verified.
  Final identity `ca24d8be91cf1f386d5d9d98573cb0306eb5eb0ea525c74f218bd3141e9ad62d`.
  Canonical report/verification/reviews are in the October 25 evidence folder;
  raw packet includes readback-verified changed-source overlay. Initial S102
  warnings in the new exact-source loaders were resolved with the existing
  narrow handler-test pattern; no global rule/assertion/timeout was relaxed.
- Remaining acceptance/next action: complete combined-source types/shell,
  preview/negative, full pytest/GUI and applicable native checks on an adequate
  authorized environment with corrected private tmpfs and bounded owned
  teardown/watchdog. At 20:30 UTC: C: 9,139,253,248 free bytes, available RAM
  1,241,522,176 bytes, below the 2 GiB full-gate floor. No broad run attempted.
  Existing GUI/service, packaging, framework, ISO/QEMU and physical gates stay
  open at their original scopes; the older interrupted gate is not a pass.
  No active delegated task or owned test session remains. No commit/push;
  all source remains local. Publication still requires separate authority.

## BW-AUDIT-20261024 - BLOCKED / LOCAL FIXES SAVED

- Continued by **BW-INTEGRATED-AUDIT-20261025** above. The worktree now has a
  newer combined identity; this entry's runtime identity and results are
  historical and do not qualify the integrated source.

- Date/author: 2026-10-24 / Codex. Comprehensive bug audit against
  `9764d93ac21273aa79ae4618629b0a30e3eda271`, branch `codex/wipe-audit-20261024`,
  worktree `C:/Users/USERNAME/beamo-release-work/20261024-wipe-audit-pass2`.
  Older dirty audit worktrees are preserved. No commit, stage, push or release.
- Fixed after causal failures: parser whitespace backtracking, primary errors
  replaced by report cleanup, interrupted worker/bundle/member-file acquisition,
  interrupted RW/RO mount ownership, and cancellation rewriting observed exits.
  Added 161 regression cases; all 311 focused/adjacent cases pass with exact
  final runtime hashes. Lint/security/types/shell, previews, safety-negative,
  Orca and four live documentation URL tests pass. GTK causal mutation rejects
  synchronous execution; all 19 separate original audio timing cases pass.
- Four read-only independent reviews completed; every concrete finding was
  independently reproduced. Parser samples: 192,160 plus 24,000 comparisons.
- Final full gate is INCOMPLETE: 8,119 pass lines / three fixture failures /
  18 skip lines observed before environment interruption. No main JUnit,
  queried final exit or original controller cleanup receipt. Raw stdout ends
  in NUL bytes. Do not count this or either earlier canceled run as a pass.
- All three full failures reproduce by moving fake recovery files off /tmp's
  filesystem. The three cases and whole module pass on private tmpfs. The guard
  correctly reports `Log directory must be on the /tmp filesystem.` The owned
  harness now restores tmpfs fixtures, failed-fixture retention and resource
  admission (8 GiB disk / 2 GiB available RAM). Admission refusal and nested
  syntax checks pass; full corrected configuration remains unqualified. Never
  relax production guard/assertions. Four network skips
  were separately checked and passed; remaining artifact/tool skips stay pending.
- Host resource blocker: about 506 MiB free memory, C: down to 92,262,400 bytes,
  and a read-only Windows command access violation. Later recovery showed WSL
  uptime ~125 seconds; no host/WSL restart was requested and cause is unknown.
  Current owned source/fixture cwd scope is empty; all candidate bytes match
  the test-start inventory. Original teardown remains unverified.
- Recovered/hashed raw logs and source inventory. Sealed three failed fixture
  directories before retiring only this owned disposable fixture tree. Verified
  exact Git regeneration of the source tar before removing its redundant gzip.
  No peer files, physical disks/USBs, services or host settings changed.
- Canonical audit, exact statuses and machine-readable hashes:
  `docs/evidence/bug-audit-20261024/{README.md,verification.json}`.
  Raw evidence: `C:/Users/USERNAME/beamo-release-evidence/wipe-audit-pass2-20261024`.
  Runtime/test identity: `ed606e09bb66493629f618c34a22627cc5275965a3c9ac235294ca0dea6615b0`.
- Remote Lab `d3d0959`: doctor/sync/Wipe plan prep passes, self-test 58 passes /
  one missing PID-fixture error (FAIL integrity valid). Native Windows Go timeout
  900s, no test exit/output; owned cleanup exit125 and descendant absence recorded.
  Native vet/developer, desktop, ISO/QEMU and physical acceptance remain pending.
- Next: use a suitable authorized worker with adequate resources and tmpfs test
  fixtures; confirm bounded passed-fixture cleanup behavior before use, run the
  full gate and inspect final exits/JUnit/skips/source/cleanup. No blind retry
  on this constrained host. No commit/push while required gates remain incomplete.

## BW-RELEASE-20261017-ALL — IN PROGRESS / FINAL LOCAL QUALIFIED, PUSH PENDING

- Date/author:2026-10-17–18 / Codex; checkpoint01:12UTC. BeamoTech/beamo-wipe,
  worktree `/root/dev/Beamo Wipe`, branch `fix/safety-audit-20261015`.
- User explicitly authorized committing/pushing all work to protected main and
  publishing the latest complete release. Merge and publication are authorized
  after verification; do not ask the same permission again. Preserve required
  CI/statuses, branch protection and protected publisher. Physical host/device,
  firmware/security/remote-access restrictions remain; no physical work authorized.
- BW-REL-SOURCE — COMMITTED/PUSHED:4f7ee8d434497f52b58966792ed6cc28b587635e,
  safety: ship audited disk and UI reliability fixes in0.2.13. All2849 reviewed
  paths committed; all commit blobs independently match reviewed raw bytes;
  index/worktree were clean after commit. Remote feature branch verifiedpushed.
  Includes all pre-existing audit work, version alignment, regression/evidence
  and raw-archive Git policy. Nwipe0.42,Go1.26.8,claims and rollback unchanged.
- BW-REL-LOCAL — PASS with explicit provenance: corrected candidate2 fresh9
  local phases pass. Main10126PASS14artifactskips in1160.83s; Orca1PASS59.91s.
  Combined10127PASS0fail/error/duplicates; all59 auditmodules3924cases pass.
  All64native children zeroexit/emptystderr/noTimeout/unraisables,36directhashes.
  RuntimeSHA781dc5f3dab8c8a07f799b17fd25583fe19c47267d22bcfbebfc2156520e8ea9.
  Candidate2 source875 freezeSHAf6b944b3e7f4d8c286cbfae80ececbd6cdec9bef10ca546acfd6ae241c9bf605.
  After the full gate, one regression EOF blank line was removed: AST and
  marshaled compiled code identical,208focusedPASS. No runtime/assertion/case/
  timing changes. Final875 source map is under release-staging evidence;
  exact committed final bytes must receive hosted CI before merge/release.
- Failed history preserved: candidate1 main10103PASS23FAIL14skips/Orca1PASS.
  All23 are old version-dependent fixtures/goldens. Originalfocused43 gives
  23FAIL20controls; fixedexpanded125PASS includes every original failedID.
  Shell fixtures explicitly select fake0.2.12; finalizer path follows version;
  13goldens change only version plus derived sharechecksum. All37 original
  Python assertion predicates in4fixture modules unchanged. No guard weakened.
  Initial scan/helper count/archival-whitespace failures and corrections are
  preserved. All2617 original evidence files unchanged; five existing manifests
  authenticate1106 entries; nine older audit dirs retain their legacy formats.
- Evidence: docs/evidence/release-0.2.13-20261017/ (99retainedfiles,
  manifest991841fac716dee69b2c724f545a648425d28fefaf7750e4ce1b8222f180b9cb),
  docs/evidence/release-staging-0.2.13-20261017/, and all prior audit directories.
  Content scans cover initial2698files/104archives/15631members plus final deltas;
  zero matching secret patterns or disk-image members. Commit data166MB approx.
- BW-REL-PR — OLD CANDIDATE FAILED / CORRECTED CANDIDATE LOCAL: https://github.com/BeamoTech/beamo-wipe/pull/90,
  head4f7ee8d434497f52b58966792ed6cc28b587635e, base main. Registered with T3.
  Hosted run39079362211 failed source tests; original source not qualified:
  https://github.com/BeamoTech/beamo-wipe/actions/runs/39079362211.
  Exact run/PR state saved in working PRJSON.
  Required strict CI gate applies to admins; no separate non-author approval
  required. Use T3 watch_pull_request and end the turn while CI runs; do not
  poll or run a PR watcher. On wake inspect actual required checks, all comments,
  current head/base and readiness. Fix real failures without weakening checks.
  Once qualified, merge normally with --match-head-commit; no --admin/force.
- BW-REL-CODEQL — REVIEWED/PASS: T3 wake reported four high findings on
  archived review-artifacts.py support-copy assertions: alert32/pass13,
  alert35/pass14, alert34/pass15 (line29), alert33/pass16 (line33). Individually
  traced every operand to generated REPORT.html, not a URL. All four scripts
  match committed bytes; all280 archived bundle files authenticate;16 failure
  reports parse with visible plain support text and zero URL attributes. No
  URL validation, request, redirect or authorization sink. Product report
  escapes copy/metadata; QR accepts only exact constant support URL. Dismissed
  these four false positives with recorded rationale, preserving all archives
  and CodeQL rules/configuration. GitHub confirmed all dismissals23:38UTC;
  subsequent PR snapshot CodeQLSUCCESS. Initial long-comment dismissal request
  exited1 (stderr not retained); concise request accepted. No source fix/retry
  of hosted CI was needed. Focused23 tests at72DPI allPASS; initial no-display
  attempt22PASS/1TkSKIP is retained separately, not called full acceptance.
  Raw API/trace/JUnit receipts in /tmp/beamo-release-20261017/codeql-review/.
  PR snapshot still head4f7ee8d, mergeable butBLOCKED: Linux image gate and
  Greptile review running; Windows launcher and all4CodeQL languagesPASS.
- BW-REL-MAIN-CI — PENDING: after merge record actual merge/mainSHA; wait for
  successful ci.yml eventpush for that exactSHA (Linux/ISO/QEMU plus native
  Windows). PR qualification does not replace this. Do not duplicate existing
  equivalent hosted runs. Main starts cad8ed397818bca09634be57cd8a46e0195690c2.
- BW-REL-TK-REVIEW — FIXED LOCALLY / REQUALIFICATION PENDING: Greptile summary
  issuecomment6243204273 and discussion4304997909 identify one genuine P1 race
  in both retired native pools. Worker snapshots retain the record tuple,
  so the creator's resource-only refcount check can remove its entry; the last
  tuple then releases the native resource on the worker. Deterministic original
  regression proves8FAIL/2normal controls, including both pools, direct/GC
  callback drains, and worker with/without its own resources. Initial testv1
  paused the empty asset pool before reaching interpreter records:4FAIL/6PASS;
  preserved and corrected to select the affected pool before product edits.
  Fix partitions records by creating Thread before any snapshot, retains empty
  metadata buckets for reentrant pin safety, and preserves existing refcount,
  finalizer and explicit-owner rules. No disk/auth/nwipe changes. New regression
  tests/test_tk_retired_pool_threads.py includes an isolated real-native child
  with actual worker GC and original Font/Variable/Image destructors. Focused
  fake/private72DPI checks75PASS, all65 native children zeroexit/empty stderr/
  noTimeout/unraisables;10 deterministic fixedPASS. Full local gate and exact new hosted SHA remain
  required before merge. Prior4f7ee8d CI cannot qualify changed runtime. Evidence
  /tmp/beamo-release-20261017/tk-pool-review/. Next: fresh full local gate, retain
  proofs, commit explicit fix/test/evidence paths, push existing PR90, watch new
  hosted verification/review, then resume already-authorized merge/release.
  First fresh9-phase runner session16706 completed all0exits: main10137PASS,
  14skips/1182.67s; separateOrca1PASS59.96s. NOT QUALIFIED: one material
  PytestUnraisableExceptionWarning from GC on an unregistered/retiring thread
  calling current_thread -> DummyThread while audio fixture replaces
  Thread.__init__. Exact warning/trace retained; no publication or push.
  Freeze876inputs SHAe123a59f19dcb0027685e54087f5022e485cda79a6a86a948e7f338546dc5fcc;
  runtime dbd1ae3746527a5c2a555528433b82d075449068ebb2c56477eb89b07bd15e7e;
  Tk fefdc9963a92c7150d794392c337bf660134d683090d083a4c5d2d945575d43b.
  That candidate/source remains archived under tk-pool-review/local-gates/;
  partition-v1 source/test snapshots and unqualified-warning.json preserve it.
  Two new deterministic raw-thread regressions fail with the same KeyError
  before the next edit. Corrected code tags actual Tk owners in thread-local
  metadata during pinning; GC drains read that tag, avoiding current_thread
  and DummyThread construction for unrelated/unregistered callers. Actual
  Thread identity still selects the isolated bucket, avoiding reused IDs.
  Corrected focused/native/audio87PASS with unraisables treated as errors;
  all65 native child results clean. New full9-phase runner session53265:
  first8 phasesPASS, Python/Orca started00:08:34UTC. New876freeze
  fd1496381d10cd93169f56b276260d8aa5cbe7badf3976f18f4e7d2a8e3891a5;
  runtime d8f527df821941d73332ae365b98f45ac289848bd9e535838e006c958e14e08a;
  Tk f43af23bfb37ca184a3a85c316c5f6235c528a102fd4a98493f9df9452db740b.
  Working logs under tk-pool-review/local-gates-v2/;13new module cases now
  included in60auditmodules3937cases. First-run artifacts untouched; second
  verifier rejects unraisable warnings and warning summaries. Indexempty;
  Corrected full gate now PASS: main10139PASS14existing artifactskips1177.27s,
  separateOrca1PASS59.42s; combined10140PASS0fail/error/duplicates/warnings.
  All60auditmodules3937casesPASS; native65children0exit/emptystderr/noTimeout,
  37directsourcehashes. Source876freeze/runtime above unchanged. Native-output
  reviewer initially classified all13 mixed module cases as children; preserved
  failed helper, selected exactly its one native subprocess case, retained all
  65 native predicates/counts. Full audit classifier independently requires all
  13 module cases. Clean corrected readbackPASS. Final regression bytes replay
  archived original sources:8ownershipFAIL/2controls and2callbackFAIL, stderr0.
  Sealed111 evidencefiles11936862B under docs/evidence/release-tk-pool-review-20261017/;
  manifest a7e5be59dadce315ca9afa0c5baa92e592e925e3173c3fb88c070ca26f7977bd.
  Content scan111inputs/2archives/1752members26255212B:0secretpatterns/media.
  P1 fix still local, no commit/push/release since4f7ee8d.
  Retention helper must use the clean second-run receipts and preserve the
  first run as unqualified. Next exact action remains qualify, commit/push
  existing PR90, then new hosted checks and already-authorized merge/release.
- BW-REL-HOSTED-FAILURES — INVESTIGATING / RELEASE HELD: final pre-push
  inspection finds original4f7ee8d run39079362211 failed Linux source tests;
  Windows/Greptile/CodeQL passed, CI gate failed; ISO/QEMU not qualified. Ten
  failures: one GTK first fresh Return after sound close (test_accessible_focus_input_pass11.py)
  and nine Tk callback-lifetime failures (eight early/start/loop variants in
  test_startup_callback_retirement_pass17.py plus peer-preserving teardown in
  test_confirm_focus_callback_lifetime_pass16.py). Tk traces show pending
  ttk::ThemeChanged after root.destroy: event command/application destroyed.
  GTK second-open predicate did not settle within unchanged2s. Negative mutant
  failure earlier in log is EXPECTED, not an extra failing source check.
  Raw ci-initial-failed.log and ci-failure-comment.json in workingbase. Current
  new local Ubuntu runtime passes, so reproduce exact hosted Debian Bookworm
  Tcl/GTK in an unprivileged container before any further edit/push. No physical
  devices, Docker socket, privileged flags, ISO/QEMU or host network passthrough.
  Managed local Docker socket healthy; approved Debian digest6ebd97fa...1443
  pull session66597/log bookworm-pull.log. Use source read-only and owned temp
  output mounts, proxy/CA guidance. Root cloud skill/network/docker refs read;
  environment_status tool and network-policy file absent. Do not claim policy
  readiness or bypass denials. Next: finish local Debian setup/reproduce/fix
  proven callback/input issues, focused regressions, fresh full relevant gates,
  retain new independent evidence, then commit/push current PR90 and qualify.
  Matching Bookworm container now owned/running: beamo-pr90-bookworm-20261018,
  ID/mounts/labels in bookworm-runtime/container-identity.json. Image digest
  matches CI; Python3.11.2, Tk8.6.13-2/Tcl8.6.13+dfsg-2,
  GTK3.24.38-2~deb12u3/GI3.42.2-3+b1 exactly match failed hosted install logs.
  Read-only source, owned evidence RW/public CA RO; no devices/socket/privilege/
  host networking. Setup exec session99440 runs sleep infinity until owned
  teardown; stop/remove only this label+ID after tests. Do not leave it behind.
  Reproduction56 gives9TkFAIL/47controls. Explicit new native-timer regression
  gives4FAIL before source edit on Ubuntu as well. Timer-only cancellation
  fixes those4 on Ubuntu but Bookworm still13FAIL: ttk schedules a C-level
  idle notification absent from `after info`. That attempt/source are retained.
  Current fix cancels interpreter timers and guards only obsolete ThemeChanged
  notifications when root no longer exists, retaining the original procedure
  body/live behavior and ordinary Tcl error propagation. No global bgerror
  suppression, peer work or Tk destructors changed. Applied to owned-root init
  failure, wizard teardown and all startup close paths. Five-case regression
  includes destroy failure/retry, real live theme dispatch and deliberate Tcl
  errors. Its first control had Tcl string/int comparison TypeError; snapshot
  preserved, int conversion corrected, no product change for that fixture.
  Current focused62 BookwormPASS,20 UbuntuPASS; original9 all pass. New test
  tests/test_tk_interpreter_callback_retirement.py; source tk_wizard.py only.
  GTK investigation: first requested40 identical node IDs ran only1 due pytest
  de-duplication; corrected diagnostic80 iterations allPASS. Separate real
  native256 press/release probe proves215 false repeat classifications from
  zero-delay XTest reusing previous release timestamp while heldFalse. Native
  fixture now requests1ms server delay for fresh presses and has a256-event
  regression; source GTK repeat guard, exact same-time unit tests, assertions
  in all14 old test cases and original2s bound remain. Old CI had no event timestamps:
  exact original GTK failure attribution remains an inference, not a claimed
  trace. Proven fixture defect corrected; current Bookworm original case and
  strict fresh/repeat controls pass. No production GTK input code changed.
  Matching Debian native lifetime run77PASS/65childresults0exit/emptystderr/
  noTimeout, direct source hashes match final028e13... source. Positively
  identified container stopped/removed after every test exec completed; receipt
  bookworm-runtime/owned-cleanup.json. Setup-only sleep session99440 ended137
  by intentional owned Docker stop; NO test process was terminated. Do not
  attribute it to any earlier unexplained signal. Native readback is retained.
  Final877-input9-phase local runner session72338: first8 phasesPASS; full
  Python/Orca started00:50:52UTC. Sourcefreeze6582e76ea795a1e7f4f322c5f7844f82870fd3446e1bb1915e7377119ec5d93b;
  runtime9e2d6373ea8e6d1e8a41d0ecf59b99f0f007681b3278ccecb483234d2f23532b;
  Tk028e13c7d64c230aaaabfbd806ae900c41c64acd8e07334d3d38abd8af6c901f.
  Logs/helpers hosted-ui-repair/local-gates/.61auditmodules3943cases expected,
  native65 child classification preserved. Current tests15GTK/5newTcl plus
  newP1 thirteen all retained. All16 original assertion predicates in5GTK
  functions/14parameterized cases unchanged; exact2s timeout unchanged. Prior
  P1 sealed evidence is immutable and qualifies its
  d8f527... snapshot only, not these later callback/fixture edits. Root-owned
  logs/scripts in hosted-ui-repair/ and bookworm-runtime/. Final overall source
  has not been committed/pushed; current HEAD/PR head still4f7ee8d.
- BW-REL-FINAL-LOCAL — PASS / COMMIT-PUSH NEXT: final877 source inputs remain
  exactly frozen through all9 fresh phases. Main10145PASS14artifactskips1173.36s;
  separateOrca1PASS66.68s; combined10146PASS0fail/error/duplicate/warnings.
  All61auditmodules3943casesPASS. All65canonical native children0exit/empty
  stderr/noTimeout/unraisables,37directsourcehashes. One owned offline SDK
  fixture call,0forbidden fallbacks. Windows crossbuild9021440B unchanged
  d05ac4db...76d9, independently rerun; not native Windows acceptance.
  Finalsource/runtime/Tk hashes are6582e76e...93b/9e2d6373...32b/028e13c7...01f
  as above. Independent diff review: only production tk_wizard.py changes;
  within TkWizard only_teardown changes. GTK input/core safety files matchHEAD.
  Sealed docs/evidence/release-hosted-ui-repair-20261018/:107files10286305B,
  manifest802f4cb03539453faf90df7bfa3db10263780a1ab3df3f54ea211a75dbc13254.
  Content scan108inputs/1archive877members17781392B:0secretpatterns/media.
  Both new evidence directories independently read back:218files authenticate,
  both source archives876/877inputs authenticate; final877current bytes match.
  Failed hosted source receipts/JUnit retained, including exact15skipIDs; its
  additional skip is test_ci_hosted::test_cloud_upload_excludes_local_captures_and_env_files
  because gcloud is unavailable in that legacy test. No current ISO/QEMU pass
  claimed. Upstream Tk8.6.13 source independently confirms C idle notification.
  Next: stage only explicit own src/tests/two evidence dirs/this record,
  verify raw staged bytes and content, commit/push existing branch/PR90; update
  PR description and resolve addressed review, then T3 watch exact new checks.
  Main merge, exact-main pushCI, tagv0.2.13, protected release.yml and actual
  public signed byte verification remain authorized/pending. Never reuse old
  failed4f7ee8d/a77fbd94 CI or stale local runtime evidence for final source.
- BW-REL-PUBLISH — PENDING/AUTHORIZED: once exact main pushCI passes, create
  new annotated v0.2.13 tag at that main commit (never replace an existing tag),
  push tag, dispatch release.yml on main with version0.2.13 exactly once.
  Existing production env allows protected branches, no reviewer rule; existing
  OIDC publisher last succeeded forv0.2.12. Never invoke legacy GCP CI or request
  login. Release verifies/rebuilds7Linuxgates in credential-free worker, transfers
  measured bytes then protected publisher signs/uploads/verifies and promotes.
  Preserve all statuses and production controls; no bypass on a failure.
- BW-REL-PUBLIC-VERIFY — PENDING: verify actual publishedv0.2.13 metadata,
  signed inventory/manifest, expected mainSHA/build, all16server asset digests,
  actual downloaded ISO/compressedUSB and extracted regular-file image, strict
  manifest evidence/package checks, and latest-release designation. No media
  writes. Prepared verifier is retained in release evidence/preparation/
  post-publish-verification.py, working /tmp/beamo-release-20261017/. It takes
  exact mainSHA as sole argument and uses approved fingerprint93caaf7c...66f7,
  floor0.2.13, currenttrusted registry. Inspect/copy as needed; it is NOT RUN.
- Working artifacts/helper/status/commit proof and PR JSONs remain in
  /tmp/beamo-release-20261017/. This new operational checkpoint is local after
  the candidate commit; it is not a new runtime change or publication proof.
  Keep recording source/build/run/asset identity and remaining items before
  handoff. Physical/firmware acceptance and historical incident attribution
  stay explicitly unproved; release qualification is software/isolated-worker.
- Next exact action: retain T3 watch PR90; on required-check success recheck readiness,
  merge, qualify exact main, tag/publish and perform public-byte verification.


## BW-BUG-AUDIT-20261017-PASS21 — LOCAL VERIFIED / QUALIFICATION BLOCKED

- Date/author: 2026-10-17 / Codex, started 20:50 UTC; final checkpoint21:33UTC.
  Repo BeamoTech/beamo-wipe;
  branch fix/safety-audit-20261015, HEAD35107a8d1a701093eac876a58ab4efd50e291673,
  worktree `/root/dev/Beamo Wipe`. Starting779 inputs authenticate exactly to
  pass20 final; runtime c3a9b4c2145e86203eb7669e5073b0fb7de0a932eb2920b5b881c58fba6af2aa.
  Prior dirty work preserved; index empty. Local source only.
- Requested: another comprehensive audit; prove suspected bugs before minimal
  fixes, focused regressions, all applicable local gates and final evidence
  review. Three bounded source-only reviewers cover discovery/safety,
  runner/reports/boot and UI lifetimes. Root owns serialized fake-only runtime.
- BW-P21-AUDIT — LOCAL VERIFIED: baseline, independent source reviews, proved
  fixes and all applicable fresh fake-device checks pass on frozen source.
  Overall qualification remains blocked as below; no commit/push/release.
- Proven/fixed locally (first focused pass): missing/lexically noncanonical disk
  NAME losing flat partition evidence; direct nonfinite float overflow taxonomy;
  Unicode Zl/Zp diagnostic event loss; Tk Variable foreign/default interpreter;
  refresh Event construction/set interruption claims; GTK cleanup after audio
  failure; post-registration owned trace token adoption with peer preservation.
  Four runtime files changed: discover.py,diagnostics.py,Tk/GTK controllers.
  Original traces retain16 NAME,24 alias,9 directfloat,20diag,5variable,6refresh,
  2GTKclose,3trace failures. First trace-v1 rowfixture used invalidBooleanvalue:
  preserved INVALID controls; correctedv2 gives3FAIL1control. Strictfinalizer
  observer v2/v3 replaces v1 finally-return flag; originalversions retained.
  Independent source-only reviews complete; synchronized actual-thread refresh
  proof and rejected-start retry pass on frozen source.
- Final source frozen:788 inputs,775 starting inputs unchanged,4 runtime files
  changed and9 new canonical modules/219 cases. RuntimeSHA 8e18e259414408eff434768ad24b38432bf913b12a864439f40b585a264496c1;
  freezeSHA c4ecdfc8e8c814bd3d033bd478472cbd498a766c76e077006ba2bfb093093dac.
  Exactfinal219 replay on58 authenticated original source inputs:89FAIL and
  130controls,0errors/skips. Earlier213 canonicalPASS; corrected finalfocused
  290PASS includes6 actualThread interleavings/retry and oldnative/refresh cases.
  First finalfocused attempt exit4 selected nonexistent test_async_refresh.py:
  NOT RUN, preserved; corrected actual selection above. No source changed.
  Source/archive/diff readback PASS; independent13-input final review and788
  current/archive plus779 starting input authentication PASS. Five UI modules
  preserve68 non-admission assertions; copied discovery/runner modules preserve95.
- BW-P21-GATES — LOCAL PASS: final fresh9 local phases PASS. Main10126PASS
  14artifactskips in1147.50s; separateOrca1PASS58.60s. Combined10127PASS,
  0fail/error/duplicates; exact14priorartifactskipIDs authenticated. All59 audit
  modules3924cases executed/passed. Same788source/emptyindex; noobserver.
  All64 canonicalnativechildren0exit,empty stderr,noTimeout/unraisables;
  36emitdirectsource/hash and28inherit admitted canonical environment.
  Fresh final10sessions220originalfinalizers allcreator/returned, pools empty,
  oneGCcallback/maxdepth1;12×128Fonts pressure released/noerrors. All306logs,
  90sidecarroundtrips,54advisories,144cancel/retrypaths,621fixtures,270Tk/GTKviews,
  27criticalTkfocus and90reports/fivebundles70files authenticated. Rootviewed5PNGs;
  fresh9 actualGTKTab cases revealownercheckbox in3steps, gatesunchanged.
  Pass20 remains provenance, not pass21 runtime acceptance.
- BW-P21-RETENTION — DONE: independent final evidence review PASS; root then
  re-read all1463 review hashes and sealed167 retained files/17rawstreams.
  Independent post-seal readback authenticates exactmanifestmembership, all788
  current/finalarchived and779startingarchived inputs,171workingstage entries,
  58duplicate source files archive-resolved,621fixtures/70reports/5captures.
  Existingcheckpoint preserved;0overwrites, indexempty, gitdiffcheck PASS.
  ManifestSHA 0f9917ef86d24baacdded465c6bf9e87d0f021a72d85acab9106fd28af1baf64.
  Evidence docs/evidence/bug-audit-20261017-pass21/; sealed primary/receipts and
  SHA256SUMS retained. Rootpostseal receipt [pass21 retention readback](pass21-retention-readback.json).
  Working /tmp/pass21-primary remains; no local verification remains pending.
- BW-P21-HISTORICAL — BLOCKED: pass19's two uncanceled native aborts remain
  unattributed. Current fixed ownership/full-gate results do not identify the
  original creator/cause. Pass18 GTK latency, pass16 loop incident, pass8 SIGTERM
  attribution and pass9 original timing limits remain as recorded in pass20
  and their immutable audit evidence. Remaining acceptance: evidenced incident
  reconciliation. Next action inspect the original retained traces and obtain
  missing platform incident records; current passing tests are not attribution.
- BW-P21-PLATFORMS — NOT RUN/BLOCKED: Python3.11/live-bookworm, ISO/QEMU,
  native Windows, firmware, physical reconnect/readback and hardware. Actual
  current execution is Python3.12.3/private72DPI/fake devices only; fresh lookup
  finds no python3.11. Remaining acceptance: prescribed actual final-source and
  artifact receipts on each required platform. Next action use separately
  authorized disposable isolated workers/platform sessions under docs/ci.md
  and docs/remote-development.md, without host disks or physical unattended-PC
  changes. Hosted CI is reserved for the final public candidate; this audit
  does not authorize hosting, guests, network login or publication.
- BW-P21-COMMIT — PENDING: commit/push only after required acceptance passes;
  a discovery commit requires safety: prefix. Publication separately authorized.
  No commit, push or deployed state is claimed. No approval question is needed
  for saving the local verified work and blocked checks.
- Handoff: [pass21 README](../../docs/evidence/bug-audit-20261017-pass21/README.md).
  Repo/ref/worktree/date/author are common to all P21 items above. Final local
  evidence and retention receipts live under its primary/, with independent
  reviews in discovery/, ui/ and runner/. Historical/platform reconciliation
  remains the next qualification action; local retention is authenticated.



## BW-BUG-AUDIT-20261017-PASS20 — LOCAL VERIFIED / QUALIFICATION BLOCKED

- Date/author:2026-10-17 / Codex; checkpoint19:49 UTC. All items below share
  repo BeamoTech/beamo-wipe, branch fix/safety-audit-20261015, HEAD
  35107a8d1a701093eac876a58ab4efd50e291673, worktree `/root/dev/Beamo Wipe`.
  Local uncommitted source; prior dirty work preserved; index empty. No push,
  hosted CI, guest, device, firmware, host-settings or publication action.
- Fixed and locally verified: mounted generic dm/whitespace TYPE uncertainty;
  audio constructor/start/acceptance interruption ownership; complete Tk graph,
  partial-constructor/adoption/startup/run teardown, exact peer-preserving traces,
  creator-thread native retirement, Image preinit state and closed callbacks.
  Original destructors/tracebacks/assertions preserved; product GC modes and
  thresholds unchanged (one owner-only GC-stop callback is added).
- Source779 inputs:768 starting inputs unchanged,3 runtime files changed
  (audio_jobs.py,discover.py,ui/tk_wizard.py),8 new canonical modules/149cases.
  Start771 equals pass19 final. RuntimeSHA
  c3a9b4c2145e86203eb7669e5073b0fb7de0a932eb2920b5b881c58fba6af2aa;
  freezeSHA bc83136ee6bd52c8ef4c80206c9b80b958845f839546eb57d8d518263d59ca04.
- Original exact149 canonical replay on authenticated58 starting src:88FAIL
  (86AssertionError+2controlledRuntimeError),61controls,0errors/skips. Final
  localized663PASS; native/busy/collection106PASS. Independent exact11-input
  source review and all779 source/archive/diff readback PASS.
- Final fresh9 local phases PASS: lint/types,preview,negative safety,Go1.26.8
  version/race/vet/350000fuzz/actualWindowsPE32+crossbuild, main9907PASS and
  separateOrca1PASS. Combined9908PASS14artifactskips,0fail/error/duplicates.
  All50 retained audit modules3705cases ran/pass. Two generatedliveconfig and
  12manufacturingISO skips match exact priorIDs; crossbuild is notnativeWindows.
- All53 canonical nativechildren0exit/emptystderr/noTimeout/unraisables. Fresh
  final10sessions220originalfinalizers allcreator/returned; pools empty,oneGC
  callback,maxdepth1;12x128Fonts pressure allreleased,0errors. Source3.12.3only.
- Fresh artifact campaigns PASS:306short/actual-large logs,90evidence roundtrips,
  54advisory traces,144cancel/retrypaths,621fixtures including288cancelfiles;
  270Tk/GTKviews/27criticalTkfocus,90reportvariants/fivebundles70files. Full
  hash/manifest/archive readback PASS. Root viewedall5PNGs; GTKintrocheckbox
  belowfold concern resolved9actualnativeTabcases:3steps/fullvisibility/unchanged
  authorization ineachlanguage/textsize. No native application effects observed.
- Failed history retained: C6 final lint OptionalCanvas failure; C7 main
  9901PASS1FAIL14skips(_nav fakecontroller lacks_ui_dead); earlier private
  wrong-source134abort INVALID acceptance, constructor/Fontidentity/collectibility
  failures and corrected controls allpreserved. No failure relabeledpass.
- Evidence helper failure retained/corrected: two exclusive-created silent logs
  have sub-ms kernelmtime beforewallstart, reproduced50/50emptyfiles. Onlyknown
  silent-phase freshness check nowuses previousphase end/currentend with exact
  exclusivecreate/source receipts. Product/tests/gateresults unchanged. Existing
  TODO lintwarning is unchanged placeholderregex falsepositive, source-traced.
- BW-P20-RETENTION — DONE: independent finalreview PASS, all380 retainedfile
  hashes and36 rawstreams independently reread after retention, all779 final
  archived/current inputs match;621runnerfixtures/70reports/5captures retained.
  Existingcheckpoint preserved;116 duplicate sourcefiles archive-indexed,6unique
  metadata files preserved;0overwrites/indexempty. ManifestSHA b590d9222d8cde050747ff707bed82281015b7029be3d5f860206d73c52a74cc.
  Record primary/retention-verification.json and SHA256SUMS under pass20 evidence.
  Workingstage /tmp/pass20-primary retained. No local verification remains pending.
- BW-P20-HISTORICAL — BLOCKED: pass19's two uncanceled aborts stillunattributed;
  current ownership fixes/pass do not establish exact originalcreator/cause.
  Pass18 GTKlatency/pass16loop/pass8SIGTERM/pass9originaltrace limits retained.
  Remaining acceptance: evidenced attribution/reconciliation. Next action inspect
  original immutable logs/platform incident evidence; exact missing records may
  require external evidence. Prior audit directories/records preserve details.
- BW-P20-PLATFORMS — NOT RUN/BLOCKED: Python3.11/livebookworm,ISO/QEMU,native
  Windows,firmware,physical reconnect/readback/hardware. Remaining acceptance is
  prescribed actualplatform/worker evidence for finalsource/artifacts. Nextaction
  separately authorize disposable isolated workers/platform sessions under
  docs/ci.md and docs/remote-development.md; neveruse unattendedhost devices.
- BW-P20-COMMIT — PENDING: commit/push onlyafter everyrequired acceptance passes;
  discoverycommit needs safety: prefix. Publication separatelyauthorized. No
  current approval question is required to preserve and report these limits.
- Evidence/handoff [pass20 README](../../docs/evidence/bug-audit-20261017-pass20/README.md),
  exactsource/proof/gate/campaign/visual receipts in its primary/ and independent
  reviews in runner-boot/ and tk-lifetime/. Next action is historical evidence reconciliation and prescribed isolated-platform
  qualification; task remains blocked rather than marked complete.


## BW-BUG-AUDIT-20261017-PASS19 — BLOCKED (proved fixes; final gate and native asset lifetime fail)

- Date/author: 2026-10-17 / Codex; final checkpoint17:00 UTC. Request: another
  comprehensive pass. Repo BeamoTech/beamo-wipe; worktree `/root/dev/Beamo Wipe`;
  branch `fix/safety-audit-20261015`; HEAD
  `35107a8d1a701093eac876a58ab4efd50e291673`. All pre-existing dirty work
  preserved, index empty. Local source only; no commit/push/hosted CI/release.
- Fixed locally: discovery retains unresolved bcache/descendant filesystem and
  duplicate-holder evidence, checks contradictory transitive parents, preserves
  established mounted-error category. Tk retires its two exact owned variable
  traces. Proved fixture corrections release/settle private audio on first
  failure and retire only independent peer trace after assertions. All301/24
  original assertions and both60ms bounds preserved;1 settlement assert added.
- Source:766 start inputs exactly equal pass18 final;771 final,4 existing
  changed (discover.py, ui/tk_wizard.py, tests/test_accessible_runtime.py,
  test_checkrow_trace_lifetime_pass18.py),5 new canonical modules/214 cases;
  other762 start inputs unchanged. Runtime SHA256
  `a69d8d2d8199b71a28f5f5280bad6d4bb13f46211d0f5e68a6f1d13d99c9460b`.
  Exact9-input independent review, source/archive/diff readback PASS. Retained
  audit modules42/3556 cases; this is not a claim all ran in aborted final gate.
- Proof: exact final214 canonical cases+8 fixture probes replayed privately on
  starting source produce118 AssertionError failures/104 controls,0 errors,
  skips/deselections. Shared source never restored. Current focused329PASS;
  fresh baseline3522PASS. Original staged proofs and rejected hypotheses kept.
- Completed final phases: lint/types, preview, negative boot guard, Go1.26.8
  version/race/vet/350000 fuzz and actual PE32+ AMD64 crossbuild PASS on exact
  final771. Crossbuild does not satisfy native Windows acceptance.
- FAILED full phase1 with timing observer: main fatal Python Aborted/GC on
  audio worker, no main JUnit; Orca1PASS. Proved global PYTEST_PLUGINS breaks
  private child pytest imports (samechild exit1/no JUnit vs exit0/JUnit).
- FAILED canonical full phase2 without observer/plugin setting:7 visible early
  failure glyphs then same fatal GC/audio path, no main JUnit; Orca1PASS. No
  cancellation of either full phase. Exact native abort cause still UNEXPLAINED.
  Observer import defect cannot explain the second run. Both histories retained.
- Diagnostics: both shortened prefixes1061 actual JUnit PASS,8711 deliberately
  deselected; earlier1062 was pre-Orca selection count and is corrected in
  prefix-count-clarification.json. They release later items and are not a full
  collection reproduction. Full collection --maxfail1 then gives477PASS/1FAIL:
  test_audio_launch_ownership_pass14.py::test_start_error_after_spawn_never_leaves_a_competing_worker[False-False-True].
  next_entered.wait1 fails; final join2 fails; immediate thread snapshot locates
  live worker in tkinter/font.py:121 __del__ under Event.wait. Font creator in
  original full run remains unassigned; six later glyph IDs unconfirmed.
- BW-P19-TK-ASSET-LIFETIME — BLOCKED, proved/unfixed. Actual full constructor→
  run_tk→actual mainloop→supported teardown proof8 gives2 AssertionFAIL/6controls,
  0errors/skips/parenttimeouts. For normal and controlled exception routes,
  no outer owner leaves wizard-created fonts for later worker finalization;
  IDs match that child's constructor. Collector stuck2s, only owned child
  exits91. Retained-owner/live-input/peer/repeated controls pass. This proves
  ownership gap, not exact SIGABRT cause. No speculative Font neutralization,
  global GC change, traceback clearing or native-asset product fix applied.
- Exact next action for asset blocker: use retained owned normal/exception proof
  and source ownership graph to implement complete deterministic UI-thread
  release across normal exit, propagated failure and retained callbacks/worker
  references; preserve peer traces, live UI, return/exception semantics. A
  normal-only run_tk finally ui=None+gc is insufficient while exception frames
  retain self. Prove correction on private source, then focused tests, fresh
  independent review and all applicable full local gates on exact final bytes.
  No additional user approval is needed for safe fake-device diagnosis; do not
  start physical/guest/publication work without its separate authority.
- Extra Font provenance observer changed GC pressure and passed relevant region
  without reproduction. Root deliberately stopped it: SIGINT16:56:14 UTC was
  ignored (observed mask); exact PID/start/owned ancestry revalidated, SIGTERM
  16:57:22.335849 UTC, exit143, zero direct children. CANCELED/NOT ACCEPTANCE,
  no final JUnit. Explicit intent/signal receipts retained. This is separate
  from both uncanceled aborts and old pass8 unattributed SIGTERM.
- BW-P19-FINAL-ARTIFACTS — HELD/NOT RUN: prepared runner306 short/large cases,
  90 evidence roundtrips/54 advisory traces,144 cancellation paths,270 geometry
  views and90 report checks. Zero fresh campaign fixtures/reports/screenshots;
  no earlier campaign evidence reused. After canonical main+Orca pass, run
  prepared serial scripts, authenticate every artifact and view all5 PNGs.
- BW-P19-QUALIFICATION — PENDING: original fail/fix/source review recorded;
  native asset correction, canonical plain gate, final campaigns/readback and
  every applicable acceptance still required. No commit/push until gates pass;
  eventual disk-selection commit must use safety: prefix. No release authority.
- Retained historical blockers: pass18 original74.932779ms first GTK click;
  pass16 loop incident review; pass8 SIGTERM attribution; pass9 original timing
  trace. Fixture cleanup fixes do not explain those incidents. ISO/QEMU/native
  Windows/physical reconnect/firmware/hardware NOT RUN/BLOCKED under current
  environment; no physical media/host settings/guest changed.
- Durable evidence: docs/evidence/bug-audit-20261017-pass19/README.md and
  primary/{source-freeze,source-artifact-verification,native-asset-original-review}.json;
  complete failed logs/JUnit/JSONL/binary in raw-evidence.tar.gz plus exact hash
  index and SHA256SUMS. Working staging /tmp/pass19-primary and /tmp/pass19-ui
  retained. Initial/mid checkpoints preserved. Final retention/readback receipt
  records actual limits; pending checks are not passes.
- Final17:02 UTC readback PASS: all197 retained manifest files,29 archived raw
  streams and771 current source inputs authenticated; index empty. Manifest
  SHA25624f5954b7858bfc58f341a2d56a37616a0e9d4a4d092805c9422cacc655f0fda.
  Eight completed phases remain PASS; canonical phase remains FAILED. No owned
  test process remains. Full log/asset proof/native/canceled/unrun distinctions
  match final-retained-verification.json. Initial archive-lookup verifier
  mistake (small logs remain plain) was corrected and recorded; no bytes lost.


## BW-BUG-AUDIT-20261017-PASS18 — BLOCKED (three proved fixes; GTK latency gate failed)

- Date/author: 2026-10-17 / Codex. Request: another comprehensive pass.
- Repo/worktree: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`; branch
  `fix/safety-audit-20261015`; HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Local fixes: discovery retains pathless hardware alias bridges and candidate
  uncertainty as exclusion evidence; curses requires an enabled action in the
  displayed frame before Enter; destroyed Tk checkbox rows retire exactly their
  owned variable trace. Shared fail-closed gates and all peer observers remain.
- Source: 762 starting inputs exactly match pass17; 766 final inputs; exactly
  three runtime files changed, four new modules / 332 cases. Other 759 starting
  inputs and all prior dirty work preserved. No tracked test changed; index empty.
  Runtime SHA256 `bebdb2425c6135dc79ad9dd37c89d4995173a8ffc8183edb4515cb1c726f89b7`.
  Changed files: `src/beamo_wipe/discover.py`, `ui/console_wizard.py`,
  `ui/tk_wizard.py`; exact module names/hashes in final freeze and peer receipt.
- Failing proof: final canonical 332 test bytes replayed privately on exact
  starting source yield 137 AssertionError failures / 195 controls, zero errors,
  skips or deselections. Shared source never restored. Independent seven-input
  peer review and complete source/archive/diff readback pass.
- Completed local checks: baseline 3,190 passes; fixed/adjacent 1,062 passes.
  Lint/types, preview, private boot-guard negative mutant, pinned Go 1.26.8
  race/vet/350,000 fuzz executions and actual PE32+ AMD64 test cross-build pass.
  Cross-build is not native Windows acceptance.
- FAILED canonical gate: main 9,543 passes / 14 image-only skips / one failure;
  separate Orca one pass. Combined 9,544 passes / 14 skips / one failure,
  zero errors/duplicate IDs. All 37 retained audit modules / 3,342 cases pass.
  `tests/test_accessible_runtime.py:1620` first sound-dialog click took
  74.932779 ms against unchanged 60 ms bound. Full failed logs/JUnit/binary/
  source freeze preserved before follow-up. No cancellation or blind retry.
- Diagnostic: one bounded four-test observational replay passes unchanged
  assertions; discovery on worker, pending poll returns promptly, barrier released
  and worker settled. This does not explain the earlier 74.9 ms delay. Host load/
  pressure sample cannot attribute it. No speculative product change.
- BW-P18-GTK-LATENCY — BLOCKED: remaining acceptance is an evidenced cause and
  correction (if warranted), affected original/fixed cases, refreshed source
  review and all applicable passing gates. Exact next action: use retained
  first-failure timestamps/trace with bounded native/Python observation to
  reproduce and distinguish construction/render, worker launch, native display
  waiting and scheduling. Do not raise timing limits or call a later pass an
  explanation. No owner permission is needed for fake-device diagnosis; native
  host/device/guest acceptance remains outside the authorized environment.
- BW-P18-GTK-FIXTURE — FIXED LOCALLY in pass19 (qualification blocked): source confirms first timing assertion precedes
  release-finally. Prove forced first-assertion failure cleanup, then include the
  timed click in existing try/finally and confirm owned-worker settlement before
  audio mocks retire. Preserve both 60 ms bounds and every closed-dialog check.
  This is failure cleanup, not an established cause of click latency.
- BW-P18-TK-FIXTURE — FIXED LOCALLY in pass19 (qualification blocked): independent peer observer in first new trace test
  captures its variable and may retain the interpreter. Exact next action: prove
  the harmless private Tk cycle, then retire only peer_token in finally after
  existing assertions/evidence, including old-source failing paths. Preserve
  product traces and callback error observers. This later fixture cannot explain
  the earlier GTK failure. This was the original pass18 status; pass19 proved
  and corrected both fixture cleanup gaps (exact proof/changed bytes above),
  while broader final qualification remains blocked.
- Held acceptance: fresh runner/cancellation/geometry/report campaigns NOT RUN
  because local gate failed; zero new campaign fixtures/reports/screenshots.
  Prepared scripts retained. Do not reuse pass17 campaign evidence for new bytes.
  User's stop-on-blocker instruction prevents continuing acceptance as if passed.
- Isolation: no-space interpreter plus eight immutable child-PATH guards;
  12 admission probes pass; two actual allowed offline SDK fixture listings;
  zero forbidden guarded fallbacks. Guards are not a universal OS sandbox.
  Canonical main/Orca alone concurrent; diagnostic followed their completion.
  Private 72-DPI X11; no real engine/physical target, loop acceptance, guest,
  native Windows execution or hosted job this pass.
- Historical blockers retained: pass16 native regular-file loop-probe incident
  review; pass8 original unexplained SIGTERM/exit143 attribution; pass9 original
  unavailable timing trace. This pass cannot explain the older events. ISO/QEMU,
  native Windows, physical reconnect, firmware and real-hardware acceptance remain
  NOT RUN/BLOCKED under unattended-host constraints and prescribed worker gates.
- Remaining final action after diagnosis/correction: refresh freeze/proofs/peer
  review for changed bytes, pass applicable canonical local gate, then execute
  prepared fake campaigns serially and authenticate all new artifacts. Qualify
  final public artifacts only on prescribed authorized workers/physical sessions.
- Source local/uncommitted. Nothing pushed, merged, deployed or released.
  No commit/push while requested acceptance remains blocked; eventual discovery/
  authorization commit must use `safety:`. Publication separately authorized.
- Durable result: `docs/evidence/bug-audit-20261017-pass18/README.md`, exact source,
  proof, failed-gate, diagnostic, cross-review and retention receipts/SHA256SUMS.
  Large raw logs/JUnit/binary compacted with byte index and checked readback.
  Prior checkpoints in `primary/checkpoint-history.md`. Working staging retained
  at `/tmp/pass18-primary` and `/tmp/pass18-ui`. No required work marked complete.


## BW-BUG-AUDIT-20261017-PASS17 — BLOCKED (four areas fixed; final local verification passes; historical/platform acceptance pending)

- Date/author: 2026-10-17 / Codex. Request: another comprehensive bug audit.
- Repo/worktree: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`; branch
  `fix/safety-audit-20261015`; HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Local outcome: four proved areas fixed in `discover.py`, `nwipe_runner.py`,
  `ui/console_wizard.py`, `ui/tk_wizard.py`. All inherited hardware candidates,
  physical duplicate context and malformed-WWN uncertainty remain exclusion
  evidence; meaningful parent IDs remain authoritative. Native no-erasure
  records require complete timestamp/severity provenance; raw guards retain
  negative contradictory context. Plain TTY discards pre-expiry typeahead and
  refuses unusable/real piped consent. Startup cancels only its owned callbacks.
- Source identity: 762 frozen inputs; runtime SHA256
  `b4e76a50ff6e9d376b6a56f7d1b469192dd4284347923ac1aca02254664bf423`.
  Exactly four runtime inputs changed from pass16; all other 750 starting inputs
  and earlier work preserved. Eight new modules add 1,247 cases; 33 retained
  modules contain 3,010 cases. No tracked fixture changed during this pass.
  Exact final 12-file peer review matches all four runtime/eight new test inputs.
- Proof: exact private starting-source replay of the final high-level modules
  gives 496 AssertionError failures / 739 controls, zero errors/skips. Twelve
  new helper-only controls deselected only on old source execute in the final
  gate. Original source never restored in the shared checkout. All 754 starting
  inputs, 33-module archive, incremental and cumulative patches read back exactly.
- Final local gate: nine phases exit 0; 9,213 unique Python/Orca passes / 14 same
  image-only skips, zero failure/error/duplicate IDs. All 3,010 retained audit
  cases pass. Lint/types, preview, private boot-guard negative mutation, pinned
  Go 1.26.8 race/vet/350,000 fuzz executions pass. Actual PE32+ AMD64 Windows test
  cross-build verified (9,021,440 bytes, SHA256 d05ac4db6463aa6d7f51188f3bcfcfb4891aeab549ab481843538114904a76d9);
  native Windows acceptance is NOT RUN. Skips remain two generated live-config
  and 12 manufacturing/ISO cases, not acceptance passes.
- Fresh final campaigns: 153 short comparisons and 153 actual >1MiB fake polls,
  90 authenticated evidence/export-readiness/recovery/tamper roundtrips,
  144 cancellation/retry cases, 270 Tk/GTK small-screen layouts and 90 report
  cases pass. All 27 critical Tk inputs fully visible; five actual PNGs viewed.
  All 621 runner fixtures (including 144 log/lock pairs) and 70 report files in
  five COMPLETE-authenticated bundles hash/read back exactly. Zero guarded native
  acquisitions or callback errors. Long body content intentionally scrolls.
- Runtime isolation: no-space interpreter and eight immutable rejecting PATH
  guards; 12 admission probes pass. Three actual SDK calls across baseline,
  failed candidate and final gate only list owned local fixture files offline.
  No forbidden PATH fallback. These guards are not a universal OS sandbox.
  Substantive final campaigns ran serially after canonical main/Orca finished.
  No real engine, physical target, loop acceptance, guest or hosted job this pass.
- Failed history retained: first full candidate failed three existing runner
  contradictions; 108 added cases proved the regression before correction.
  Root caught lost physical-context and malformed-WWN alternatives before final
  acceptance; separate failing proofs and corrected duplicate/console fixtures
  retained. Two imported-fixture F811 annotations preserve identical ASTs and
  assertions. One trailing documentation space stopped result authentication;
  corrected without changing any gate input, then authentication passed. Earlier
  statuses are preserved in `primary/checkpoint-history.md`, not counted as passes.
- Final source remains local/uncommitted; index empty. Nothing pushed, merged,
  deployed or released. Methods, claims, pins, argv and automation unchanged this
  pass. Eventual discovery/authorization commit must use the `safety:` prefix.
- Remaining acceptance/blockers: review pass16's native regular-file loop-probe
  incident; obtain/reconcile pass8's original unexplained SIGTERM/exit143 platform
  attribution and pass9's unavailable original failed timing trace. Later passes
  cannot explain those historical events. ISO/QEMU, native Windows, physical
  reconnect, firmware and real hardware acceptance remain NOT RUN/BLOCKED under
  the unattended-host constraints. This record grants no worker/device/release
  authorization. Do not claim those checks passed or commit/push before the
  applicable requested acceptance gates pass.
- Exact next action: review incident evidence and recover the missing platform
  signal/timing records; retain unresolved items if originals are unavailable.
  Qualify a final public candidate only on prescribed isolated workers and an
  explicitly authorized physical session. Publication remains separately authorized.
- Durable result/evidence: `docs/evidence/bug-audit-20261017-pass17/README.md`,
  source/gate/campaign/visual/readback receipts and SHA256SUMS. Exact bulky raw
  transcripts/JUnit/test binaries are compacted with byte indexes; starting inputs,
  final regression modules, runner fixtures and report bundles have checked archives.
  Working staging remains `/tmp/pass17-primary`, `/tmp/pass17-runner`, `/tmp/pass17-ui`.


## BW-BUG-AUDIT-20261017-PASS16 — BLOCKED (four bugs fixed locally; gates pass; incident and historical acceptance review pending)

- Date/author: 2026-10-17 / Codex. Request: another comprehensive audit pass.
- Repo/worktree: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`; branch
  `fix/safety-audit-20261015`; HEAD
  `35107a8d1a701093eac876a58ab4efd50e291673`.
- Outcome: four independently proved bug classes fixed in discover.py and
  ui/tk_wizard.py / ui/accessible_wizard.py: filtered physical duplicates could
  manufacture target uniqueness; optical cmdline fallback omitted physical
  competition; modal held Escape became a fresh parent action; destroyed Tk
  widgets left queued Tcl callback commands. Three new modules add 398 cases.
  Preserve all 27 prior local fixes, 22 prior modules / 1,365 cases and earlier
  evidence. Retained/new regressions: 1,763 cases in 25 untracked modules.
- Four existing fixtures corrected without deleting any assertion: mapped-draw
  readiness retains the 140 ms interval; two AST fixtures bind the actual shared
  guard; Tcl-only picker models its leaf hierarchy. Original assertion counts
  38 / 19 / 9 / 11 preserved, one readiness assertion added. New native fixtures
  set geometry before mapping and distinguish real fresh key timestamps.
- Source: 754 inputs frozen, 744 of 751 starting inputs unchanged. Only three
  runtime files and four existing fixtures changed; three new test inputs.
  Runtime SHA256 `008add544330133a4cf979d39327dae3ccfd341925cb897b8ca19c23f983d2ab`.
  Exact source/fixture patches, starting archive, 25-module test archive and
  original/final receipts retained. Three source peers approved exact assigned
  final bytes; primary independently verified all 58 source/static hashes.
- Proof: exact private starting-source replay of final 398 cases gives
  203 AssertionError failures / 195 controls, zero errors/skips: discovery159,
  modal18, explicit Tcl-bgerror26. Shared source never restored. Native Escape
  and callback/default-bgerror traces independently support the defects.
- Completed final local gate: nine phase exits 0, 7,966 unique passes / 14 same
  image-only skips, no failure/error/xfail/duplicate IDs; every 398 new and 1,365
  prior regression passes. Fresh main/Orca reports, pinned Go1.26.8 uncached
  race/vet/350,000 fuzz executions, preview/negative and actual Windows PE32+
  AMD64 cross-build verified. Native Windows acceptance remains NOT RUN.
- Fresh final campaigns: 153 short and 153 actual >1MiB fake polls, 90 authenticated
  evidence/export-readiness/recovery roundtrips, 144 cancellation/retry cases,
  270 Tk/GTK layouts, 90 report cases all pass. Zero campaign native acquisitions
  or callback errors. All 153 large logs / 90 evidence-sidecar pairs (333 files),
  70 report files and five actual PNGs independently authenticated/viewed;
  27 critical Tk inputs fully visible. Exact readback/retention verification passes.
- Failed/corrected history is preserved in evidence and checkpoint-history.md:
  initial baseline 1,676PASS/7focusFAIL; initial adjacency2,073PASS/8new-fixtureFAIL;
  type gate2errors; private-display/observer setup corrections; full space-bearing
  interpreter run23FAIL/7,942PASS/14skips plus1OrcaPASS. Same existing interpreter
  through a no-space alias fixes Linux shebang execution; 23 exact failed cases
  pass after that and the accurate Tcl leaf fixture. No assertion weakened.
- Boundary incident: invalid fake executable shebangs fell through to real tools.
  Public metadata reads and ordinary-file xorriso work occurred. Three native
  regular-file loop probes returned0 and reported attachments/ownership-checked
  cleanup. Empty fake bookkeeping was initially misread as zero real loops; that
  statement is corrected. Original loop IDs were not retained. Read-only follow-up
  found no matching fixture backings or remaining probe-prefix directories; no
  detach performed. This crossed the allowed loop-test boundary. No wipe engine
  or physical disk target was invoked. Review incident before acceptance.
- Final test orchestration rejects remote/privileged fallback. The single allowed
  actual SDK call only lists local files under a canonical private pytest tree
  with fresh config; credentials/telemetry/update checks disabled. Installed SDK
  source and independent peer confirm this; 12 intercepted guard cases and the
  actual offline test pass. Final forbidden fallback attempts: zero. No hosted
  CI, login, credential entry, external messages, commit, push, PR or release.
- One overstrict guard run was intentionally canceled: exact owned pytestPID36787
  ignored SIGINT03:21:42.296955UTC (inherited background disposition); root sent
  SIGTERM03:22:25.187569UTC. Wrapperexit1, no fresh main JUnit; stale prior report
  rejected. Tracked pytest/child exited. This is fully attributed and distinct
  from historical pass8. No auxiliary runtime campaign overlapped final gate.
- Remaining acceptance: review this incident/guard evidence; obtain attributable
  platform execution/signal evidence for pass8's06:29UTC SIGTERM/exit143 and the
  unavailable original pass9 failed timing trace. Later passes cannot explain
  those historical events. Exact next action: obtain/reconcile those records,
  review the incident, revalidate acceptance, then make a `safety:` commit/push
  only when every required acceptance criterion passes. Source remains local,
  uncommitted, index empty. No release authorization.
- Separate final-public ISO/QEMU/native Windows/hardware/firmware/physical
  reconnect qualification remains NOT RUN/BLOCKED. Follow existing qualification
  records and current AGENTS; an isolated authorized worker is required.
- Evidence/result: `docs/evidence/bug-audit-20261017-pass16/README.md`.
  All intermediate checkpoints preserved in `primary/checkpoint-history.md`.
- UPDATE 2026-11-15 17:14Z (Claude): incident review WRITTEN -> see
  BW-PASS16-INCIDENT-REVIEW-20261115 at the end of this file. Remaining
  PASS16 acceptance: pass8 SIGTERM evidence and pass9 trace (Jack-gated),
  publishing the review (local commit 86b39f76, not pushed).


## BW-BUG-AUDIT-20261016-PASS15 — BLOCKED (five new bugs fixed; local gates pass; historical acceptance evidence pending)

- Date/author: 2026-10-16/17 / Codex. Request: another comprehensive pass.
- Repository/worktree: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`.
  Branch `fix/safety-audit-20261015`;
  HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Outcome: five proved bug classes fixed in seven runtime files: omitted
  physical alias bridges, filtered same-path contradictions, empty-screen nested
  wheel routing, normalized UTF8 snapshot cap, and exact positive hidden-storage
  advisory records. Four new modules add 578 cases. All 22 prior fixes, 787 prior
  cases and three fixture updates are preserved. Total retained/new regressions:
  1,365 in 22 untracked modules. Safety-only context never supplies selectable
  disks or token peers. No method/argv/token/countdown/owner/pin/claim/launcher/
  build/publication changes. Future commit requires `safety:`.
- Final source: 751 frozen inputs; 740 other starting inputs unchanged.
  Runtime SHA256 `9f34e674c64184b4a7d36fb77498d8dee7ad71321bb979c1616b7cc1772be43a`.
  Complete/incremental patches, exact 22-module archive, original 58-source
  archive and receipts retained. Three source peers approved assigned final
  bytes; final discovery path-API review supersedes earlier snapshots. Primary
  independently inspected the union and complete accumulated diff.
- Proof: private original replay of 578 cases gives 298 intended failures /
  280 controls, zero errors/skips, all 58 starting hashes verified. Each failure
  attributed: 60 missing SafetyError and 238 AssertionError. Fresh baseline
  1,105 passed; adjacency 2,275 passed; malformed-path focused 473 passed.
  Final alias 288, duplicate 36, wheel 8, UTF8 roundtrip 30, runner 432 short +
  324 large, geometry 270 and report 90 cases passed. Zero native effects or
  callback errors; 27 critical controls fully visible; five native PNGs viewed;
  108 large and ten UTF8 fixtures authenticated.
- Failed/corrected history retained: initial wheel guard hit picker (542/574),
  moved to empty; early malformed-ID refusal (2264/2271), refined per-field
  safety context plus four controls; first full main 7,566 passed / one failed /
  14 skips caught a direct invalid-path exception. It now returns a fully empty
  unidentified result. Focused 473 and all final campaigns/gates repeated on
  the new freeze. Setup/import/selection and tail-vs-complete receipt mistakes
  distinguished. No relaxed test/gate, stop/kill or unexplained termination.
- Final applicable local gate: nine phases exit 0; 7,568 unique passes / 14 same
  image-only skips; zero failures/errors/xfails/duplicate IDs. All 578 new and
  787 prior regressions pass. Pinned Go 1.26.8 race/vet/350,000 fuzz executions
  pass. Actual Windows PE cross-build inspected (native acceptance not run),
  preview and 70 actual report bundle files authenticated. No auxiliary runtime
  campaign overlapped full pytest. Retention verification passes for exact
  source/tests/archives/index/diff; final artifact counts are in evidence README.
- State: local/uncommitted/index empty; no commit/push/PR/hosted CI/release.
  Effects use fake devices/processes, regular files, owned private X11/DBus.
  Evidence: `docs/evidence/bug-audit-20261016-pass15/README.md`, with original
  proofs, failed history, exact check commands and completed receipts.
- Remaining acceptance criteria: attributable pass8 SIGTERM sender/cause and
  pass9 failed timing evidence remain unavailable; later passing tests cannot
  explain them. Exact next action: obtain platform execution/signal evidence
  and attributable failed timing trace, revalidate acceptance, then make a
  `safety:` commit/push only when all required gates are satisfied.
  Separate final-public ISO/QEMU/native Windows/hardware/firmware/reconnect
  qualification remains NOT RUN/BLOCKED. Follow its existing qualification
  record and current AGENTS; publication needs separate explicit authorization.

## BW-BUG-AUDIT-20261016-PASS14 — BLOCKED (three new bugs fixed; local gates pass; historical acceptance evidence pending)

- Date/author: 2026-10-16 / Codex. Request: another comprehensive audit, continued.
- Repository/worktree: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`.
  Branch `fix/safety-audit-20261015`;
  HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Result: three proved defects fixed in audio_jobs.py, discover.py, safety.py
  and ui/tk_wizard.py. Mixed serial/WWN chains retain boot/mounted protection
  and final guard checks while preserving contrary anchor WWNs. A rejected
  audio thread launch cannot consume a replacement queue. Focused body controls
  are revealed after focus and final wrapping, preserving manual scroll,
  stale redraws, footer behavior and consent. No method/argv/token/countdown/
  owner/engine pin/claims/launcher/build/publication changes. Future commit
  must use `safety:` after acceptance.
- Preservation: all744 starting inputs matched;747 final inputs frozen.
  Four runtime files and one existing wheel fixture are the only changed
  starting paths;739 other starting inputs unchanged. Preserve19 prior fixes,
  15 prior modules/580 cases, two prior tracked fixtures and all earlier work.
  Three new modules/207 cases bring retained/new regressions to787 in18
  untracked modules. Wheel fixture settles native focus, checks overflow
  independent of offset, cleans setup errors and gives directional headroom;
  all38 assertions retained, with only the offset-dependent assertion replaced.
- Original proof: primary72-case fake public discovery has24 violations/48
  controls; event-only audio trace proves overlapping actions after rejected
  launch; original270-case native geometry has246PASS/24 clipped-focus FAIL.
  Primary privately restored58 exact starting source/static files, verified
  hashes and ran final207 tests:108 intended FAIL/99 controls,0 errors/skips.
  Alias72/96, audio8/2, UI28/1. Every failure independently attributed:
  24 expected missing SafetyError failures and84 AssertionErrors. Shared
  source never reverted. Three bounded delegates hit provider quota after
  source/proofs/preparation; primary independently validated and implemented.
  No final independent peer patch approval is claimed.
- Focused checks: baseline42 modules898PASS/0 skips; combined98 modules1645PASS;
  affected UI100PASS including10 startup cases, all normal exit. These checks
  precede annotation-only cleanup; final gate validates exact final bytes.
  Fresh558 fake discovery cases PASS/zero native acquisition. Runner150 short
  cases/450 method assessments,96 actual >1MiB fake polls including late Stop
  and1 explicit evidence-cap refusal PASS/zero mismatches.17 large fixtures
  authenticated. Final270 Tk/GTK geometry cases PASS/zero effects or callback
  errors;27 focused input/owner/token controls fully visible;3 exact final
  native PNGs independently viewed.
- Failed/corrected history retained: first focus repair202/207; five final
  wrapping failures fixed. Initial adjacency hung because an old fixture's
  setup assertion leaked a Tk root before cleanup;350ms native two-root trace
  proves thread-wide mainloop cause. Primary verified owned PID604704/cwd/JUnit,
  disabled core dumps and intentionally sent SIGABRT at21:39:56.670888UTC;
  exit134 is not a pass. This stop is fully attributed and distinct from pass8.
  Diagnostic90 cases88PASS/2FAIL; intermediate100 cases99PASS/1 directional
  setup FAIL; final100PASS. Two lint stops fixed an unused import and explicit
  optional types, without ignores or relaxed gates. Initial runner expectation
  exceeded intentional1MiB evidence cap; auxiliary control corrected, no runner
  source change. Python after_cancel geometry cleanup introduced54 fit errors;
  independent log review rejected provisional exit0. Tcl-only timer cancellation
  preserves bindings until normal destruction; strict final270 rerun PASS with
  zero callback errors, Traceback or bgerror. Original/provisional scripts,
  logs, receipts and checkpoint history retained.
- Final local gate: all9 phase exits0. Lint/types/security/shell, fake preview,
  negative safety, Go1.26.8 version/uncached race/vet, Windows AMD64 test
  cross-build,350000 fuzz executions and canonical separate private72DPI
  Orca/main sessions. Main6989PASS/14 expected skips527.49s; Orca1PASS59.445s.
  Combined6990 unique PASS,0 failure/error/xfail/duplicate IDs; all207 new and
  580 retained regressions PASS. Unchanged sound timing case PASS. Exact14 skip
  IDs/reasons match pass13:2 generated live-config and12 manufacturing-ISO
  checks; these are not image/native acceptance. No auxiliary runtime campaign
  overlapped full pytest. No applicable local check remains pending.
- Final aggregate runtime SHA256:
  `ebe614cd285be76d948e81c7f8a04be48240ba4a95a4baab9e3ba9e040197dbb`.
  Complete source patch SHA256:
  `f0aed7147f124a6b9195393de80d20aa170fbeb77b2ce97a3d83d2f3c7104cb0`.
- Artifacts:90 final-source report cases across3 methods/3 languages/5 count
  variants/2 log sizes PASS;70 bundle files/manifests authenticated, five actual
  owner/share/result/HTML bundles inspected. Preview185540 bytes retained/hashed.
  Windows PE32+AMD64 test binary8974848 bytes,
  SHA256 `6f58501de27f93649fe59e6ff2a84b4a089639a9b9ecb12fa2951ec8297f5089`;
  cross-compilation only, native acceptance false, binary outside git.
  All final owned campaigns exited normally.
- Durable evidence: `docs/evidence/bug-audit-20261016-pass14/README.md`.
  Retention PASS:747 frozen inputs,18 exact untracked modules,210 exact original
  artifacts,211 retained hashes including the initial verification receipt,
  matching source/fixture patches, empty index and clean diff whitespace.
  Exact originals compressed; native PNG/JSON/XML/Python bytes preserved.
  Readable transcript copies normalize trailing whitespace only.
- Remaining acceptance criteria/blockers: pass8 SIGTERM06:29UTC/exit143 sender
  and cause, plus pass9 failed timing attribution, remain unavailable. Later
  passing tests do not explain either. Exact next action: obtain platform
  execution/signal audit and an attributable failed timing trace, then revalidate
  acceptance before commit/push. Separate qualification record owns ISO/QEMU/
  native Windows/physical/firmware/reconnect NOT RUN / BLOCKED for a future
  public candidate; current AGENTS reserves hosted gates for that candidate.
- State: LOCAL UNCOMMITTED; index empty. No staging/push/PR/merge/release,
  hosted CI, native engine/inventory/device/USB, power/firmware, guest/loop/
  passthrough, credential access or external messaging. Shared guide absent;
  recorded owner continuation applies. Current task/AGENTS govern; notes
  grant no additional authority.

## BW-BUG-AUDIT-20261016-PASS13 — BLOCKED (three new bugs fixed; local gates pass; historical acceptance evidence pending)

- Date/author:2026-10-16/Codex. Request:another comprehensive audit.
- Repo/worktree/branch:BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; HEAD`35107a8d1a701093eac876a58ab4efd50e291673`.
- Result:three new proved defects fixed locally in discover.py and
  ui/tk_wizard.py; two new modules165regressions. Preserve16prior fixes,
  13prior modules415cases, two prior fixture updates and all earlier evidence.
  All742starting inputs matched; final744inputs frozen and verified.
- Fixes:EFI/UEFI name tokens prevent ordinary Benefits/Definitions from
  manufacturing OS-removal guidance; nativeTk input claimed once after actual
  rootMap then existing renderer restores intendedscreen focus; generalbody
  prose wheel routed only to currentcanvas, preserving nested/native/custom
  scrollers/footer/picker/focus/consent. Boot eligibility/exclusion, hardware
  identity/token/owner/countdown, method/argv, enginepin/claims/publication
  unchanged. Discovery edit requires future `safety:` commit after acceptance.
- Proof:before-edit classification16trace8wrong/8controls; nativeUI9cases
  4intendedFAIL/5controls. Primary privately restored all58exact starting
  source/static files, hashverified, final165cases60intendedFAIL/105controls,
  0errors/skips15.252s (classifier32/72,UI28/33). Shared source never reverted.
  Independent exact-hash source/test reviews approve final classifier/Tkdelta.
- Completed focused checks:primary733PASS/0skips; classifier104PASS plus
  adjacency644PASS/0skips and156freshfake namespace/mount/RO/duplicate/identity
  casesPASS/zero nativeacquisition. Runner686PASS/0skips across58modules;
  216freshlarge-logcases/648terminalpolls full/projection outcomes/checksagree,
  exactbytes unchanged. UI61PASS17.195s plus630adjacentPASS120.512s/0skips.
  Two unedited72DPI actual800/1600fullroot captures independently viewed and
  bytes/dimensions/geometry/focus/nativehit/yview/consent/teardown verified.
  Counts overlap fullgate. No speculative nestedtopology/Unicode/recoveryfix.
- Failed/setup history retained:originalnativecanvas gutter assumptionwrong
  (label coverspoint), correctedhit-tested proof passes intendedcontrols.
  FirstfixedUI53=42PASS/11FAIL:9focus failures exposed idle-before-map repair;
  exactorderingtrace proved rootMaplater; correctedMap→idle→claim→renderer.
  Two newfooterfixtures correctedparentonly, assertions unchanged;53then61PASS.
  Auxiliary XMLreview optionaltype/message assumptions and bundleSUMMARYfilename
  assumption corrected against actual traceback/schema; rawXML/source/artifacts
  unchanged, explanations/versions retained. Tk filehash label clarified against
  aggregate runtimehash; original note retained. No test/gate weakened.
- Final localgate:all9phase exits0, lint/types/security/shell, fakepreview,
  negative safety, Go1.26.8 version/uncached race/vet, WindowsAMD64 test
  crossbuild,350000countedfuzz and fullpytest canonical separateOrca/main72DPI
  sessions. Main6782PASS/14unchangedexpected image-onlyskips551.25s;
  Orca1PASS60.06s. Combined6783uniquePASS,0fail/error/xfail/duplicateIDs;
  new165+retained415allPASS; unchangedsoundtimingcasePASS. ExactskipIDs/reasons
  matchpass12. No auxiliary runtimecampaign overlapped fullpytest.
- Runtime source SHA256:
  `e7efbba20755ff7496533504259adb4ef63eb8fafc43b52fa6fabe148cf1297d`.
  Complete sourcepatch SHA256:
  `efd6dcdc0280453fda89748a64575c6c354bfd92f895dfa0040df52352eace0a`.
  Final-source90case reportmatrix3methods/3languages/5countvariants/2sizesPASS;
  70generatedfiles/manifests authenticated, fiveactualJSON/result/HTML/share
  bundles inspected. Fakepreview185540bytes hashed/retained. Windows actual
  PE32+AMD64 testbinary8974848bytes, hash6f58501de27f93649fe59e6ff2a84b4a089639a9b9ecb12fa2951ec8297f5089;
  crosscompileonly/nativefalse, binaryoutsidegit. Allownedjobs retired.
- Durable evidence:`docs/evidence/bug-audit-20261016-pass13/README.md`.
  RetentionPASS:744frozeninputs,15exact uncommittedtestmodules,137exactoriginal
  artifacts,141retainedartifacthashes including initialverificationreceipt;
  source/fixturepatchesmatch, emptyindex/diffcheck. No required applicablelocal
  check remains pending; historicalacceptance staysblocked.
- Remaining acceptance/blockers:originalpass8 SIGTERM sender/cause at06:29UTC
  andpass9 failedtimingattribution remain unavailable; laterpasses cannot
  establish either. Exactnextaction:obtain platform execution/signal audit and
  attributable failedtimingtrace, then revalidate acceptance beforecommit/push.
  Shared `/root/dev/AGENTS.md` absent; recordedownercontinuation applies.
- State:LOCAL UNCOMMITTED; no staging/push/PR/merge/release/hostedCI oractual
  engine/nativeinventory/device/USB/power/firmware/guest operation. Separate
  BW-BUG-AUDIT-20261015-QUALIFICATION remainsNOTRUN forfuturepubliccandidate:
  ISO/QEMU/nativeWindows/physical/firmware/reconnect acceptance. Source/evidence
  notes grant no authority; current task/projectguide govern.

## BW-BUG-AUDIT-20261016-PASS12 — BLOCKED (six new bugs fixed; local gates pass; historical acceptance evidence pending)

- Date/author: 2026-10-16 / Codex. Request: another comprehensive audit.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Result: six new proved bugs fixed locally in five application modules;
  four new modules contain200 regression cases. Ten existing pass8/pass10/
  pass11 fixes, nine prior modules/215cases and earlier evidence preserved.
  Starting738 inputs matched; final742 inputs frozen and verified.
- Proven fixes: prefixed Error Summary negative rows/delimiters cannot be
  ignored in favor of success; refused remembered sound output uses actual
  default and allows same-output retry; scrolled sound content keeps Stop/Close
  visible; native Tk startup focus accepts Escape; configured startup geometry
  centers windowed mode and keeps fullscreen origin0,0; graphical stall notices
  persist until stage/terminal transition with one-shot console/serial behavior.
  No discovery/selection/method/argv/authorization/claims/pin/publication change.
- Original proof before edits: runner101cases67FAIL/34controls; native fake
  output/input/rectangle and exact post-render fake-clock traces prove all5UI
  defects. Root independently restored exact58starting source/static files
  in a private import root and ran final200 cases:135intendedFAIL/65controls,
  0errors/skips,24.66s (runner67/34,sound52/26,stall8/3,Tk8/2). Shared source
  never reverted. Independent source/test reviews approve exact final hashes.
- Focused completed checks: discovery461PASS/0skips plus1455freshfakecases;
  runner372PASS/0skips; primary report/export/power/audio328PASS/0skips;
  all99newUIcasesPASS, actual800 selection88PASS; exact final-source90case
  report/bundle matrixPASS across3methods/3languages/5countvariants/2sizes,
  with70representative generated files authenticated. Six unedited72DPI
  800/1600 native captures independently viewed and checked for bytes,
  dimensions, focus, origin and owned teardown. Counts overlap final gate.
- Failed/setup history retained separately: first UI adjacency348PASS/2FAIL
  because two Tk cleanup mocks returned MagicMock screen dimensions; only
  1600/1000 integer inputs added, original injected exceptions/destroy assertions
  unchanged; affected module5PASS. First fullgate main6611PASS/6FAIL/14skips
  (592.36s), Orca1PASS (68.21s), all200newPASS and742hashesmatch. All6failures
  were headless FakeGtk display/monitor/scroller APIs missing before intended
  operations. Only fake APIs updated; independent review confirms all18 test/
  helper ASTs identical, timing/thread/cancel assertions intact. Full affected
  module19PASS/0skips. Exact firstgate logs/XML/freeze retained as initial-gate-*.
  Auxiliary matrix expectation/count assumptions and superseded imprecise
  capture labels remain retained; no assertions/thresholds/gates weakened.
- Final local gate: all9phase exits0: lint/types/security/shell, preview,
  negative safety, pinnedGo1.26.8 version/uncached race/vet, WindowsAMD64 test
  crossbuild,350000 countedfuzz and fulltests. Main6617PASS/14unchangedexpected
  image-only skips (512.33s); separateOrca1PASS (61.02s). Combined6618uniquePASS,
  0failures/errors/xfails/duplicateIDs; new200+retained215cases allPASS; unchanged
  sound timing casePASS. Exact skipIDs/reasons matchpass11. All742frozenhashes
  match; source/fixture patches and13uncommitted test modules authenticated.
- Runtime source SHA256:
  `2033156897c47190995f47499a87c761e4d9c7bc7a1124d0bafd91722ab3ec31`.
  Source patch SHA256:
  `9eda22fbc8d0a297160a7086d5d59e2e85042988429daa83063573ca8f37c4a7`.
  Generated fakepreview and report bundles retained/hashed. Windows test binary
  is PE32+AMD64,8,974,848bytes, hash6f58501de27f93649fe59e6ff2a84b4a089639a9b9ecb12fa2951ec8297f5089;
  crosscompile only, binary outsidegit. All owned jobs retired; index empty.
- Durable evidence and retention verification:
  `docs/evidence/bug-audit-20261016-pass12/README.md`.
  Final retentionPASS:742frozeninputs,13testmodules,194exactoriginalartifacts,
  198retainedartifacthashes, exactsource/fixturepatches, emptyindex/diffcheck.
  No required local check remains pending; historical acceptance staysblocked.
- Remaining acceptance/blockers: original pass8 SIGTERM sender/cause at06:29UTC
  and pass9 failed timing attribution remain unavailable. Passing later checks
  cannot establish those causes. Exact next action: obtain platform execution/
  signal audit and attributable failed timing trace, then revalidate acceptance
  before commit/push. Shared `/root/dev/AGENTS.md` remains absent; prior recorded
  owner continuation applies to local work under current project AGENTS.md.
- State: LOCAL UNCOMMITTED; no staging/push/PR/merge/release/hostedCI, actual
  engine/native inventory/device/USB/power/firmware/guest operation. Separate
  BW-BUG-AUDIT-20261015-QUALIFICATION remains NOT RUN for a future public
  candidate: ISO/QEMU/nativeWindows/physical/firmware/reconnect acceptance.

## BW-BUG-AUDIT-20261016-PASS11 — BLOCKED (four new bugs fixed; local gates pass; prior attribution pending)

- Date/author: 2026-10-16 / Codex. Request: another comprehensive bug audit.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; HEAD `35107a8d1a701093eac876a58ab4efd50e291673`.
- Result: four new proved defects fixed in nwipe_runner.py and
  ui/accessible_wizard.py; three new modules contain103 regression cases.
  Existing six pass8/pass10 fixes and six regression modules preserved byte-
  exactly except the two runtime files' approved additions. All735 starting
  inputs matched pass10; final738 inputs frozen and verified.
- Scope: three bounded discovery/safety, runner/recovery and UI/boot/build
  reviewers; primary report/export/privacy/diagnostic/integration review.
  Substantial test/GUI/CPU campaigns ran sequentially, with no auxiliary jobs
  alongside the final canonical separate Orca/main sessions.
- Proven fixes: modal key release now reaches existing held/repeat ledger;
  native startup focus makes Escape work with pointer outside; explicit monitor
  size/origin makes both GTK surfaces fullscreen on bare X11; normalized large-
  log relevance keeps prefixed summary rows/delimiters without changing raw
  records, terminal provenance, methods, argv, caps or progress order.
- Original evidence: input14 cases6FAIL/8controls; geometry8 at1600x1000:
  4FAIL/4controls, at800x600:3FAIL/5controls; runner81:25FAIL/56controls.
  Primary independently restored only two modules in a private import root,
  checked58 source/static hashes, and reproduced final103 cases35intendedFAIL/
  68controls,0errors/skips in14.15s. Shared source never reverted. Earlier95-
  case proof and exact checkpoint history retained separately.
- Completed focused checks: primary173PASS; discovery461PASS/0skip plus588 fake
  ownership/schema/boot/alias/duplicate cases; runner268PASS/0skip; final UI122
  PASS/0skip plus geometry8PASS at800. Four unedited72DPI full-root screenshots
  independently inspected; native dimensions/focus/hash/teardown verified.
  Report/evidence72-case matrix passes across3methods/3languages/four summary
  variants/both sizes, preserving full advisory payloads, outcome/verification,
  exact tail hashes and unchanged log bytes. Counts overlap final gate.
- Retained setup history: discovery initially lacked DISPLAY (458PASS/1setupFAIL/
  2skips); identical selection corrected461PASS under private72DPI Xvfb/D-Bus.
  UI fixture/import variants are retained and hash-disambiguated; no assertions,
  thresholds or gates weakened. Source reviews approve exact final hashes.
- Final local gate: main6417PASS/14expected image-only skips in530.31s;
  privateOrca1PASS in60.086s. Combined6418uniquePASS,0failures/errors/xfails/
  duplicate IDs; new103+retained112 cases allPASS; unchanged sound timing case
  PASS. All8phase exits0: lint/types/security/shell/developer-format, preview,
  negative safety, pinnedGo1.26.8 uncached race/vet/350000fuzz and full tests.
  All738 frozen hashes match; direct XML counts/source-patch hash agree.
- Runtime source SHA256:
  `70382edd3f47fba150187014901200bb35c1f76f46a74b4fc35f4fd327a8fb01`.
  Source patch and all9 uncommitted test-module archive contents match current
  bytes. Index empty; all owned jobs retired. Durable retention verification
  PASS:158 exact original artifacts,151 retained artifacts hashed; frozen files,
  archive contents and diff whitespace match. Evidence:
  `docs/evidence/bug-audit-20261016-pass11/README.md`.
- Remaining acceptance/blockers: original pass8 SIGTERM sender/cause and pass9
  timing attribution remain unavailable despite new passing checks. Exact next
  action: obtain platform execution/signal audit for original06:29UTC termination
  and an attributable failed timing trace before acceptance/commit/push. Passing
  reruns do not establish those causes. Shared `/root/dev/AGENTS.md` remains
  absent; recorded prior owner continue resolution applies to this local audit.
- State: LOCAL UNCOMMITTED; no staging/push/PR/merge/release/hosted CI or actual
  engine/native inventory/device/USB/power/firmware/guest operation. Separate
  BW-BUG-AUDIT-20261015-QUALIFICATION remains NOT RUN for future public candidate.
  Native Windows/ISO/QEMU/firmware/physical reconnect acceptance unperformed.

## BW-BUG-AUDIT-20261016-PASS10 — BLOCKED (four additional bugs fixed; local gates pass; prior attribution pending)

- Date/author:2026-10-16/Codex. Request:another comprehensive audit.
- Repo/worktree/branch:BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; HEAD`35107a8d1a701093eac876a58ab4efd50e291673`.
- Starts with pass8 source/test changes and pass8/pass9 evidence uncommitted;
  preserve all. Acceptance:prove bugs before minimal fixes/regressions,
  independent review, isolated applicable local gates, exact artifact review.
- Scope:fresh bounded source reviews across discovery/authorization,runner/
  recovery and UI/boot/build;primary report/evidence integration and measured
  GTK timing investigation. Run expensive suites sequentially to avoid
  repeating prior uncontrolled performance-test contention.
- Checkpoint:profile5PASS;actualGTK dialogconstructor4–6ms,worker submit<0.5ms
  measured wall/threadCPU/switchcounts. Earlier timing causes remain unattributed.
  Fresh discovery425PASS/0skip; known systemPython setupfailure retained.
- Proven/fixed locally:console inventory overlay hides diagnostic navigation,
  original22cases10FAIL/12controls,fixed107adjacentPASS; one visibility-state
  reset only. Runner fullscan CRstripping upgrades malformed completion banner
  tosuccess above1MiB,primary actualpoll small/large proof2falsepositives;
  original45cases13FAIL/32controls,fixed412adjacentPASS. Scanner now removes
  only terminalLF,preserving recordcontents and existing pass8 changes.
- Third finding fixed:accepted-radio reference and toggle guard restore visible
  choice on refused/exception/timeout/cancelled output changes,before reenabling
  volume/mute; no extra audio request; accepted success updates together,close
  clearsradio/ticket. ActualGTK original10cases8FAIL/2controls;fixed86adjacent
  PASS/final11PASS includingduplicate labels. Primary+independentreview approve.
- Combined exact-starting-source proof:52application module hashes matchpass9
  startingdirtysource;final78regressions32intendedFAIL/46controls,0errors/skips.
  Sharedsource never reverted. Primary initial fixedconsole trace had wrong
  case-sensitive footerliteral; retained and corrected to actualcanonicalcopy.
- Primary integration:98new+old uncommittedregressions PASS(6.24s);54actualfake
  process→runner→evidence→presentation cases PASS across3methods/3languages,
  LF/CRLF/doubleCR andbelow/above1MiB; exacttailhash+unchangedlogbytes checked.
  Final soundprofile5PASS. Initialthree-fix734inputfreeze retained separately.
- Initialthree-fix phases:lint/types/security/shell/format,preview,negative safety,
  pinnedGo1.26.8 uncachedrace/vet/350000fuzz allPASS sequentially. Fullmain
 6300PASS/14expectedimage skips(556.35s),privateOrca1PASS(71.908s),allphaseexit0.
  No auxiliary GUI/pytest/CPU campaigns ranalongside. JUnit6301uniquePASS,
  noerrors/failures/duplicateIDs,all78newcasesPASS;all734frozeninputs match.
  UnchangedGTKsoundtimingcasePASS. Runtimecode digest:
  `2f285ec1640cd4f9912d28d4c355264be072776b9faa854a3123bfa579a27d81`.
- Initialvisualcheckpoint:full-root72DPI fakeGTK capture showedonly
  parentwizard,despite mappedSoundDialog/state assertions. Visualacceptance FAILED;
  thisledtofourthprovenfixbelow. Genericbutton calls action thenrender,
  which explicitly presents/focusesparent; livekiosk startsappwithoutWM.
  Originalblacknative-window capture and correctedrootcapture retained under
  `/tmp/pass10-ui/`. Fourthbug nowproved:11nativeX11cases9intendedFAIL/2controls
  (parentcoversmodalandtakesfocus,closefocusroot,staleepochmodaluntiltick).
  Accessible-only helpers routefocus tovalidmodal,closeobsoletebefore render,
  restoreparentafterdestroy andguardappclose. Initial14+adjacent13=27PASS;
  Additionaldraftclosechildfocus2FAIL/1control proved;restoringcurrentarrival
  fixesit. Final87adjacentPASS including14newcases;independentsourcereview
  approved. Primary14finalcases on58hash-verifiedinitialthree-fixinputs:
  10intendedFAIL/4controls,0errors/skips. Actualroot72DPI repairedscreenshot
  nowvisiblyshowsrestoredSpeakers,failuretext,retry+closecontrols;X11proves
  modalabove+focused andchildstatusfocus. Ownedwindow/workerretired.
  One newcapturehelper usedGdkMonitor synthetic96DPI; retainedfailedassertion,
  correctedtoXserverphysicalscreenquery,72DPI verified;nosourceissue/retryblind.
- Finalfour-fix735inputs frozen;runtimeSHA
  `c0196a53381b5d3235b5f7cdd764d47b5ee074c2f684d18a26bb7c8183e8efcd`.
  Fullfinalmain6314PASS/14expectedimage-onlyskips(518.00s),privateOrca1PASS
  (66.067s),8localphaseexits0. JUnit6315uniquePASS/noerrors/failures/duplicates;
  all92pass10+20pass8casesPASS;unchangedsoundtimingcasePASS. All735hashesmatch.
  DirectindependentXMLcount/sourcepatchhash/indexchecksagree; exactsourcepatch
  and6testmodulesarchivecomparedbyte-for-byte. Initialthree-fixreceipts
  preservedwithinitial-threefix-prefix. NoauxiliaryGUI/testjobsalongside;
  allownedjobsretired. Durableevidenceverified:149exactoriginalartifacts,
  152retainedartifactshashed,735sourcehashes+6testmodulebytesmatch;
  gitindexempty/diffcheckPASS. READMEcontainsresult,proofs,limitsandnextaction.
- Blockers:historical pass8 SIGTERM attribution unavailable;pass9 timing
  variability remains an observation requiring attribution despite measured normal
  profile. Fourfixes local;finalintegrationgates PASS. Exactnextaction:obtain
  platformexecutionaudit/signalprovenance for original06:29UTC SIGTERM and
  attributable failedtimingtrace beforeacceptance/commit/push; no newpassing
  runprovestheircauses. Separate BW-BUG-AUDIT-20261015-QUALIFICATION remains
  NOTRUN;nohosted/ISO/native/physicalqualificationperformedorauthorizedhere.
- State:local only;no commit/push/PR/merge/release. Evidence destination:
  `docs/evidence/bug-audit-20261016-pass10/README.md`.

## BW-BUG-AUDIT-20261016-PASS9 — BLOCKED (final local gates pass; unexplained execution results)

- Date/author:2026-10-16/Codex. Request:another comprehensive bug audit.
- Repo/worktree/branch:BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; HEAD`35107a8d1a701093eac876a58ab4efd50e291673`.
- Result:no new proven defect or source/test edits. Existing pass8 fixes/tests
  preserved local uncommitted. Bounded discovery/safety, runner/recovery and
  UI/boot/build reviewers plus primary export/privacy/diagnostic/receipt review.
- Final gate:main6222PASS/14expected image-only skips(713.76s),privateOrca1PASS
  (118.16s),6223uniquePASS/no failures/errors/duplicate IDs; mandatoryGTK guard
  PASS. Lint/types/security/shell/format,preview,negative safety,Go1.26.8 race/
  vet/350000fuzz PASS. Source/test558frozen hashes match; all4pass8 hashes match.
  Runtime digest`be7d8d674e102743e61984ca60ba63c912c4b514d52dd755f243049f88562d5c`.
- Fresh evidence(overlapping):discovery589uniquePASS+195fake mutation/token
  cases;runner384PASS/41370exact projection comparisons;primary334PASS plus
  expanded export1102PASS/12image skips;202752report API calls/no exceptions.
  Independent original-source runner5FAIL/5controls;diagnostic3FAIL/7controls,
  fixed diagnostic104PASS. UI/boot215PASS;nine actual fake72DPI Tk screenshots.
- Failed auxiliary runs retained:shared AT-SPI missing-socket failure resolved
  by private runtime; sound-dialog click<60ms assertion misses76.45ms(original)
  and137.61ms(private623PASS/1FAIL/7isolated-X11 skips). Concurrent suites/Go
  compilation observed, but CPU causality not established. Exact timing case
  PASS in final full gate; after all jobs retired,private72DPI sound adjacency
  5PASS/0skips in0.70s. No thresholds/assertions/source changed. These passes do
  not explain earlier timings; no new product bug proved. Seven auxiliary
  X11 skips execute in main gate. Initial missing DISPLAY failures retained;
  corrected13operation-identity cases PASS. All failed/unrun evidence separated.
- Remaining acceptance/blockers:explain original pass8 SIGTERM using platform
  execution audit evidence(unavailable here),and auxiliary timing variation.
  Exact next action for timing:measured GTK constructor/show_all/submit wall and
  thread-CPU traces under controlled fake-only execution; no blind gate retry
  or speculative code fix. Acceptance/commit/push remain pending until resolved.
- Durable evidence:`docs/evidence/bug-audit-20261016-pass9/README.md`,raw archive,
  JUnit-derived final-summary.json,source-freeze.json,reviewer reports/scripts/
  transcripts/screenshots. Final diff/artifact review completed; no running jobs.
- State:LOCAL UNCOMMITTED,index empty;no push/PR/merge/deployment/release.
  No actual nwipe/native inventory/device/USB/host/guest action or hosted CI.
  Two lb-config and12manufacturing skips remain unrun; separate ISO/QEMU/native
  Windows/physical qualification item still applies. Shared guide absent; prior
  owner continue instruction remains applicable. This audit is no bug-free proof.

## BW-BUG-AUDIT-20261016-PASS8 — BLOCKED (local fixes verified; termination attribution pending)

- Date/author: 2026-10-16 / Codex. Request: another fresh comprehensive pass.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; clean baseline
  `35107a8d1a701093eac876a58ab4efd50e291673`.
- Scope: three bounded discovery/safety, engine/evidence, UI/boot/build reviews;
  primary independently audits persistence/privacy/report export/diagnostics/
  receipt boundaries, reviews every finding and final integration.
- Acceptance/next action: investigate and prove bugs before minimal edits and
  regression tests; exercise fake-only normal/malformed/permission/duplicate/
  concurrent/cancellation/retry/recovery paths; final applicable local gates,
  complete diff/artifact review; commit/push only after applicable gates pass.
- Proven primary finding: bounded diagnostic elapsed integer overflow and
  injected JSON decoder nesting exhaustion escape documented SafetyError.
  New10cases original3FAIL/7controls; fixed93adjacent PASS;476leaf mutations
  (7valid/469safe refusals) no unhandled exception. Narrow diagnostic_report.py
  catch normalizes OverflowError/RecursionError, without schema/outcome change.
- Runner finding fixed locally: bounded projection appended earlier progress
  after terminal Error Summary, changing explicit I/O advisory to unavailable.
  Original10cases5FAIL/5controls, fixed10PASS. Independent259adjacent/600order/
  6cap/4malformed cases PASS. Author650adjacent/45000completion+5000advisory
  comparisons PASS. Both fixes independently approved, no further finding.
- Parent exact-baseline proof20cases8FAIL/12controls, zero setup errors; fixed20
  PASS. All4frozen hashes match. Diagnostic independent140+109adjacent tests,
  entrypoint/boundary matrices PASS. Preference96regular-file observations PASS.
- Completed gates: lint/types/security/shell/preview/negative and pinnedGo1.26.8
  uncached race/vet/350000fuzz PASS. Replacement frozen-source main gate6222PASS/
  14expected image-only skips in495.62s; separateOrca1PASS64.20s. JUnit confirms
  6223unique passes/no failures/errors/duplicate IDs. Evidence directory:
  docs/evidence/bug-audit-20261016-pass8/. No hosted/platform qualification.
- Fresh checks so far: primary431baseline PASS; discovery542focused PASS plus
  756mutation/retry/concurrency cases, token/argv and900auth matrix PASS; UI654
  PASS and boot316PASS/2expected generated-config skips. Counts overlap.
- Harness history: one initial diagnostic object fixture exceeded16KiB; corrected
  before final original proof (not a product bug). Actual raw deepJSON refusals
  pass on this Python; recursion fault reproduction explicitly injected. Initial
  reviewer DISPLAY/strict fake-read harness issues retained and corrected.
- Full-gate interruption: first final main pytest stopped after5567 printed
  outcomes at06:29:29UTC with wrapper exit143, no main JUnit; privateOrcaPASS.
  Exact owned pytest357214/privateDbus357189 gone. Last-active candidate is
  test_tk_runtime::test_rebuilt_last_chance_rejects_old_erase_callback; code
  uses mocked begin_erase, no termination call. Own-service journal has no
  related lifecycle entries; cause/sender not established. This is NOT a pass.
  Preserve /tmp/beamo-pass8-interrupted-tests.txt and interrupted-orca.xml.
- Focused termination investigation:16neighbor cases,40actual repetitions and
  all311Tk runtime cases PASS under strace, all own pytest processes retired;
  no signal-send syscalls or delivered SIGTERM. Exact-source hashes unchanged.
  These results do not establish the original sender/cause. Owner answered on
  2026-10-16: "No, not knowingly" to stopping/canceling around06:29UTC. This
  does not identify the sender. Source fixes stay local until the unexplained
  result is resolved.
- Final replacement gate exited0; wrapper signal trace records normal exit.
  All four source/test hashes still match the frozen tested bytes. Final local
  diff/artifact review performed; regression source and safe boundaries preserved.
  Replacement success does not identify the first execution's SIGTERM sender.
- Blocker/remaining acceptance: attribute original06:29:29UTC exit143 using
  owner/platform cancellation or execution audit evidence; the user requires
  unexplained results resolved before completion. Owner did not knowingly
  cancel. No callable platform execution-audit tool is exposed; local kernel/
  audit-log/cgroup memory-event files are absent. Attribution requires platform
  execution audit evidence unavailable here. No further blind retry is needed.
- Exact next action: obtain cancellation/termination attribution; then reconcile
  evidence and recheck source hashes/current checkout. If no source/config change
  and all acceptance criteria satisfied, commit the four explicit implementation/
  test paths with safety: prefix; record actual SHA, commit evidence separately,
  and push only after checking automatic triggers. Do not release.
- State: both fixes/tests/evidence remain LOCAL UNCOMMITTED; index empty;
  HEAD35107a8d1a701093eac876a58ab4efd50e291673. No PASS8 push/merge/release.
  Durable evidence docs/evidence/bug-audit-20261016-pass8/README.md and
  final-summary.json; exact raw transcripts archived with checksums there.
  Separate ISO/native/physical candidate qualification remains NOT RUN.
- Limits: no actual nwipe/native inventory/disk/USB/guest/host action, ISO/QEMU,
  hosted CI/PR/publication. Separate candidate qualification remains unrun.

## BW-BUG-AUDIT-20261016-PASS7 — DONE (local acceptance and source push)

- Date/author: 2026-10-16 / Codex. Request: another fresh comprehensive pass.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; baseline
  `f102dfbe5a705fda10880fecc24626c7693c10f0`; implementation
  `de55b078514e2028a2a22633f1d7aa2941f9e0b6`, safety-prefixed commit pushed to origin.
- Outcome: fixed unchanged padded model/serial/WWN blocking report export, and
  verification receipts accepting mismatched skip/xfail kind counts. Only
  harmless hardware padding is normalized before existing strict validation;
  original safe Unicode model-to-generic-receipt behavior preserved. Paths,
  UUIDs, controls, protected identity and receipt schema/gates stay intact.
- Proof:75 new cases produce36 intended failures/39 passing controls, zero
  setup errors, on isolated exact baseline; corrected75 PASS. Original checkout
  never reverted; existing tests unchanged. All4 frozen hashes match committed
  source/test bytes. Runtime source digest
  `ff52fe2414436c9bec18cee235ee8a104fe16f567f7cd4237dabe62dcbdc0d42`.
- Final local gate: main6202PASS/14expected image-only skips (476.19s), private
  Orca1PASS =6203 unique passes; no failures/errors/duplicate IDs. Mandatory GTK
  result guardPASS. Corrected-source lint/types/security/shell/developer-format,
  preview, private negative mutation, pinned Go1.26.8 uncached race/vet/350000fuzz
  PASS. All skip reasons retained:2generated lb-config and12manufacturing ISO.
- Independent coverage: discovery648tests/454controlled sequence+retry/
  160concurrent observations; engine699tests/21600 completion projection cases/
  24readiness controls; corrected export731adjacent/1120helper-equivalence/
  240boundary cases, primary27controller roundtrips+27changed-scan refusals;
  receipt59adjacent/2268kind-count combinations. UI1359unique passes,
  build487PASS/2expectedskips; reviewer union1862PASS/2skips. Navigation54000
  events+54countdown detours;40concurrentfake sessions; primary5760malformed
  rendering/sharing calls with no unhandled exceptions. Overlaps not summed.
  Actual ./preview72DPI inspected by reviewer and primary; owned process retired.
- Draft history retained: first full integration2FAIL/6200PASS/14expected skips,
  private OrcaPASS. Discovery-parser reuse broke unchanged Unicode receipt
  contract. Focused2FAIL/3PASS proved it; narrow hardware-padding fix preserves
  original parser/display behavior. Existing tests unchanged; corrected80focused
  PASS and expanded independent sweep above. Earlier narrow reviewer approval
  superseded. Final replacement full frozen-source gate PASS as measured above.
- Setup history: initial reviewer DISPLAY/Chromium-PATH failures/skips resolved
  by private72DPI complete replacements/browser-case reruns; originals retained.
  Initial permission harness allowed predecessor read-only mount/cmdline probes;
  corrected fully fake harness reran PASS. Primary controller harness initially
  lacked preview mode; live tmpfs guard refused regular-file evidence directory
  before write; corrected explicit fake mode PASS, guard unchanged. No native
  lsblk inventory, actual nwipe, device/USB write, guest or host power action.
- Evidence: docs/evidence/bug-audit-20261016-pass7/README.md retains original and
  fixed proofs, failed draft gate, final raw logs/JUnit-derived skip list,
  independent matrices/scripts/reviews, screenshot, hashes and content manifest.
  A duplicate-skip suspicion was rejected with a real pytest call+teardown trace;
  duplicate outcome IDs are intentionally preserved, not silently deduplicated.
- State/remaining acceptance: no local audit blocker or further reproducible
  actionable finding remains in reviewed scope. Source pushed; no open PR,
  hosted run, merge/deployment/release. Documentation accompanies source; only
  docs changed after tested source freeze. Local acceptance is not a bug-free
  guarantee. No next action for this local pass; a selected public candidate
  needs separate exact-source ISO/QEMU/native/physical qualification below.
- Authorization: fake targets/process boundaries and ordinary temporary files
  only. No hosted/ISO/QEMU/native-platform/physical acceptance or publication
  authorized here. Current Blacksmith guidance applies, not legacy Cloud Build.
  Missing shared guide remains resolved by prior owner continue direction.

## BW-BUG-AUDIT-20261016-PASS6 — DONE (local acceptance and source push)

- Date/author: 2026-10-16 / Codex.
- Request: another fresh thorough comprehensive audit; prior evidence was
  baseline history, not proof for this pass. Three bounded reviewers rotated
  discovery/safety, persistence/report/privacy, UI/boot/build ownership; primary
  independently reviewed runner/progress/evidence and all fixes/original proofs.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; baseline
  `6bf8c54ce6b25dd21f8be730f705a54c2c8c3ff8`; implementation
  `ac6ed67c496090c26a9520d0244100ca371ce192`, committed with safety prefix and pushed to origin.
- Fixed: model-LF spoofed readiness could trigger premature SIGUSR1; sharing
  identifier/control collisions and UI-language restarts could corrupt valid
  results; malformed nested dictionary keys leaked private identifiers; later
  identifiers could re-redact inserted placeholders. Full timestamped readiness,
  validated machine controls/canonical presentation, scalar-only sharing leaves
  and single-pass escaped substitution fix these without touching original data.
  Method and verification prose keep intended redactions; outcomes parser strict.
- Proof/evidence: docs/evidence/bug-audit-20261016-pass6/README.md retains exact
  original/fixed cases, final logs/JUnit-derived skip list, reviews, matrices and
  scripts, preview screenshot, hashes and unsuccessful draft history. New180
  cases yield120 intended failures/60 controls on exact baseline; fixed180 PASS.
- Final local gate: main6127 PASS/14 expected image-only skips plus private
  Orca1 PASS =6128 unique passes; no errors/failures/duplicates. Mandatory GTK
  guard PASS. Lint/types/security/shell/preview/negative and pinned Go1.26.8
  uncached race/vet/350000 fuzz PASS. All9 tested hashes match committed bytes.
- Independent coverage: discovery415 +364 controlled cases; runner213/1176
  matrix plus189 primary; privacy482 adjacent/305 independent and1408 malformed
  core/118 nested-container/330 multisecret cases; UI955+358adjacent/242build
  and20000 navigation events, with2 generated lb-config skips classified.
  Overlapping counts are not summed as unique passes. Actual ./preview at72DPI
  inspected by reviewer and primary, owned subprocesses retired.
- Draft history: first complete integration FAILED1/6089pass/14skips because
  approved draft restored too much method prose. Existing pass37 test stayed
  unchanged. Method/scope redaction restored; collision tests check semantic
  controls and valid redacted prose. Cross-review then proved pre-existing
  placeholder re-scrubbing (24fail/12controls), fixed single-pass. Early
  replacement intentionally stopped on owned PID269626; missing-JUnit failure
  superseded, not a pass. Final replacement full frozen-source gate PASS above.
- Result/state: no further reproducible actionable local defect or blocker
  remains in reviewed scope. Source branch pushed; no open PR, hosted run,
  merge/deployment/release. Only evidence/handoff documentation changed after
  implementation; these artifacts accompany source. This is not proof of no bugs.
- Remaining acceptance/next action: none for local audit. A selected public
  candidate needs the separate exact-source ISO/QEMU/native/physical
  qualification item below; no guest/hosted/physical/publication authority here.
- Safety: fake targets/process boundaries, ordinary temporary files and private
  72-DPI sessions only. No real nwipe/device operation/guest/native inventory;
  current Blacksmith guidance applies, not legacy Cloud Build. Shared-guide
  absence remains resolved by prior owner continue direction. Logs /tmp/beamo-pass6-*.

## BW-BUG-AUDIT-20261015-PASS5 — DONE (local acceptance and source push)

- Date/author: 2026-10-15–16 / Codex.
- Request: another thorough and comprehensive pass after the completed
  continuous audit; prior passing evidence is baseline history, not new proof.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; clean baseline
  `604e72b3ae1fe1a2abdda08200b8f271cb5c675d` (implementation `af2b6e9`).
- Scope/acceptance: fresh source review of discovery/identity/authorization,
  runner/argv/progress/log/completion/cancel/retry, wizard/Tk/GTK/console/app,
  recovery/report/export/diagnostics and boot/build/compatibility. Prove any
  suspected defect before a minimal regression-backed fix; independent review;
  final frozen-source full local gates and artifact/diff inspection.
- Progress: read current guide/record and verified clean source. Three bounded
  reviewers resumed with rotated scopes; primary owns persistence/export/
  diagnostic integration and final independent verification.
- Proven findings this pass: falsey malformed `children` values accepted as
  empty topology (original regression fails; minimal fix now frozen);
  malformed findmnt bracket suffix trusted as a different source; embedded
  model newlines forging positive hidden-capacity/error-summary checks; stale
  import-time startup translations and hardcoded GTK status. Each reviewer
  saved a failing fake/isolated-label proof before authorized source edits.
- Additional proven fix: report mount cleanup skipped owned directory removal/
  descriptor close after lock-close or unmount I/O errors, and worker child
  close EIO skipped parent close. Original fake-only proofs fail3 cases;4
  regressions/controls now pass with independently reviewed nested-finally fixes.
- Final local acceptance PASS:59 new cases, exact-original38 intended failures/
 21 controls and fixed59 passes. Main5947 pass/14 expected image skips plus
  private Orca1 pass =5948 unique passes, no errors/failures or duplicate case
  IDs. Lint/types/security/shell/preview/negative and refreshed Go1.26.8
  uncached race/vet/350000 fuzz executions PASS. All20 frozen hashes match.
- Integration history:2 preliminary runs deliberately interrupted on exact
  owned pytest PIDs for final proven source variants; later integration run
  completed3 failed/5944 passed/14 skips from1 remaining short positive-header
  fixture and2 GTK tests selecting an unrelated global window. Original
  assertions retained; fixture corrections pass12 parser/60 ordered UI cases;
  replacement full frozen-source gate PASS above. Superseded runs are not passes.
- Evidence checkpoint: docs/evidence/bug-audit-20261015-pass5/README.md contains
  original proof, fixed cases, reviews, complete final logs, hashes and exact
  image skip reasons. Independent sweeps394 discovery,499 runner,1176 matrix,
 1203 UI plus31 resolved setup skips,380 parent persistence; overlapping counts.
- Source state: implementation `cdfe9fac6238c8fd3d867c9ef48c4ca3248facce` committed with safety prefix and
  pushed to origin after all applicable local gates passed. All20 frozen
  source/test hashes match committed bytes. No open PR or branch hosted run;
  no merge/deployment/release. Evidence/handoff are the only subsequent edits.
- Result: fresh bounded reviews and final complete local gate found no further
  reproducible actionable defect in authorized local scope. Local acceptance
  criteria passed; this is not an absolute proof of no bugs or image/hardware
  qualification. No unresolved local implementation blocker remains.
- Exact next action: no further local implementation fix required. Review the
  source/evidence if desired; any selected public candidate must follow the
  separate qualification item below. No PR/hosted run/release is part of this task.
- Constraints: fake fixtures only, isolated72-DPI Xvfb, no host/physical device
  operation, guest, hosted CI, PR, production publication or release. Current
  Blacksmith/project guidance applies; shared-guide absence remains resolved
  by prior owner continue direction. Image/native/physical qualification stays
  in the separate existing item below. Logs use `/tmp/beamo-pass5-*`; retain
  final evidence in repository before completion.

## BW-BUG-AUDIT-20261015-CONTINUOUS — DONE (local acceptance and source push)

- Date/author: 2026-10-15 / Codex.
- Request/goal: repeat comprehensive audit/fix passes until a fresh whole pass
  finds no further reproducible actionable defect in authorized safe local
  scope. Acceptance achieved after fixes, independent reviews, fresh source/
  fixture/matrix/actual-Tk checks and the final complete local gates. This is
  not an absolute proof of no bugs or image/hardware acceptance.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`. Baseline `20ae39a556ab961baf204e3108e6ebc93b695ac5`;
  implementation `af2b6e9c3d053b65e666d807a87207db14521cb2`, pushed to origin.
- Result/evidence: `docs/evidence/bug-audit-20261015-continuous/README.md` with
  exact-original failures, fixed regression transcript, final full gate logs,
  source/test hashes, independent review summaries, reproducible mutation/
  exploration scripts, and actual picker before/after screenshots. Evidence
  and this complete local handoff are retained alongside the implementation;
  final remote HEAD verification confirms their subsequent documentation push.
- Seven verified finding groups fixed: mounted aliases lost through malformed/
  hidden/type/flat-ancestry filtering; unrelated empty readers blocking recovery
  journals; diagnostic-directory substitution; completion overriding method
  counter contradictions; float-rounded malformed percentages falsely completing;
  stale concurrent runner telemetry publication; Tk comparison title mid-word
  wrapping. No method/argv/confirmation/claim/version/surface-boundary relaxation.
- Proof before fixes: private exact-baseline import tree yields67 intended
  failures /34 normal controls across101 new cases; fixed101 pass. Original
  checkout was never reverted or mutated. Every source change has a regression.
- Draft history retained: mounted-root draft missed hidden/flat observations and
  false loop/ram types; extra failing proofs drove effective mount reconciliation.
  Counter draft omitted syncing/retrying/blanking and was corrected after9
  failures against pinned engine semantics. An actual72-DPI fullscreen preview
  exposed the title bug after an early full run started;9 original layout cases
  failed, then passed after the one-line fill-X fix. That obsolete full run was
  deliberately interrupted on its exact owned pytest PID; its missing-JUnit
  failure is not a passing gate. Replacement final run passed after all changes.
- Final local gates: main pytest5,888 pass /14 image-only skips, private Orca1
  pass; combined5,889 unique passes, zero failures/errors. Mandatory GTK result
  guard passes. Lint/types/security/shell/developer-format, preview web/console/
  helper/JS, negative mutation, pinned Go1.26.8 uncached race/vet and350,000 parser
  fuzz executions pass. All12 changed source/test hashes match frozen and
  committed bytes. No source/tests changed after final freeze.
- Fresh no-new-findings evidence: discovery132-case graph matrix; runner1,176-
  case completion matrix and595-test sweep; recovery/report/diagnostics/export
 331-test sweep; primary100 fake wizard sessions/30,000 public actions/10 explicit
  fake starts preserved safety invariants;185 boot/build/compatibility cases.
  All4 isolated Tk startup cases passed. These overlap full tests; do not sum.
- Independent approvals: discovery/recovery216 cases; recovery/diagnostics88;
  final runner242 plus27 cancel/retry cases on hash2979312e...; final Tk UI524
  unique cases across main and supplementary runs (all11 initial dependency/
  isolated-X11 skips resolved). Reviewer summaries are labeled as summaries,
  not fabricated raw terminal transcripts. All temporary fixtures were fake.
- Resolved exploratory setup history: initial wizard harness keyword typo was
  corrected; two baseline fullscreen cases initially lacked isolated-X11 opt-in
  and later ran/passed. Expected missing-fake-device rdev notices are not live
  identity evidence. Existing TODO-regex warning/mypy notes are informational.
- Limits/current publication state: source branch pushed, unmerged, unreleased.
  No hosted CI/PR/ISO/guest/physical-device operation performed. T3 status/open
  worked but snapshot client errored again; no manual web inspection claimed.
  Repository browser regressions and actual Tk navigation passed separately.
  Owned preview HTTP server and Tk/Xvfb sessions were retired. Go native
  inventory override unset; this is not native Windows/hardware qualification.
- Remaining local acceptance/blockers: none. Exact next action, only for a
  selected public candidate, is the existing separate qualification item below.
  Report export can conservatively refuse unidentified/zero-capacity optional
  inventory; large-log recovery can remain indeterminate without retained
  completion evidence. These fail-closed limits are documented, not relaxed.
  Missing shared guide remains resolved by prior owner continue direction.

## BW-BUG-AUDIT-20261015-PASS2 — DONE (local fixes verified and pushed)

- Date/author: 2026-10-15 / Codex.
- Request: another thorough, comprehensive bug audit and regression pass.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`. Baseline `8a5dced72b044f22b8dee168f76a2ea882083124`;
  implementation `57ead7e4304f7f373a0c862ff36335c949f4cf7a`, pushed to origin.
- Result/evidence: `docs/evidence/bug-audit-20261015-pass2/README.md` is the
  durable report, with original failures, fixed regressions, final transcripts,
  19-file source/test SHA-256 manifest, independent descriptor review and a Tk
  preview screenshot. Committed bytes match final tested bytes.
- Completed scope: three bounded reviewers revisited discovery/identity,
  runner/progress/log/evidence/cancel/retry, recovery/reporting and boot/build.
  Primary reviewed wizard state/confirmation/stop/retry/shutdown, language/UI,
  packaging boundaries, independently proved every finding and reviewed all
  changes. Fake devices/process boundaries/files/firmware only.
- Fixed seven finding groups: retired recovery-directory ownership, obsolete
  report preference snapshots/destinations, lock replacement before exec,
  substituted/reused log inode evidence, delayed-start overwriting ambiguous
  ownership, missing translated uncertainty warnings, English-only inventory
  counts. Added 71 regression/lifecycle cases; existing fixtures retain their
  assertions and now retire actual regular-log descriptors.
- Proof: baseline-compatible regressions on a private exact-original import
  tree produce 44 intended failures / 19 passing controls; all 71 new fixed
  tests pass. Original checkout was never reverted or mutated for proof.
- Review history: an intermediate dev/inode-only log fix was rejected after
  immediate inode reuse falsely completed. Retained-FD protection resisted
  1,000 unlink/recreates, refused replacement evidence and retired the handle.
  A draft transfer leak was proved and fixed. Independent approval: 76 tests
  with zero surviving temporary-file descriptors, plus 20 adjacent cases.
- Final applicable local gates PASSED: main pytest 5,787 pass / 14 image-only
  skips; private Orca 1 pass; combined 5,788 pass, no failures. Mandatory GTK
  result guard passes. Lint/types/security/shell/format, web/console/helper/JS
  preview, negative mutation, Go 1.26.8 race/vet and 350,000 firmware-parser fuzz
  executions pass. Native inventory override unset. Frozen hashes rechecked
  after the full gate and against the committed tree; all 19 match.
- Focused overlapping evidence: 56 baseline, 273 wizard, 108 inventory/language,
  222 discovery/safety, 812 recovery/report/boot, and 494 affected runner cases
  pass. The initial display-less recovery GTK failure is historical, not a pass;
  corrected runs use private 72-DPI D-Bus/Xvfb. Actual `./preview` welcome screen
  inspected at 72 DPI with no clipping. T3 web snapshot client is unavailable;
  existing browser regression tests passed separately, no interactive web
  inspection claimed. Owned preview HTTP server was positively identified/stopped.
- Current state/remaining criteria: local audit acceptance complete; no local
  blocker. No PR, hosted CI, ISO, guest, device operation, deployment or release.
  Exact next action for a public candidate is the separate qualification item
  below. Do not infer release authority from this record. Shared-guide absence
  remains resolved by the owner's earlier continue instruction.
- Conservative behavior retained: large-log recovery can become indeterminate
  if an early completion marker lies outside authenticated retained suffix
  evidence. Recorded in the report; no false success or schema expansion.

## BW-BUG-AUDIT-20261015 — DONE (local source fixes verified and pushed)

- Date/author: 2026-10-15 / Codex.
- Resolution: owner instructed Codex to address the issue and continue on
  2026-10-15. Proceed under current project AGENTS.md without the unavailable
  shared guide; do not invent its contents. Initial stop is retained below
  as history, not an active blocker. Three bounded audit subagents started.
- Baseline history: system `python3 -m pytest` exited 1 because pytest was
  absent. Resolved with the documented `.venv-linux` development environment.
- Request: systematic bug audit and minimal proven fixes across wizard,
  discovery/classification/exclusion, command construction, progress,
  cancellation, completion verification, logs, boot, hardware compatibility,
  build pipeline and recovery. Use bounded subagents; independently validate
  results. Prove each bug before changing code; add regression tests.
- Repository: BeamoTech/beamo-wipe; worktree `/root/dev/Beamo Wipe`;
  branch `fix/safety-audit-20261015` (started from `main`);
  baseline `cad8ed397818bca09634be57cd8a46e0195690c2`;
  implementation `ff0a3da08e56c3fb38941be20e42db9553269f32`, pushed to origin.
- Completed: read current `AGENTS.md`, memory index, `pyproject.toml` and
  `scripts/test-all.sh`; confirmed initially clean checkout. Searched tracked
  and hidden workspace paths for an existing unfinished-work/backlog record;
  none found, so this is the canonical record.
- Resolved initial blocker/evidence: `AGENTS.md` requires reading `~/dev/AGENTS.md`;
  `cat /root/dev/AGENTS.md` reports “No such file or directory” and
  `test -e /root/dev/AGENTS.md` exits 1. Shared checkout, cost, documentation
  and storage instructions are therefore unavailable. Current request says
  “Stop on any blocker.” At that initial stop, no implementation or delegated
  audit had started; the owner's subsequent continue instruction resolved it.
- Local acceptance completed: read applicable current instructions and relevant
  architecture/operations guidance; establish baseline; complete bounded
  reviews; reproduce suspected defects with failing tests or concrete traces;
  make minimal fixes; independently verify regressions and adjacent paths;
  run applicable full local gates and preview checks; inspect final diff.
  Commit/push occurred only after all applicable local gates passed and automatic
  CI trigger constraints were checked. No release is authorized.
- Current progress (2026-10-15): bounded reviews completed across discovery,
  safety/methods, runner/progress/evidence, wizard transitions and shutdown,
  recovery/report export, live boot/kiosk, compatibility and build scripts.
  Discovery/safety review found no new proven defect (439 focused tests passed).
- Proven fixes, committed and pushed:
  - `progress.py`, French/German tables: nwipe SIGUSR1 reports job-wide
    `round_percent`, incorrectly labeled as a within-step percentage; secondary
    text also showed 100% before completion evidence. Labels now say overall
    and clamp telemetry to 99% until completion. Pinned upstream signal handler
    checked at https://github.com/martijnvanbrummelen/nwipe/blob/6082bde060091e66365d852a1877f2ee80c67105/src/nwipe.c#L1350.
    Final review also proved headline/step percentages diverged during the
    five-second throttle or raw regressions. `wizard.py` now shares the displayed
    monotonic job percentage; two actual-runner fake-log regressions cover it.
  - `session_recovery.py`: lock pathname replacement left ownership/cached
    quiescence attached to obsolete inodes. Validate named inode after flock
    and before cached-quiescence/journal writes; fail closed on replacement.
  - `nwipe_runner.py`: same replacement race at wipe-lock acquisition; verify
    named inode after flock and release descriptor on refusal. Final review
    also proved an unpublished descriptor leak on KeyboardInterrupt during
    acquisition. Cleanup now catches BaseException; 66 adjacent tests passed.
  - `engine_checks.py`: incomplete final records falsely passed hidden-storage
    or I/O checks. Incomplete logs cannot produce passing parsed checks;
    explicit failures/warnings remain.
- Independent reproduction: private original-source snapshot from HEAD plus
  the four new regression modules produced **14 failures / 4 passing normal
  controls**, exit 1, in `/tmp/beamo-audit-original-repro.txt`. No mutation of
  shared source was needed to reprove the original defects. All **18** pass
  on the fixed source (`/tmp/beamo-audit-regressions-final.txt`). Independent
  progress review passed 135 tests and 36 en/fr/de boundary/staleness cases.
- Completed checks: 294 wizard confirmation/refresh/stop/retry/shutdown tests;
  177 independent changed/adjacent tests; source/tests Ruff and mypy (52 files)
  pass; web/console/helper previews generated; 3 embedded-JS syntax tests pass.
  Subagent recovery audit: 797 passed / 8 GTK dependency skips before exposing
  system GTK to the venv. Subagent runner audit: 182 runner/progress/completion
  tests and 65 security/cancellation tests passed.
- Environment diagnostics: original full-suite attempt interrupted after
  1102 passed / 18 failed / 13 skipped. Failures traced to fixture shebangs
  containing the spaced venv path and subprocess Python lacking pytest.
  Use `/tmp/beamo-wipe-audit-python` (symlink to `.venv-linux`) on PATH;
  venv now exposes installed system GTK. All 28 affected CI-fixture tests
  pass after environment correction. This interrupted run is not a gate pass.
- Intermediate direct test-all runs were interrupted after the final
  cancellation cleanup change and then an accessibility-bus failure. The
  AT-SPI quick-zero external-client test passes alone (1 passed); a combined
  run's registry tried the removed `/run/user/0/at-spi/bus` socket after speech
  testing. Do not count these interrupted runs as passes. Use the repository's
  existing private runtime/session separation rather than changing tests.
- Passed final gate: `PATH=/tmp/beamo-wipe-audit-python/bin:$PATH
  BEAMO_GATE_CHILD=1 BEAMO_GATE_JUNIT=/tmp/beamo-audit-final.xml
  ./scripts/ci-hosted.sh tests`; output `/tmp/beamo-audit-final.txt` and
  JUnit `/tmp/beamo-audit-final.xml{,.orca.xml}`. This runs locally, skips only
  dependency installation, uses existing dependencies, and does not dispatch CI.
  Local lint, preview and private safety-negative phases passed. Lint's
  existing TODO warning matches the literal placeholder-detection regex in
  unchanged `release_manifest.py:40`, not an untracked task or source warning.
- Complete-run diagnostic: pytest 9.1.1 produced 5668 passed / 58 skipped /
  2 failures in missing-GTK import simulation; its importlib-based importorskip
  bypasses that simulation's builtin-import hook. Installed repository-pinned
  pytest 9.0.3; all 15 GTK dependency-boundary tests then passed unchanged.
  Installed prescribed Playwright 1.63.0/Chromium and QR decoder for broader
  local coverage; dependency preflight passed 33 tests. The full gate passed
  with these dependencies. No source/test assertions weakened for setup errors.
- Final results: full pytest 5694 passed / 36 skipped, plus one passed Orca test;
  Go 1.26.8 launcher supplement 23 passed, resolving 22 skips (one overlapping
  bootstrap test). Combined **5717 unique passed / 14 image-dependent skipped**;
  no failures. Mandatory GTK guard, lint/types, preview, safety mutation,
  Linux Go race tests and vet all passed. Native inventory override stayed unset.
- Durable evidence retained under
  `docs/evidence/bug-audit-20261015/README.md` with original reproduction,
  fixed regressions, source/test SHA-256 manifest and local gate transcripts.
- Browser limit: T3 preview initialized, but navigation/snapshot automation
  failed repeatedly; no successful visual browser inspection claimed.
- Exact next action: review the pushed source commit and retained evidence.
  No further local implementation fix is pending. Selecting a public candidate
  requires the separate image/native qualification item below. No PR was
  opened; GitHub branch run query returned no runs after the source push.
- Safety: fake devices only for local work; ISO/QEMU requires an authorized
  isolated worker. Physical-device operations remain prohibited by current
  project instructions. Follow current Blacksmith guidance, not historical
  Cloud Build/publisher instructions in the task baseline.
- Source/publish state: implementation/tests committed and pushed on the stated
  branch. This documentation records the verification after that push. No PR,
  merge, deployment or release occurred.

## BW-BUG-AUDIT-20261015-QUALIFICATION — NOT RUN (future public candidate)

- Date/author: 2026-10-15 / Codex.
- Repo/worktree/branch: BeamoTech/beamo-wipe; `/root/dev/Beamo Wipe`;
  `fix/safety-audit-20261015`; latest implementation
  `de55b078514e2028a2a22633f1d7aa2941f9e0b6` (prior audit implementations
  `ac6ed67c496090c26a9520d0244100ca371ce192`,
  `cdfe9fac6238c8fd3d867c9ef48c4ca3248facce`,
  `af2b6e9c3d053b65e666d807a87207db14521cb2`,
  `57ead7e4304f7f373a0c862ff36335c949f4cf7a` and
  `ff0a3da08e56c3fb38941be20e42db9553269f32` retained as history).
- Remaining acceptance: final-public-candidate exact-source Blacksmith ISO/QEMU
  and native Windows gates, plus applicable physical firmware/media acceptance.
  The 14 local skips need generated live-build config/manufacturing ISO bytes.
- Exact next action: when the owner selects a public candidate, qualify its
  exact final source through current Blacksmith guidance in `docs/ci.md` and
  retain all source/image receipts. Do not use legacy Cloud Build instructions.
- Blockers/approval: no public release authorized; no local guest authorized.
  Physical acceptance is blocked by unattended-host rules and needs the
  separately specified safe physical session. Local passing tests do not
  replace these gates. T3 interactive browser automation also remained unavailable;
  repository browser regressions passed, which is distinct evidence.
- Publication state: **NOT TESTED / NOT DEPLOYED** for ISO/QEMU/native Windows/
  physical acceptance. No hosted dispatch or publication performed.

## BW-READINESS-WORK-20261026 — LOCAL COMMITS VERIFIED / RELEASE GATES OPEN

- 2026-10-26 / Claude (Opus 5.5) for the owner's request to save everything
  that cannot be done here and complete the rest. Follows the readiness review
  BW-READINESS-REVIEW-20261026. Repo BeamoTech/beamo-wipe, branch
  `fix/release-readiness-20261026` from main `58c677f` (product bytes = tag
  v0.2.14 `9764d93`). Owned shared-object sparse clone (docs/evidence omitted)
  `C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`. Peer dirty work
  in the main checkout and PR93 untouched. State: committed locally; pushed only
  as a branch if noted below. No PR, no hosted CI, no tag, no release.
- Test environment: existing WSL distro (no /mnt/c by design) with owned copies
  `/home/beamo-qual/beamo-wipe-readiness-20261026` (work), `-red` (original
  runner), `-base` (pristine main archive), helpers
  `/home/beamo-qual/bwrt-readiness-20261026.sh` (private userns + tmpfs /tmp)
  and `bwrtx-...sh` (adds private 72 DPI Xvfb + D-Bus). Pre-existing environment
  failures reproduced identically on `-base`: tests needing `.git`
  (git rev-parse), tests reading docs/evidence, test_compat_story helper copy,
  ci_evidence gate runner, GTK sound-dialog layout under WSLg.

### Completed and verified locally (commit: evidence)

- `8872929` safety: runner holds a read-only, non-exclusive, CLOEXEC handle to
  the confirmed disk from before the final rediscovery until nwipe exits, so the
  kernel cannot hand its name to a swapped disk (nwipe 0.42 opens by name after
  scan/PRNG benchmark; verified its open flags have no O_EXCL). 15 new tests
  PASS; end-to-end case FAILS on the original runner (no handle at launch).
  176 runner-related modules rerun; only environment failures remain.
- `3ee29ed` image: troubleshoot entry = nomodeset safe video without
  memtest/noapic/nolapic/nosmp; GRUB Utilities submenu --unrestricted;
  ctrl-alt-del.target masked + CtrlAltDelBurstAction=none; kernel.sysrq=0;
  QEMU squashfs checks + new bios/uefi-troubleshoot-usb boot probes
  (BEAMO_WIPE_SAFE_VIDEO=1) + publisher inventory. Source tests PASS; ruff 0.9.2,
  mypy 2.1.0 (52 modules), shellcheck PASS. NEW QEMU PROBES/CHECKS UNRUN until
  the hosted KVM gate.
- `eaed93d` GPL: SOURCE.txt is a written offer (3 years, cost-only, via support
  URL); scripts/corresponding_source.py plans/fetches exact Debian sources from
  snapshot.debian.org + nwipe/Beamo tarballs with hash checks; THIRD_PARTY.md
  procedure + trademark/non-affiliation. Tests PASS (in-memory opener only).
- `6e149d8` docs: Secure Boot wording, boot card (helper order, Lenovo/Acer/
  Secured-core, SmartScreen, real screen order), SECURITY.md (private advisory,
  supported versions, no numeric SLA), boot-exclusion-signals refresh, claims
  (FAT32 second stick, SSD overwrite-only, no competitor comparison), version-
  neutral ci/release docs, BeamoTech URLs incl. helper EN/FR/DE.
- `ddf9b92` scripts/rescan_release_packages.py (published-release Debian
  security rescan). Ran 2026-10-26 on public v0.2.13 manifest sha256
  0f2796dc0cedd3e34c4a81e233b12c4662a6eb91a6b5aca7b54370d4afe85640 (matches
  sidecar; signature not checked in this informational run): 11 fixed issues
  missing in openssl 3.0.22-1~deb12u1, expat 2.5.0-1+deb12u4, brotli 1.0.9-2.
  Output in WSL `/home/beamo-qual/beamo-wipe-readiness-20261026-rescan/`.
- Further commits for copy changes and the manufacturing SOP/readback tool are
  listed in the checkpoint at the end of this entry.

### Cannot be done here — open items (ID, acceptance, next action, blocker)

- BW-RR-PHYS — BLOCKED (hardware; remote-only host). Run the Tier 3 matrix in
  docs/evidence/physical-acceptance-111 on dedicated hardware with the exact
  release image: BIOS, UEFI SB off/on with inspected db/dbx, vendor boot keys,
  troubleshoot (nomodeset) entry on real AMD/Intel/NVIDIA graphics, speech on
  real audio, USB2/3/C ports, lid/power, real erase of DISPOSABLE SATA and NVMe
  disks, boot-USB exclusion with a writable stick. Also a novice usability test
  with non-technical participants. Next: owner provides lab hardware/people.
- BW-RR-LEGAL — OWNER/COUNSEL. Review SOURCE.txt offer wording and 3-year
  retention; NOTICE "no warranty" for a paid consumer product (US/EU/UK) and
  whether an in-app terms/disclaimer screen is required before erasing; privacy
  policy for support/report data; "not a Blancco replacement" in README/NOTICE
  and the claims.md competitor rule; Debian trademark statement. No in-app
  legal screen was added without approved text.
- BW-RR-RELEASE — BLOCKED on PR93 + authority. v0.2.13 (latest) lacks the
  0.2.14 safety fixes and the 11 Debian fixes above; v0.2.14 cannot publish
  because check-release-ready.sh needs tag == main HEAD (now 58c677f). Next:
  resolve PR93's GTK segfault (peer-owned, run 40433850969), open a PR for this
  branch (triggers the hosted CI gate — owner authorization), merge, bump to
  0.2.15, tag at main HEAD, wait for exact-main push CI, dispatch release.yml,
  verify public bytes. Retain every gate; no bypass.
- BW-RR-GPL-ARCHIVE — OPEN. Produce and privately retain (with readback) the
  corresponding-source archive for v0.2.13 and every later release using
  scripts/corresponding_source.py. Blocked: several GB free space (C: ~1 GB)
  and an authorized private destination. Deciding whether release.yml should
  run it is an automation change needing owner authority.
- BW-RR-FIRMWARE — OWNER DECISION + ISO QUALIFICATION. Image ships no firmware
  (--firmware-* false, main only): amdgpu, Intel SOF audio, microcode absent.
  Decide on non-free-firmware packages (license review, size, THIRD_PARTY),
  then hosted ISO/QEMU and physical display/audio tests.
- BW-RR-TRIXIE — PLAN. Bookworm regular security support ended 2026-06; LTS to
  ~2028-06. Migrate to Debian 13 (kernel 6.12, Python 3.13, Tk/GTK requal) on an
  isolated build worker with full gates; new base digest pin.
- BW-RR-SHIM — MONITOR. Shipped shim 16.1 is signed only by Microsoft UEFI CA
  2011; firmware trusting only the 2023 CA (or a future revocation) will refuse
  it. Adopt a 2023-CA-signed Debian shim when available; repeat the Q12
  component inspection for the next release image (none exists for 0.2.14).
- BW-RR-SIGNING / BW-RR-ENV — OWNER. Move the Ed25519 release key from
  exportable Secret Manager to non-exportable KMS/HSM or offline custody with a
  backup; publish its fingerprint on an independent channel (support site).
  `production` environment has no required reviewer and admins can bypass;
  sole-maintainer policy decision. Authenticode-sign the Windows launcher
  (certificate purchase). Numeric SECURITY.md response targets. Dependabot
  security updates. None changed here.
- BW-RR-RESCAN-SCHEDULE — OWNER/SPEND. A scheduled hosted rescan is new spend;
  until authorized, run scripts/rescan_release_packages.py on the latest
  manifest at least weekly and before every stick production lot.
- BW-RR-LIVEMEDIA — NEEDS QEMU + HARDWARE. live-boot is not bound to the
  medium; if a stick reports non-removable, internal partitions may be probed
  (ro mount can replay an ext4 journal). Evaluate live-media=/UUID binding with
  a QEMU case (usb-storage removable=off + dirty ext4 internal disk) and
  hardware; boot-critical, not changed blind.
- BW-RR-QEMU-COVERAGE — HOSTED ITERATION. Add NVMe and AHCI erase targets and an
  end-to-end writable-boot-stick exclusion probe (snapshot=on, assert BEAMOBOOT
  absent from the pick list); current probes attach the stick readonly=on.
- BW-RR-UX — PRODUCT DECISIONS. Report export on exFAT or clearer upfront
  guidance; HiDPI auto-scaling; high-contrast theme; ES/IT locales; per-outcome
  failure next steps; plain "computer's main drive" hint; localized typed
  console words; record selected nwipe PRNG in reports.
- BW-RR-HOST-DISK — OWNER URGENT. C: had ~1.0–1.4 GB free; iCloud Drive
  `iCloudDrive.db-wal` is ~7.7 GB and Google DriveFS WAL ~0.66 GB. Not stopped
  or deleted (owner apps). Other agents also report low space.

### Final checkpoint — 2026-10-27 UTC

- Additional commits: `40a522a` customer guidance (method screen "large hard
  disks can take many hours", restart after interruption, Intel RST/VMD/RAID
  hint on the empty list; FR/DE translated; layout modules at 72 DPI Xvfb show
  no new failures; guidance tests PASS). `7174651` scripts/verify-usb-stick.py
  + docs/manufacturing.md (99 readback tests PASS on regular-file fixtures; 149
  PASS with adjacent download/signing tests; seven tool mutations caught; no
  real device opened; procedure never executed with a duplicator or stick).
- Final local checks on the branch: ruff 0.9.2 (src+tests+new scripts) PASS,
  mypy 2.1.0 52 modules PASS, shellcheck PASS, `git diff --check` PASS. Not run:
  full pytest suite in one session, ISO build, hosted CI/QEMU, native Windows,
  browser/Orca live checks, anything physical.
- Next exact action: owner decides whether to open a PR for
  `fix/release-readiness-20261026` (starts the hosted CI gate) after or with
  PR93's fix; then follow BW-RR-RELEASE. Translation wording (FR/DE) for the
  three new sentences should get a native-speaker review.

### BW-RR-UX-POLISH-20261027 — LOCAL, UNCOMMITTED (subagent, Claude Opus 5.5)

- Same clone/branch, working tree only (not staged/committed). Done locally:
  HiDPI readable mode in `usr/local/bin/beamo-wipe` (xrandr, fake-fixture
  tests `tests/test_launcher_readable_mode.py`); method-screen rough time guide
  (`progress.time_guide`, `copy.method_time_guide`, Tk/GTK/console, FR/DE; ES
  added by the locale agent; `tests/test_method_time_guide.py`,
  `tests/test_time_guide_other_views.py`); Tk polish pinned by
  `tests/test_ui_polish_20261027.py`; docs progress-timing + DISP-12 row.
- OPEN: BW-RR-HIDPI-QEMU/PHYS — run the readable-mode launcher in QEMU (e.g.
  virtio-vga xres=3840) and on real 4K/2560x1600 panels incl. Orca view; NOT
  TESTED. Native-speaker review of the FR/DE/ES guide strings.
- OPEN (outside this task's files): wizard.py `elapsed_text` hardcodes English
  "Elapsed:" on FR/DE/ES result screens; build identity "unavailable" is not
  translated; initial focus reveal slices the Owner/Confirm title on 1280x720
  (EN) and 800x600 (DE); GTK view at 800x600 leaves the third method radio
  below the footer for the 1 TB demo HDD and in German (identical on base).

## BW-COMPAT-UX-20261027 — LOCAL VERIFIED / HOSTED, NATIVE-REVIEW AND PHYSICAL GATES OPEN

- 2026-10-27 / Claude (Opus 5.5) for the owner's request: more devices, smoother
  and better-looking experience without breaking anything. Branch
  `fix/release-readiness-20261026`, commits `261cf58`, `2fb1176`, `5fb9d90`,
  `2d1c434`, `f42acd0` after `317914d`. Clone and WSL copies as in
  BW-READINESS-WORK-20261026. No PR, hosted CI, release or device operation.
- Done locally: console-data (console layouts actually load); non-free
  graphics/audio/USB firmware + microcode; Debian-signed 6.12 kernel and
  firmware 20250410 from bookworm-backports via a chroot-only apt pin (apt
  resolution simulated against the live archive, no unmet deps); quiet normal
  boot; usbcore.autosuspend=-1 and NVMe APST off on every entry; QEMU gate
  checks for kernel >= 6.12, firmware packages/dirs, no radio firmware, and an
  X layout + console keymap for every offered layout; GPL plan adds linux/grub2/
  shim sources behind signed wrappers; HiDPI xrandr mode switch; Spanish UI and
  helper; UK/ES/LatAm/IT layouts; per-disk time guide; eight visual fixes;
  curses Left/Right layout choice; localized Elapsed label.
- Verification: full suite in three fresh sessions (private 72 DPI Xvfb,
  RAM /tmp): 96 failures, every one also failing on pristine main (no .git /
  no docs/evidence in the copy); 71 re-run on base gave the identical set.
  Note tests/test_usb_image_readback.py alone needs ~1.5 GB of /tmp (builds a
  2 GiB image) — size test temp space accordingly. ruff, security lint, mypy
  53 modules, shellcheck, git diff --check PASS.

### Open items

- BW-CU-HOSTED — NEXT CANDIDATE GATE. None of the image changes has been built:
  backports pin, archive areas, firmware/microcode/console-data, boot params,
  troubleshoot probes, squashfs/keymap/firmware checks, keyboard-layouts.txt
  evidence. The first hosted ISO/QEMU run may need iteration; ISO size grows
  (~+80–100 MB est.). Needs owner authorization for the PR/hosted gate.
- BW-CU-SB — REQUIRED BEFORE RELEASE. New image boots linux-image-6.12.95+deb12
  (backports, Debian-signed): repeat the Secure Boot component inspection
  (docs/secure-boot-acceptance.md) for the exact new image.
- BW-CU-PHYS — BLOCKED (hardware). Firmware effect on AMD/Intel/NVIDIA panels
  (incl. nouveau GSP on RTX), SOF/Cirrus audio and speech, Renesas USB 3, the
  6.12 kernel on 2023–2025 laptops, HiDPI xrandr switch on real 4K/2560x1600
  panels and docks, autosuspend/APST effect, console keymaps and all seven
  layouts typed on physical keyboards.
- BW-CU-L10N-REVIEW — NATIVE REVIEW. Spanish (choices: memoria USB, equipo,
  cuenta regresiva vs cuenta atrás, ratón, presione, Habitual, Compilación,
  omitido; SOUND_SELECTED phrasing) and every new FR/DE string (time guide,
  RST/VMD hint, power restart, keyboard limits/footer, Elapsed).
- BW-CU-VOICE — FEATURE. No language→voice mapping: Spanish (and FR/DE) text
  is spoken by Orca/espeak-ng with the default English voice; boot menu and
  kiosk recovery screens stay English.
- BW-CU-UI-LEFTOVERS — OPEN. Focus scroll clips the title (Owner 1280x720 EN,
  Confirm 800x600 DE); GTK view at 800x600 puts the third method below the
  footer (also on base); Working screen empty block before first percent;
  800x600 method cards/pick list start below the fold; Last-chance ring half
  visible at 800x600; body-scroll stale offset race when content grows then
  shrinks; preview-only banner does not re-translate; support build ID token
  "unavailable" stays English by design (support readback).
- BW-CU-QEMU-COVERAGE — unchanged from BW-RR-QEMU-COVERAGE (NVMe/AHCI targets,
  writable boot stick); a QEMU 4K VGA probe for the xrandr path is also open.

## BW-FINISH-20261028 — LOCAL VERIFIED, BRANCH PUSHED / HOSTED, NATIVE-REVIEW AND PHYSICAL GATES OPEN

- 2026-10-28 / Claude (Opus 5.5) for the owner's request to finish all open
  work from BW-READINESS-WORK-20261026, BW-RR-UX-POLISH-20261027 and
  BW-COMPAT-UX-20261027. Repo BeamoTech/beamo-wipe, branch
  `fix/release-readiness-20261026`, clone
  `C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`. Commits after
  the pushed `40ccf8b`: 26 commits `0a02a03`..`872d38c` plus the commit adding this entry. State: pushed as branch `fix/release-readiness-20261026` (head = the commit adding this entry; ci.yml runs only for PRs/pushes to main or dispatch, so no workflow ran). No PR, no hosted
  CI, no tag, no release, no device operation.
- Agent clones (owned, safe to delete after merge): `beamo-wipe-{ui,results,
  l10n,export,it}-20261027`, `beamo-wipe-helper-20261028`,
  `beamo-wipe-pr93trial-20261028` under `C:/Users/USERNAME/dev/BeamoTech/`; WSL
  copies `/home/beamo-qual/bw-*-2026102[78]`.

### Done (commit: what, evidence)

- `0a02a03`…`b723156`: native-quality review fixes for FR/DE/ES UI and
  helper pages; placeholder/cited-label/safety-wording consistency test;
  `docs/translations.md` translator guide + native review checklist.
- `d842818` safety: exFAT 1.0 report USBs accepted beside FAT32 (still one
  partition, same mount/readback rules); QEMU gate requires `exfat.ko`.
- `d2f8035`: QEMU gate refuses a `shim-signed` older than `1.51~1+deb12u1`
  (Debian 12's shim 16.1-2 dual-signed by the Microsoft UEFI CA 2011 and
  2023, NX-capable per its changelog); secure-boot doc marks the next image
  UNKNOWN until Q12. German stale-progress label no longer needs a dative.
- `121697c`, `c5d125d` (UI agent): titles never sliced by focus reveal;
  stale/negative body scroll clamped; Working shows "Progress not reported"
  in a fixed slot; short windows put method cards / disk rows first;
  last-chance ring visible at 800x600 and 1024x600; preview stripe and Tk
  title re-translate; GTK limits notice after the radios; pick rows say
  "Windows / Operating system / No operating system found on this disk".
  New tests fail on the reference (143+16+13+…), pass on the branch.
- `274c80c`, `951a485`, `98c97cd` (results agent): every failed or uncertain
  outcome has its own next steps (all languages); report Limitations no
  longer truncates canonical copy; nwipe's logged PRNG shown as "Random data
  generator" for random/three-pass results (display only; parser accepts one
  exact manifest record; argv/launch/outcome unchanged, runner diff additive).
- `3599614`: countdown caption and Tk hint cite "Erase now"; EN helper says
  "Stop erase" / "Restart computer"; report-saving status reworded (EN/FR/IT).
- `4a8117e`, `4c9725a`: discovery snapshots made before the language choice
  now read in the chosen language (reasons, nested kind labels, identity
  labels, translated "Cannot erase:"); the silent nested "unsupported device"
  reason stays silent in every language; " (old)" percent mark, GTK
  "Select <disk>" name and GTK window title translated.
- `4a90eeb`: blocked-screen error (copy.IDENTIFY_ERROR, stored in English by
  discovery) is shown in the chosen language and keeps its specific heading
  and recovery guidance (`lang.current_text`); blocking logic unchanged.
- `f017eaa`, `71c2855`, `ea39f90`, `9ee7a5d`: Italian as fifth language (UI,
  helper/it.html, staging/manifest, preview `--lang it`), all later keys
  translated; key sets/order identical across fr/de/es/it.
- `ca3d813`, `e885447`: FR/DE helper troubleshooting panels rebuilt to
  English parity (illustrations, five steps, Windows menu paths, Technical
  detail with the BitLocker recovery-key warning, stylesheet); new
  section-parity test across all five helper pages. `60cdffb`, `0bba5b1`,
  `872d38c`: narrow console result test pages to the end; FR/DE
  forbidden-claims lists; the curses result page no longer repeats the
  outcome, so Report status and safe removal stay on the first 80x24 page.
- Verification: full suite on exact `872d38c` in six fresh sessions (private 72 DPI
  Xvfb, 3 GB RAM /tmp; WSL copy byte-identical to the clone; no `.git`;
  docs/evidence only secure-boot-119 and physical-acceptance-111): 12,840
  passed, 63 failed, 2 errors, 86 skipped. Reference `d842818`, same method:
  12,086 passed, 64 failed, 2 errors, 86 skipped. Every final failure and
  both errors also occur on the reference (CI/receipt/evidence tests needing
  `.git` or the omitted docs/evidence; tmp_path collisions in
  test_corresponding_source); the reference's extra failure is the GTK 60 ms
  sound-dialog timing test. ruff 0.9.2 (src+tests), security subsets,
  compileall, mypy 2.1.0 (54 files), shellcheck, `git diff --check
  40ccf8b..HEAD`: PASS. Logs: WSL `~/bw-full-872d38c-20261028/`,
  `~/bw-full-ref-d842818-20261028/` (chunk05 re-run in `rerun05/` after a
  1.5 GB tmpfs filled). Not run: ISO build, hosted CI/QEMU, native
  Windows, Chrome pixel checks (4 skips), Orca, anything physical.

### Open items (ID — acceptance, next action, blocker)

- BW-FIN-HOSTED — OWNER AUTHORIZATION (spend). The lab coverage says
  "no new spend authorized" for WIPE-ISO-QEMU. None of the image changes
  since 0.2.14 has been built (firmware/backports/console-data/boot params,
  exfat.ko, shim floor, troubleshoot probes). Next: owner authorizes the
  hosted gate; open a PR for this branch (PR/main triggers ci.yml on
  Blacksmith) or dispatch ci.yml on a verification ref; fix every failure.
- BW-FIN-PR93 — AFTER PR93 MERGES. Trial merge of PR93 head `bf2b490` into
  `4c9725a` (scratch clone `beamo-wipe-pr93trial-20261028`, aborted): one
  textual conflict, `nwipe_runner.py` duplicate-run check in start(); keep
  this branch's `or self._target_fd is not None` with PR93's
  `error = SafetyError(...)`/_close_pinned_engine pattern. PR93's new error
  paths call `_release_wipe_lock()`, which on this branch also closes the
  target reservation, so no extra cleanup is needed. Re-run the full suite
  after the real rebase/merge; PR93 may change before merge.
- BW-FIN-SB-Q12 — REQUIRED BEFORE RELEASE. Inspect the next built image
  (shim 16.1-2 dual-signed, kernel 6.12 backports): signer list, SBAT,
  2023-only firmware behaviour, per docs/secure-boot-acceptance.md.
- BW-FIN-SHIM-BUILD — WATCH FIRST HOSTED BUILD. shim-signed's preinst
  refuses to install when mokutil reports Secure Boot enabled without a
  matching db entry, or prints unexpected output. The live-build chroot runs
  in Docker on the build worker; confirm in the first hosted build log that
  the preinst passes, and that the QEMU gate's new shim floor holds.
- BW-FIN-EXFAT-QEMU — HOSTED. Add/run a QEMU report-export probe onto an
  exFAT image (only the module presence is gated today); physical exFAT
  sticks from several vendors under BW-RR-PHYS.
- BW-FIN-VOICE — FEATURE/DESIGN. Orca 43 takes its language from the
  process locale; the image runs LANG=C.UTF-8 without the `locales`
  package, so FR/DE/ES/IT text is spoken with the default English voice.
  Needs locales + espeak-ng voices in the image, a per-language Orca restart
  or settings change, and real-audio testing. Not started.
- BW-FIN-CONSOLE-WORDS — BY DESIGN. Typed confirmation words and key names
  stay English in every language (safety tokens; documented in locale
  headers and docs/translations.md). Revisit only with a safety review.
- BW-FIN-L10N-REVIEW — NATIVE REVIEW. FR/DE/ES/IT native speakers review the
  checklist in docs/translations.md (Italian entirely machine-made, incl.
  Windows names in helper/it.html; new FR/DE helper troubleshooting text).
- BW-FIN-PICK-ROW — PARTIAL. At 800x600 the first pick row starts at
  ~108 px but a full row (up to 217 px) does not fit the 192–273 px body;
  name, capacity and serial are visible. Needs a compact row design.
- BW-FIN-BUILD-TOKEN — BY DESIGN. Support "Build" value "unavailable" (no
  injected build ID: previews/dev builds only) stays an English token.
- BW-RR-PHYS, BW-RR-LEGAL, BW-RR-RELEASE, BW-RR-GPL-ARCHIVE, BW-RR-TRIXIE,
  BW-RR-SIGNING/ENV, BW-RR-RESCAN-SCHEDULE, BW-RR-LIVEMEDIA,
  BW-RR-QEMU-COVERAGE, BW-RR-HOST-DISK, BW-RR-HIDPI-QEMU/PHYS, BW-CU-HOSTED,
  BW-CU-SB, BW-CU-PHYS — unchanged (see their entries); BW-RR-SHIM is now
  BW-FIN-SB-Q12 + BW-FIN-SHIM-BUILD.
- Closed by this entry: BW-RR-UX (exFAT, ES/IT, per-outcome steps, contents
  hint, PRNG; console words by design), BW-CU-UI-LEFTOVERS (all except
  BW-FIN-PICK-ROW), BW-RR-UX-POLISH leftovers (Elapsed, focus slicing, GTK
  third radio; build token by design).

## BW-PASS2-20261028 — LOCAL VERIFIED, BRANCH PUSHED / HOSTED, NATIVE-REVIEW AND PHYSICAL GATES OPEN

- 2026-10-28 / Claude (Opus 5.5) for the owner's request to run another very
  thorough pass. Branch `fix/release-readiness-20261026` (clone
  `C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`), continuing
  from `465274d`. Four independent read-only reviewers covered
  `58c677f..465274d` (runtime safety; UI and locales; image, build and release
  scripts; docs, helper pages and claims). Every finding was re-checked against
  the code or primary sources (Debian package lists, live-build 1:20230502,
  amd64-/intel-microcode hooks, madison, security tracker) before fixing.
  No PR, hosted CI, tag, release, device or host-setting change.
- Lab: current lab revision `6fd49c5` in owned clone
  `C:/Users/USERNAME/dev/beamo-remote-lab-claude-20261028` (peer checkout at
  `d3d0959` left untouched); run root
  `C:/Users/USERNAME/beamo-release-evidence/wipe-pass2-claude-20261028`:
  self-test PASS (61 tests, framework), doctor/sync/plan PASS (preparation).
  Plan still lists WIPE-ISO-QEMU "no new spend authorized".

### Done (commit: what, evidence)

- `89373fe` safety: the pick row never says "No operating system found"; it
  names only a recognised system. Contents check now recognises EFI+APFS/HFS+
  (Intel Mac), Linux with swap or a GPT BIOS boot partition, and a Linux
  vendor "Recovery" partition (no longer "Windows"). Selection, tokens, nwipe
  unchanged. 766 related tests PASS.
- `78dafdd`: START-HERE.html linked to fr/de/es/it.html that were never on the
  stick root; they are now staged there as START-HERE-<code>.html with links
  rewritten (live-system copies unchanged), README.txt lists them, and
  THIRD_PARTY.md is on the root as SOURCE.txt/NOTICE say.
- `6ab504f`: NOTICE/README no longer name a competitor or promise
  "sanitization"; support guidance carries the BitLocker key warning;
  "outside what the overwrite reaches" (EN/FR/DE); ADVANCED.md lists --quiet;
  THIRD_PARTY/compat matrix: misc-nonfree's legacy radio files, no PC Renesas
  USB 3 firmware, SOF 2.2.4 predates Meteor Lake.
- `9bbd3e6`: FR/DE/ES/IT helper pages say speech uses the English voice.
- `1796b6a`: verify-usb-stick.py keeps exit 1 for a FAIL whose receipt cannot
  be written; manufacturing.md: boot-QA units never ship without a fresh
  readback.
- `5437259`: corresponding_source.py `plan` no longer fails on every real
  image (shim version from the binary version; shim-helpers mapped); `fetch`
  validates nwipe/Beamo identities before writing and binds GitHub tarballs to
  the commit via the git-archive header. Real v0.2.13 manifest: plan lists
  319 sources incl. linux 6.1.190-1, grub2 2.06-13+deb12u2, shim
  16.1-2~deb12u1. rescan_release_packages.py checks linux/grub2/shim and
  ~bpo12 backports against trixie. Weekly rescan of v0.2.13 (manifest sha256
  0f2796dc…5640) 2026-10-28: same 11 fixed issues missing (openssl, expat,
  brotli); its boot packages are current. Output WSL
  `~/beamo-wipe-readiness-20261026-rescan/rescan-20261028.txt`.
- `945313e`: /etc/default/amd64-microcode forces "early" (the default "auto"
  depends on the build CPU); QEMU gate parses every live initramfs early cpio
  and requires AuthenticAMD.bin and GenuineIntel.bin (parser tested on
  synthetic archives; image not built).
- `ff6b737`: Tk keyboard screen: Up/Down choose layouts even from the
  focused check box (1–7 typed digits there; the hint now names Up/Down in
  all languages; browser preview matches); over-wide footer hints wrap;
  a long sub-page caption no longer overlaps the third stage name at
  1000-1100 px (100-case test); console keyboard screen pages its lead on
  short consoles (80x14-80x20, all languages).
- `a496b73`: FR/ES "new report USB" no longer reads "brand-new".
- `ad7fe73`: a two-part keyboard notice follows a language switch.
- `8d5e445`: the held-reservation and curses time-guide tests now check what
  their names claim.
- Verification: see "Final verification" below.

### Open items from this pass (ID — acceptance, next action, blocker)

- BW-P2-KERNEL-LAG — OWNER DECISION before the next release. Debian 12
  backports' newest kernel is linux-signed-amd64 6.12.95+1~bpo12+1; Debian 13
  has 6.12.107+1 and the tracker lists fixes up to 6.12.113-1. The corrected
  rescan counts 3,504 tracker issues fixed in trixie 6.12.96–6.12.113 that a
  6.12.95 image would lack (all urgency "not yet assigned"); the shipped
  v0.2.13 6.1.190 kernel lacks none. The build-time `debsecan --suite
  bookworm` gate cannot see backports. Options: accept the lag (offline kiosk,
  no network software), go back to the bookworm 6.1 kernel (loses newer
  hardware support), or move the base to Debian 13 (BW-RR-TRIXIE). Whatever
  is chosen, run scripts/rescan_release_packages.py on the candidate
  manifest before publication.
- BW-P2-GRUB-UTILITIES — OWNER DECISION. live-build 1:20230502 never fills
  `@ENABLE_VERIFY_CHECKSUMS@`, so "Verify integrity of the boot medium" never
  appears (the `3ee29ed` message claimed otherwise); the unlocked Utilities
  submenu exposes only "UEFI Firmware Settings" (fwsetup) on UEFI.
  tests/test_boot_menus.py::test_uefi_recovery_and_utility_blocks_preserved
  deliberately keeps both, so nothing was removed. Decide keep / lock again /
  remove (then update that test). Verify works after a live-build upgrade.
- BW-P2-GPL-SYSLINUX — OPEN, needs hosted build data. The source plan reads the
  squashfs dpkg inventory only. ISO isolinux files (Debian isolinux/
  syslinux-common, installed by live-build only during binary_syslinux) and
  the USB image's ldlinux/mbr.bin (CI host's Ubuntu syslinux) are not listed.
  Next: record those package versions in the release manifest and add them to
  corresponding_source.py (Debian via snapshot, Ubuntu via Launchpad), or
  install the USB image's syslinux from the pinned Debian container.
- BW-P2-PRNG-LONG — KNOWN LIMIT. "Random data generator" in the report comes
  from the 1 MiB log snapshot whose digest the evidence carries; after about
  5.5 h of 2-second progress lines the options header leaves that window and
  the line is omitted (never wrong). A fix needs an evidence-schema change
  (head snapshot plus digest); not done blind.
- BW-P2-RADIO-FILES — DOCUMENTED. firmware-misc-nonfree (bpo) carries Agere/
  VT6656/WF200/CW1200 Wi-Fi, Broadcom/NXP Bluetooth and Multi-Tech modem
  files; no radio package or connection software is installed. If file-level
  removal is required, it needs a reviewed hook (stage_wrapper_sources
  approves exactly one) and a squashfs file gate.
- BW-P2-SOF-MTL — DOCUMENTED. Debian 12 SOF 2.2.4 predates Meteor Lake; no
  backport exists (Debian 13 has 2025.01). 2024+ Intel laptops may be silent.
- BW-P2-HOSTED-NEW — HOSTED. Unrun until the hosted gate: the initramfs
  microcode check, START-HERE-<code>.html and THIRD_PARTY.md on a real ISO
  root and USB image, README.txt lines.
- Unchanged and still open: BW-FIN-HOSTED (spend authorization), BW-FIN-PR93,
  BW-FIN-SB-Q12, BW-FIN-SHIM-BUILD, BW-FIN-EXFAT-QEMU, BW-FIN-VOICE,
  BW-FIN-L10N-REVIEW (now also the FR/ES "new USB" and Up/Down hint lines),
  BW-FIN-PICK-ROW, BW-RR-* and BW-CU-* items listed in BW-FINISH-20261028.

### Final verification — 2026-10-28 (pass 2)

- Full suite on exact `8d5e445` (product tree of this entry's commit), WSL
  `BeamoComboQualification-20261001` as beamo-qual, pristine `git archive`
  copy `/home/beamo-qual/bw-pass2-8d5e445-20261028` (full docs/evidence, no
  `.git`), six fresh sessions with private 72 DPI Xvfb and 3 GB RAM /tmp:
  13,038 passed, 60 failed, 0 errors, 86 skipped. Every failure is in the
  known environment set of the `d842818` and `872d38c` runs (CI/receipt
  gates needing `.git`: test_ci_log_snapshot 36, ci_evidence_directory 6,
  blacksmith_ci 4, ci_evidence_pipeline 3, release_manifest 2 and 8 single
  modules; plus the GTK 60 ms sound-dialog timing test). No new failure; four
  formerly evidence-dependent tests now pass. Logs
  `~/bw-full-pass2-8d5e445-20261028/`.
- Targeted runs during the pass: contents/UI-fit/locales 766, staging and
  helper 162, docs/claims/readback 534, docs/image-config 648, source plan and
  rescan 53, microcode/boot 100, Tk layout suites 907, later UI fixes 681 —
  failures only from the same no-`.git` set.
- Static: ruff 0.9.2 (src, tests, scripts) PASS; mypy 2.1.0
  `--ignore-missing-imports` (CI form) 54 files PASS; shellcheck 0.9.0 on
  qemu-verify, build-usb-image, inside-docker, launcher, kiosk PASS;
  compileall PASS; `git diff --check` PASS.
- Lab receipts (lab `6fd49c5`, owned clone): self-test
  20261028T185439Z-786c42caac55, doctor 20261028T195848Z-25f63c5da8df, sync
  20261028T195937Z-7d9b8901b313, plan 20261028T195950Z-1186c8d08a71 — all
  `verify` VALID / PASS at framework or preparation level only.
- Not run: ISO build, hosted CI/QEMU, native Windows, Chrome pixel checks,
  Orca/speech, anything physical.

## BW-PASS3-20261028 — LOCAL TARGETED VERIFIED / HOSTED GATE PENDING; WSL DOWN; NATIVE-REVIEW AND PHYSICAL GATES OPEN

- 2026-10-28/29 / Claude (Opus 5.5) for the owner's request to "fully take
  care of all of the rest of the stuff ... do what's best for the mass
  majority of customers". The open owner decisions from BW-PASS2-20261028
  were decided on that basis (below). Branch `fix/release-readiness-20261026`,
  clone `C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`, from
  `22fa70c`. Lab `6fd49c5` (owned clone), run root
  `C:/Users/USERNAME/beamo-release-evidence/wipe-pass3-claude-20261028`: doctor
  20261028T230010Z-b9c571b692a3, sync 20261028T230035Z-07fe5d9eb357, plan
  20261028T230038Z-e303374f8e43 PASS (preparation only).
- The owner's message is taken as the go-ahead for the paid hosted gate
  (BW-FIN-HOSTED). Three helper agents (Italian review, 800x600 row, PR93
  crash) were stopped by the owner mid-run; their uncommitted Italian and
  row work was reviewed, corrected and verified here before committing.

### Done (commit: what, evidence)

- `3dd48d8` BW-P2-KERNEL-LAG: the image installs Debian 12's LTS-maintained
  `linux-image-6.12-amd64` from bookworm-security (Debian-signed,
  6.12.113-1~deb12u1; DLA-4745/4788/4817) via `--linux-packages
  linux-image-6.12` (flavour stays amd64: GRUB looks for vmlinuz-*amd64);
  backports pin now firmware only. apt resolution simulated against the live
  archive (469 packages, kernel from bookworm-security, firmware 20250410
  from backports, no unmet dependency). Source plan/rescan map
  linux-signed-6.12-amd64 to `linux-6.12` (tracker files 2,886 bookworm
  issues there). Build-time debsecan can now see kernel fixes.
- `c3e37fd` BW-P2-GRUB-UTILITIES: kept "UEFI Firmware Settings", removed the
  never-filled verify-checksums block; template markers limited to those
  live-build fills; QEMU gate rejects any unfilled marker.
- `32725c8` BW-P2-PRNG-LONG: completion projection keeps nwipe's exact
  options header/prng/auto records; evidence falls back to it only when the
  digested tail cannot answer (display only; outcome/check equality tested;
  red on the old code).
- `2020bb8` BW-P2-GPL-SYSLINUX: plan always lists Debian 12 syslinux
  3:6.04~git20190206.bf6db5b4+dfsg1-3 (on snapshot); QEMU gate binds ISO
  isolinux/*.c32 and isolinux.bin (outside the boot info table) and the
  worker's syslinux packages to it.
- `b03b5a5`, `e3f35ad` BW-RR-QEMU-COVERAGE / BW-FIN-EXFAT-QEMU: QEMU erase-
  and-report journeys on an AHCI SATA disk (BIOS, FAT32 report) and an NVMe
  disk (UEFI, exFAT report, user-space fsck + guest readback markers), both
  booted from the USB image attached writable (snapshot=on).
- `5f02e2f` BW-RR-LIVEMEDIA decision: boot line unchanged (boot-critical);
  manufacturing prefers RM=1 sticks, RM=0 parts need boot evidence on a PC
  with an internal ext4 disk.
- `e48d629`: Italian grammar/wording pass (UI and helper/it.html), FR/ES
  "test box" and "only one newly plugged-in report USB", DE sentence fix.
  1,091 locale/helper/claims/keyboard/UI-fit tests PASS.
- `d430f98` BW-FIN-PICK-ROW: dense Pick row and Compare after the disks on
  short windows; first row whole at 800x600/1024x600 in all languages.
- `a00168f`: QEMU gate extracted only three ISO files, so the pass-2
  initramfs microcode check and the new syslinux check would have failed
  every hosted run; it now extracts /live, /isolinux, /EFI/boot (regular
  files only). BW-FIN-SB-Q12 aid: gate records sbverify signers and PE .sbat
  of shim, GRUB and kernel in secure-boot-signers.txt.
- `d3ba776`: the one-kernel check counted the linux-image-6.12-amd64
  meta-package too (would have failed every image); fake-dpkg test, red on
  the old script.

### Decisions recorded (no change)

- BW-P2-RADIO-FILES — keep documented (no connection software, no customer
  effect).
- BW-P2-SOF-MTL, BW-FIN-VOICE — keep as documented limits. Sound and speech
  on 2024+ Intel laptops and non-English voices need Debian 13 firmware/UCM
  or locale work plus real-audio tests; the screen works without them.
- BW-RR-TRIXIE — still a planned migration; the LTS kernel removes its
  urgency (bookworm LTS runs to ~2028-06).
- BW-FIN-PR93 — not taken over (Codex's open PR, native GTK crash; its
  handoff needs a native backtrace on an admitted Linux worker). The
  investigation agent was stopped by the owner with no result. Whichever PR
  lands second rebases (conflict notes in BW-FIN-PR93 still apply).

### Open items (ID — acceptance, next action, blocker)

- BW-P3-WSL-DOWN — OWNER ACTION. At ~03:10 UTC 2026-10-29 the shared WSL
  distro `BeamoComboQualification-20261001` began failing every process start
  with EIO (getpwnam/getpwuid failed 5, /etc unreadable, also as root). Its
  dynamic VHDX (182.6 GB) is on C:, which had 3.3 GB free; most likely the
  VHDX could not grow. Not stopped or repaired (shared instance). Next: owner
  frees C: space and approves `wsl --terminate BeamoComboQualification-20261001`
  plus a filesystem check. Note `coordination/wsl-io-errors-claude-20261029.md`.
- BW-P3-FULL-LOCAL — NOT RUN. The full local suite on the final candidate
  could not start (WSL down). Every changed area passed its targeted tests
  (counts above and in the commit messages); the hosted gate's full suite is
  the full-suite evidence for this candidate.
- BW-P3-HOSTED — PENDING. First hosted run of every image change since
  0.2.14 (BW-FIN-HOSTED, BW-P2-HOSTED-NEW, BW-CU-HOSTED). Expect iteration:
  first SATA/NVMe/exFAT journeys, writable-stick boots, syslinux byte check,
  signer record, LTS kernel. Fix every failure; never weaken a check.
- BW-FIN-SB-Q12 — after a green hosted run, a person reviews
  secure-boot-signers.txt from that run's evidence against
  docs/secure-boot-acceptance.md and writes the Q12 receipt.
- Unchanged: BW-FIN-SHIM-BUILD (watch the first build log), BW-FIN-L10N-REVIEW
  (now incl. the Italian pass), BW-RR-PHYS, BW-RR-LEGAL, BW-RR-RELEASE,
  BW-RR-GPL-ARCHIVE, BW-RR-SIGNING/ENV, BW-RR-RESCAN-SCHEDULE,
  BW-RR-HIDPI-QEMU/PHYS, BW-RR-HOST-DISK (now urgent: it took WSL down),
  BW-CU-PHYS.

### Verification — 2026-10-28 (pass 3), targeted only

- WSL `BeamoComboQualification-20261001` as beamo-qual, private 72 DPI Xvfb,
  RAM /tmp: kernel/boot/hardware/docs 377+45; boot menus 31; PRNG and
  projection 721 (new test red 4/7 on old code); source plan 41; QEMU gate,
  publisher and inventory suites 974 then 61 and 13; locale/UI 1,091; pick
  row, ISO inspection, Secure Boot record and layout 832; kernel gate 12.
  All failures seen were in the known no-`.git` environment set.
- ruff 0.9.2 (src, tests, scripts), mypy 2.1.0 (54 files), shellcheck 0.9.0
  (qemu-verify, ci-hosted, inside-docker) PASS on `d3ba776`'s tree.
- Not run: full local suite (WSL down), ISO build, hosted CI/QEMU, native
  Windows, Orca/speech, anything physical.

## BW-PASS3-CI-UI-20261031 — HOSTED GATE ITERATING; UI REDESIGN COMMITTED; GREPTILE UNAVAILABLE; WSL STILL DOWN

- 2026-10-29..31 / Claude (Opus 5.5). Branch `fix/release-readiness-20261026`,
  clone `C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`, PR #94.
  Continues BW-PASS3-20261028 (its open items stand unless updated here).

### Done (commit: what, evidence)

- Hosted CI iterations (Blacksmith `ci.yml`, paid gate authorised by the
  owner in pass 3): run 40811225589 → `6f638b5` (CodeQL tag regex),
  `ab8bfbd` (Greptile P1: SATA report identity, test), `33ea16e` (Tk callback
  traceback hook, Italian pin); run 40814724934 → `9aad14a` (Tk distances
  as Tcl objects on Debian 12 Python 3.11 / Tk 8.6.13, 284 failures);
  `6f21bed` (gitignore generated USB-root pages); run 40820524524 first
  reached QEMU, BIOS safe video failed → `05e52bb` (GRAPHICAL_FAILED marker,
  guest screendump); run 40824797788 → `e793841` (drop vga=788, gate rejects
  vga=); run 41232620234 BIOS safe video PASS, UEFI safe video FAIL →
  `27a4fce` (X failure classification); run 41237147966: fb0=1, no DRI,
  vesa error → `8697d65` (kiosk writes a one-session fbdev Device for
  nomodeset + fb0 + no DRM only; 7 tests PASS locally via Git sh).
- `383e6b7` UI redesign (owner request "modernize ... cleaner and
  simpler"): gray page #EEF2F6 with white surfaces, white header/footer
  bars, quiet footer tools, owner check above its notes (in view at all
  four sizes, five languages), Pick leads with disks, roomy review card;
  gallery and helper mirror it. Local (Windows harness, scratch
  `C:/Users/USERNAME/dev/beamo-wipe-pass3-scratch-20261028/per`):
  modern_layout+ui_polish 81 PASS, pick_row_fit 24, header_caption 98
  (+1 Tk-load flake), ui_fit 262, adaptive 91 (one test hangs on Windows
  on the frozen base too), gallery/helper/UI-system 215, ruff 0.9.2 and
  mypy 2.1.0 (--platform linux) PASS. Every other local failure also failed
  on the frozen base copy or is a Windows-only environment error (Tk
  library reads under concurrency, symlinks, POSIX paths, no desktop focus,
  DryRunRunner cannot reach WORKING, curses stub).

### Open items (ID — acceptance, next action, blocker)

- BW-P3-HOSTED — ITERATING. Next: hosted run on the pushed head with
  `8697d65` + `383e6b7`; expect UEFI safe video to pass, then the
  remaining QEMU stages (Secure Boot record, SATA/NVMe/exFAT journeys).
  Fix every failure; never weaken a check; push only after a run finishes
  (cancel-in-progress).
- BW-P3-GREPTILE — BLOCKED. Greptile reviewed only `f6719f3` (finding fixed
  in `ab8bfbd`); no review on later heads. Owner reports this month's credit
  is used up; not confirmable from repo/API evidence (cause: unknown, owner-
  reported credit exhaustion likely). No credits bought. An author-agent
  review of `f6719f3..HEAD` is recorded on PR #94 and is NOT independent.
  Acceptance: an independent review (a person, or Greptile when available)
  of the final diff against main, recorded on the PR per AGENTS.md.
- BW-P3-UI-VISUAL — owner looks at the after screenshots; native-speaker
  review (BW-FIN-L10N-REVIEW) should include the reordered owner screen.
- BW-P3-WSL-DOWN, BW-P3-FULL-LOCAL, BW-FIN-SB-Q12, BW-RR-PHYS and the rest
  of BW-PASS3-20261028's open list — unchanged.

### BW-PASS3-CI-UI-20261031 update — 2026-11-01 / Claude (Opus 5.5)

- BW-P3-HOSTED — DONE for head `a76ee5c` (pushed). Run 41275044269: CI gate,
  Linux image gate and Windows launcher tests success; QEMU summary every
  case pass (methods x2, bios/uefi/usb, secureboot_usb, speech BIOS/UEFI,
  troubleshoot BIOS/UEFI, sata_bios_usb, nvme_uefi_usb, exfat_report,
  writable_boot_usb, report_export). ISO 160f1c8d…5740d, USB image
  47391793…09220, nwipe 7303abba…71c0e. Evidence artifact
  ci-evidence-…-41275044269-1 includes secure-boot-signers.txt.
  Evidence binds to that exact SHA only; any later push needs a new run.
- UEFI safe-video root causes fixed: `0b8cfdd` (ProtectSystem=full blocked
  a runtime /etc write; shipped -config file), `f2b993a` (Linux 6.9+ PCI
  parent vs Xorg 21.1.7 fbdevhw; private-namespace class link; fixed
  upstream in Xorg 21.1.16 / Debian 13 — drop the workaround on the trixie
  move, BW-RR-TRIXIE), `a76ee5c` (GRUB gfxmode 800x600x32 first; X cannot
  use a 24bpp packed framebuffer). Gate: UEFI safe video runs last
  (`3ff10b7`, `63ad9fe`); fixed X/fbdev classes plus a QEMU-only (DMI
  vendor QEMU) geometry detail in private serial evidence (`5a17f01`,
  `c5fe630`).
- BW-P3-GREPTILE — still BLOCKED: no Greptile review after `f6719f3`;
  author-agent reviews (not independent) recorded on PR #94 for
  `f6719f3..0b5bf48` and `0b5bf48..a76ee5c`. Next: a person (or Greptile
  when available) reviews the final diff against main and records it on
  the PR per AGENTS.md.
- BW-P3-SB-Q12 next action: a person reviews secure-boot-signers.txt from
  run 41275044269 against docs/secure-boot-acceptance.md.
- Known limit: a firmware offering no 32-bit 800x600 mode still gets the
  keyboard text guide in safe video (24bpp fbdev unsupported by Xorg).
- This update is a LOCAL commit in the readiness clone, not pushed: a push
  would rerun the paid gate and move the PR head off the green SHA. Land
  it with the next necessary push or the merge.
- Unchanged: BW-P3-WSL-DOWN (owner action), BW-P3-FULL-LOCAL (hosted full
  suite passed on a76ee5c: covers it for this head), BW-FIN-L10N-REVIEW,
  BW-RR-PHYS, BW-RR-RELEASE, PR #93 ordering, owner merge decision.

### BW-PASS3-UI2-20261101 — second UI modernisation pass — 2026-11-01 / Claude (Opus 5.5)

Owner request: "It still needs a bit of modernization. Go ahead and run
another very thorough and comprehensive pass of this." Repo
`beamo-wipe`, branch `fix/release-readiness-20261026`, readiness clone
`C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-readiness-20261026`.

- DONE locally (commit after this note on the same branch):
  - lighter secondary button edge (`BUTTON_EDGE`);
  - sound and "Erase another disk" actions are links;
  - no rule inside the footer;
  - soft selected-disk summary edge (`SUMMARY_EDGE`), with Show more in
    its caption row on Confirm, Method, Working and Done;
  - Pick help link and Show more on the inventory row;
  - storage-limits link inside the limits notice on roomy Method;
  - segmented text-size control;
  - one-column review screen: red erase callout (same words), countdown
    ring beside its caption, compact on 800x600 and 1024x600;
  - evidence warning on Working is a warn panel;
  - sans monospace fallback for Windows/macOS previews;
  - gallery mirrors tokens, review layout, segmented control and links.
  - Tests: `tests/test_modern_polish_20261101.py`; pass-1 review test
    updated; the gallery Node test pipes its program on stdin.
- Local evidence (Windows harness, not Linux):
  - new file plus pass-1 layout tests: 48 passed (one Tk file-read error);
  - review/countdown fit in every language at 800x600 and 1024x600,
    kiosk and preview: 51 passed. A first version overflowed by up to
    22 px in preview; fixed before commit;
  - `test_ui_fit_20261027` + `test_tk_runtime`: failure set identical to
    HEAD `1ba496c` (16 environmental each);
  - gallery files: only difference was the Node argv-length limit, now
    fixed (6 passed).
  - Not run here: Playwright browser tests; Linux/DejaVu 72 DPI fits;
    `test_reflow_large_text` last_chance, which hangs on this host for
    both trees.
- Host note: C: had about 0.95 GB free, and Tk library reads failed
  intermittently (BW-P3-WSL-DOWN owner action).
- NEXT: the hosted gate must pass on the new head before merge (any push
  reruns the paid full gate). Independent review (BW-P3-GREPTILE) must
  cover this diff too. Owner looks at the screenshots in the scratch
  `compare2/`.
- 2026-11-01 update (BW-PASS3-UI2-20261101): hosted gate GREEN on pushed
  head `9c16e13` (run 41300394923; merge ref `e4cb941` = main `58c677f` +
  `9c16e13`). CI gate, Linux image gate and Windows launcher tests
  succeeded; pytest 13997 passed / 0 failed / 15 skipped; every QEMU case
  passed. ISO 1008de9f…a81b, USB image 141fde94…5d1a, nwipe 1dbe27e2…2447.
  Still open: independent review of the final diff (BW-P3-GREPTILE), owner
  merge decision, BW-FIN-SB-Q12 (signers from this run), native-speaker
  review, PR #93 ordering, BW-RR-PHYS. This note is a LOCAL commit only.

## BW-UX-AUDIT-20261101 — UX improvement audit (proposals, nothing implemented)

- Status: OPEN, awaiting owner choice of which items to build. 2026-11-01,
  Claude. Repo `beamo-wipe`, branch `fix/release-readiness-20261026`, read
  at `0f8f5e0` (local). Source: screenshots in scratch
  `beamo-wipe-pass3-scratch-20261028/p2after{,-s}/` plus copy.py,
  outcomes.py, methods.py, progress.py, inventory.py, tk_wizard.py.
- Top items (full list was given in chat on 2026-11-01):
  1. Report without a second USB (e.g. on-screen QR summary); current
     route needs a separate FAT32/exFAT USB, plugged in only at the end.
  2. One strong erase warning per screen; the same consequence text repeats
     on Owner, Confirm (twice in one panel), Review (gray line + red callout).
  3. Confirm token is printed in the prompt; ask for the serial's last
     characters shown in the card instead (safety: commit + tests).
  4. Header stays on "1 Preparation" for 6+ screens; show sub-steps.
  5. Language comes after layout on the keyboard screen; put it first and
     suggest a layout from the language.
  6. Working: five unlabeled lines incl. "not reported" placeholders;
     show %, time left, step N of M; offer the finish sound up front.
  7. Result title "Erase completed; verification passed" -> plain words
     plus a what-next checklist; declutter the 6-control Done footer.
  8. Pick: show partition labels/filesystems (discovery has `label`),
     drop the duplicated serial "characters 1 to 14" line, compact rows,
     double-click to review, sort internal first.
  9. "Check disks again" (clears owner tick + confirmations) is a casual
     footer link on Confirm/Review; inconsistent utility sets per screen.
  10. Pre-boot: unsigned Windows launcher (SmartScreen), one-click
     "restart to boot options", detect Intel VMD/RST for the empty state.
- Constraints: any confirm-token, disk-selection or nwipe-flag change is a
  `safety:` commit with tests; claims per docs/claims.md; SSD
  sanitize/secure-erase is outside the current safety boundary (owner).
- NEXT: owner picks items; implement locally, then final hosted gate.

## BW-127-QR — Photo record (QR erase summary) on the result screen (IMPLEMENTED; HOSTED GATE, PHONE SCANS, MERGE PENDING)

- Status: implemented and committed as `adaaef1` on branch
  `feat/qr-erase-summary-127` (worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`). Base: PR #94
  head `9c16e13` plus local docs commits `0f8f5e0`, `fdaaa44`, `13322c1`.
  2026-11-02, Claude. NOT Done: the Linux/hosted gate, phone-camera scans
  and native-speaker review are open, and nothing is on main. It depends on
  PR #94, which is unmerged (owner decision).
- Owner decision (2026-11-01, in chat): "Go with all of the best options that
  optimize for user experience and convenience while also factoring in safety
  and ease of use. I approve all of that." Applied:
  - Fields: header "Beamo Wipe erase summary. Not a certificate."
    - Result: the exact on-screen outcome.
    - Disk, Capacity, and the identifier the disk card shows: the full Serial
      number, or Hardware ID when the disk reports no usable serial. Including
      Hardware ID is a judgment call so serial-less disks stay identifiable.
    - Method.
    - Started/Ended (clock not verified), when validated.
    - Elapsed, when known.
    - Report: saved to USB with the first 12 hex of the result.json checksum,
      saved (sharing copy), not saved, or could not be stored.
    - Software: Beamo Wipe version, 8-char build id, nwipe version.
    - Not included: URL, support code, path, warnings, logs.
  - Changed from the proposal:
    - No separate Verification line; Result already states it.
    - 4 px modules at every size, so no "Keep a record" button is needed.
    - The record is placed after the next steps and any check warnings, so it
      never pushes a "not a pass" warning down.
  - Encoding: plain UTF-8 text in the session language with RESULT.txt
    labels. QR uses ECC M, a 4-module quiet zone and a UTF-8 ECI (26) header.
  - Wording:
    - "Keep a record without a USB"
    - "Photograph this code to keep a record of this erase. It is a summary,
      not a certificate."
    - "Your phone's camera shows it as text. No app or internet is needed.
      The photo shows the disk's serial number."
  - Report help: 7 sections become 4, with "No second USB? Photograph the
    code" first. USB export is unchanged. The `REPORT_MEDIA_WHAT` Owner note,
    claims.md and the 5 helper pages now mention the photo option.
- Gating (never shown):
  - screen != DONE;
  - evidence still saving or finishing;
  - `stop_unconfirmed`;
  - a pinned nwipe may still run, or recovery is busy;
  - the result cannot be repeated exactly.

  Preview shows a sample with no disk identity. Nothing is written anywhere.
- Files:
  - `src/beamo_wipe/erase_record.py` (new);
  - `wizard.py`, `ui/tk_wizard.py`, `ui/accessible_wizard.py`,
    `ui/console_wizard.py`, `gallery.py`, `copy.py`, `lang.py`,
    `locales/{fr,de,es,it}.py`;
  - `helper/*.html`;
  - docs: `claims.md`, `screens.md`, `screen-reader.md`,
    `report-shutdown.md`, `development.md`;
  - `THIRD_PARTY.md` (python3-qrcode 7.4.2-2, BSD-3-Clause, already in the
    image; no new package);
  - package-list comment;
  - tests: `tests/test_erase_record_127.py` (new, 86 cases),
    `tests/test_accessible_runtime.py` (GTK record test, 4 cases),
    `tests/test_screen_hierarchy.py` (new headings).
- Checks run. Windows host only: WSL fails with I/O errors and may not be
  restarted. Used a scratch fcntl/realpath shim; see memory
  `windows-native-test-route`.
  - `test_erase_record_127.py`: 85 passed, 1 skipped (Windows Tk start-up
    flake). Decodes every outcome in all 5 languages (zxing-cpp), and covers
    evidence-save failure, gating, no truncation, the Tab cycle and 800x600
    clipping at 3 text sizes.
  - qrcode 7.4.2 and 8.2: 55/55 (5 languages × 11 outcomes) decode exactly,
    with ECI 26 present.
  - 12 rendered Tk screenshots: 12/12 decoded by zxing-cpp and by OpenCV
    Aruco. Sizes 800x600, 1280x820 and 1600x1000; large and extra text; fr
    and de; evidence error; preview.
  - ruff (full plus both S-selections): pass. mypy `--platform linux`: pass.
  - Baseline-diff of 106 UI, copy and wizard test files: only regressions
    found were Italian 800x600 clipping and a lost FAT32/exFAT sentence; both
    fixed. The 12 focused report, language and helper files now show the same
    failure set as baseline (Windows-only failures).
  - 5 Tk layout files time out on Windows in both trees: adaptive_layout,
    ui_fit, tk_runtime, reflow_large_text, header_caption_fit. NOT verified
    locally.
- Not run / open:
  - full Linux pytest at Xvfb 72 DPI, including the 5 files above;
  - GTK/Orca tests (no gi on Windows), including
    `test_accessible_done_reads_the_erase_record_as_text`;
  - `test_result_tab_order_reaches_report_without_shutdown` (Linux fixture);
  - CI decodes with pyzbar/zbar; its handling of ECI is unverified until it
    runs;
  - ISO build and QEMU on Blacksmith `ci.yml`. Not dispatched: the paid gate
    needs the owner's choice of route (below);
  - phone-camera scans with two apps against the screen and against a photo
    of it (needs a person with a phone);
  - native-speaker review of the new fr/de/es/it strings;
  - browser-preview screenshot (Windows demo disks are not eligible); its
    content is covered by `test_gallery_preview_shows_the_sample_record`.
- Screenshots (scratch, not committed):
  `C:\Users\USERNAME\dev\BeamoTech\qr127-scratch-20261101\shots-before\` and
  `shots-after\`.
- NEXT (owner chooses):
  1. Fold this commit into PR #94, or open it as a PR after #94 merges. The
     PR's hosted `ci.yml` run is the final gate.
  2. Or dispatch `ci.yml` on `feat/qr-erase-summary-127`.

  Then scan the result screen with two phone camera apps (iOS Camera and
  Android Camera / Google Lens) on a monitor and from a photo. Fix any
  failure and rerun. Merge to main only after all of these pass.

## BW-128-WARN — One erase warning per screen (IMPLEMENTED LOCALLY; HOSTED GATE, NATIVE REVIEW, MERGE PENDING)

- Status: implemented on branch `feat/single-erase-warning-128` (stacked on
  `feat/qr-erase-summary-127` at `2a79067`, which sits on PR #94 head `9c16e13`),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`.
  2026-11-02, Claude. NOT Done: the Linux 72 DPI suite, GTK/Orca runtime and
  ISO/QEMU gate have not run, the translations need native review, and
  nothing is on main (it depends on unmerged PR #94 and #127).
- Problem (UI review item 2): Owner said "Everything on that disk will be
  erased. You cannot get the files back." and then "erasing it also
  removes…"; Confirm's yellow box said "Every file … will be erased. You
  cannot get them back." and then "Erasing it also removes…"; Review showed
  a gray "This selected disk shows Windows partitions. Erasing it also
  removes…" line above the red "This will erase … You cannot get the files
  back." callout.
- Change (copy only; no disk-selection, token, countdown, method or nwipe
  change, so not a `safety:` commit):
  - `copy.py`: new shared `ERASE_EVERYTHING`, `ERASE_EVERYTHING_WINDOWS`,
    `ERASE_EVERYTHING_SYSTEM`, `ERASE_CANNOT_UNDO` and `erase_warning(disk,
    identity)`. Confirm = "Everything on <model>, <size> will be erased[,
    including Windows | including its operating system]. You cannot get it
    back." Review red callout = the same sentence with the serial/hardware
    ID. The system is named only when partitions show one (models.CONTENTS_*).
  - Owner `WHAT_BULLETS`: "Beamo Wipe erases everything on the disk you
    choose, including any Windows or Linux on it." / "Make sure you have
    copies of anything you want to keep." / platforms line (unchanged).
  - Removed: `PREPARE_WINDOWS/SYSTEM/DATA/UNKNOWN`, `CONFIRM_WARNING_TEXT`,
    `ERASE_NOW_TEXT`, `copy.prepare_selected`, `Wizard.prepare_text`, the
    gallery `prepare` field, and the Review gray line in Tk, GTK, curses and
    plain console. fr/de/es/it tables updated in the same key positions.
  - Helper pages (5 languages): "What this USB does" first paragraph now
    uses the Owner sentence, "You cannot get it back." and the backup line;
    the second paragraph no longer repeats the erase consequence.
  - Docs: `docs/screens.md` Owner/Confirm/Review rows; new strings added to
    the `docs/translations.md` native review checklist. `docs/claims.md`
    unchanged (no new claim).
- Warning inventory before the change (all surfaces, file:line at
  `2a79067`): copy.py:153-157 WHAT_BULLETS[0..1]; copy.py:184-199 PREPARE_*;
  copy.py:851 CONFIRM_WARNING_TEXT; copy.py:852 ERASE_NOW_TEXT; Owner
  tk_wizard.py:3347, accessible_wizard.py:433, console_wizard.py:836 and
  1358, gallery.py:561 (+ JS owner bullets); Confirm tk_wizard.py:4265,
  accessible_wizard.py:510, console_wizard.py:945 and 1510, gallery.py:164
  (+ JS `panel("warn", d.warning)`); Review gray line tk_wizard.py:4704,
  accessible_wizard.py:639, console_wizard.py:1028 and 1668, gallery.py:165
  (`prepare`, not rendered by the JS); Review red callout tk_wizard.py:4729,
  accessible_wizard.py:644, console_wizard.py:1030 and 1670, gallery JS
  `selected.eraseLabel`; helper/*.html:574-575.
- Tests: new `tests/test_single_erase_warning_128.py` (per-screen counts for
  Tk at 800x600 and 1280x820 x 3 text sizes, curses, plain console and the
  gallery; Review callout above the fold, bold red, the only red text, before
  the countdown, in all 5 languages x 3 text sizes; shared-sentence and
  retired-string checks in all languages). New GTK test
  `test_accessible_screen_reads_one_erase_warning_before_the_action` in
  `tests/test_accessible_runtime.py` (count, ALERT role, arrival focus,
  warning before the action). Updated: test_copy, test_prepare_aftercare,
  test_contents_efi_token_pass13, test_contents_os_layouts_20261028,
  test_accessibility_lowres, test_accessible_runtime, test_adaptive_layout,
  test_console_parity, test_console_enter_interleaved_pass25_ui,
  test_tk_runtime, and test_curses_review_page_pass18_ui (terminal 16 -> 14
  rows so the paged-warning safety scenario still starts below page one).
- Checks (Windows-native route; WSL still fails with I/O errors):
  - On the baseline tree the new file fails 51 cases (every rendered count,
    including all 12 Tk per-screen cases); on the change all non-extra cases
    pass.
  - ruff (all CI selections), compileall and `mypy --platform linux`: pass.
  - Per-file comparison of 213 related files (scratch
    `warn128-scratch-20261102/pf-{base,new}.txt`): new-only failures were
    test_curses_review_page_pass18_ui (fixed above), test_laptop_power_ui
    [size1-what] (passes on two reruns; flake) and test_usb_report_workflow
    (disk filled while both trees wrote its ~537 MB fake image at once; not
    rerun because C: has ~220 MB free; untouched code).
  - Final focused run of the 7 most affected files: exit 0.
  - Screenshots: `warn128-scratch-20261102/shots-{before,after}/` (Owner,
    Confirm, Review at 800x600/1280x820, large text, fr/de/es/it);
    console renders `console-{before,after}.txt`.
- Not run / blocked:
  - Tk at the Extra-large text size on Review: on this Windows host Tk's
    idle layout never settles (baseline and change alike; also with 72 DPI
    scaling). Linux CI covers it, including the new above-the-fold test.
  - GTK/Orca runtime tests (need Linux GTK), full `python3 -m pytest`,
    ISO build and QEMU: hosted `ci.yml` gate only.
  - Intermittent Windows Tcl start-up failures ("couldn't read file …
    No error") plus WSL I/O errors and a full C: suggest a host storage
    problem; owner should check the disk.
  - #180 and #181: not found in the repo, the backlog or GitHub issues (the
    full UX list was given only in chat); nothing changed for them.
- NEXT: owner chooses the hosted-gate route for #94 + #127 + #128 (fold into
  PR #94 or dispatch `ci.yml` on this branch); after a green gate and native
  review, merge in order #94 -> #127 -> #128. Do not push to main before that.

## BW-129-TOKEN — Confirm asks for marked serial characters (IMPLEMENTED LOCALLY; HOSTED GATE, NATIVE REVIEW, MERGE PENDING)

- Status: implemented on branch `feat/serial-suffix-token-129`, stacked on
  `feat/single-erase-warning-128` (`39316c9`) -> #127 -> PR #94 `9c16e13`;
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`.
  2026-11-02, Claude. SAFETY change (confirmation token): `safety:` commit.
  NOT Done: Linux 72 DPI suite, GTK/Orca runtime, ISO build and the QEMU
  gate (whose guest helper derives the token) have not run; translations
  need native review; nothing is on main.
- Problem (UI review item 3): the prompt printed the answer ("Type these 4
  characters so we know it is the right disk: 3456"; most disks "…: 256"),
  so owners could copy it without reading the disk card.
- Rule (safety.confirm_spec, documented in docs/screens.md "Confirmation
  characters"): the last 4 characters of the identifier the card shows
  (serial; hardware ID/WWN as printed when no serial), more characters while
  another listed disk (incl. the protected Beamo USB) ends the same way or
  the ending equals another disk's size label, full ID or a kernel name;
  "whole serial/hardware ID" when every character is needed. ASCII letters
  and digits only. Missing, shorter than 4, or an ending with a space,
  punctuation or non-ASCII keeps the older rule (prompt prints size label /
  same-size suffix / full ID), else AMBIGUOUS_IDENTITY as before. The
  prompt names field and count, never the characters ("Type the last 4
  characters of the serial number shown above."); duplicates add "Another
  listed disk ends with the same last 4 characters, so more are needed."
- Comparison (#156 decision): unchanged `token_matches` — outer whitespace
  ignored, case-insensitive, nothing else (no inner spaces, no partial, no
  auto-fill). Launch still recomputes the token from the rediscovered list
  (assert_ready_to_wipe) after the identity check, so serial/size/WWN/path
  changes are rejected and a new lookalike disk makes the typed characters
  too short (TOKEN_MISMATCH). The token is never logged or exported.
- Marking: Tk keeps the whole serial in one label and places a boxed
  (1 px INK) and underlined (2 px bar) copy of the ending exactly over those
  characters (`_mark_token`, `CONFIRM_MARK_BG` fill); GTK identity text gets
  Pango double underline + bold + tint and is focusable/selectable on
  Confirm so Orca reads it by character, entry accessible name = full
  instruction; curses, plain console use `[brackets]`; web preview uses a
  `<mark>` with outline + underline. `DiskIdentityView.token_start/end`,
  `token_marked_id`; `copy.confirm_prompt(spec, console=)`.
- Files: safety.py, models.py (ConfirmSpec.in_card), identity.py, copy.py,
  locales fr/de/es/it (7 keys), ui/tk_wizard.py, ui/accessible_wizard.py,
  ui/console_wizard.py, gallery.py; docs/screens.md, runbook.md,
  accessibility-lowres-matrix.md, translations.md.
- Tests: new `tests/test_card_token_129.py` (normal serial, punctuation /
  space / non-ASCII endings, missing/short serial, WWN fallback, 4-char
  serial, duplicate endings incl. boot USB and size collisions, duplicate
  serials, pairwise "no disk accepts another's token" over mixed fleets,
  partial/padded input, #156 whitespace/case, no auto-fill, rediscovery:
  serial change keeping the ending, size/WWN/path change, new lookalike disk;
  curses, plain console, gallery, all languages, Tk mark position at 2 sizes
  x 2 text sizes). New GTK test in test_accessible_runtime.py. Updated
  old-rule expectations: test_confirm_token, test_compatibility_matrix,
  test_capacity_and_unknown_type (size-label fallback kept with no serial),
  test_contents_efi_token_pass13, test_identity,
  test_console_confirm_utility_tokens_pass34_ui (peer forces whole word),
  test_console_fallback_complete, test_security_hardening_new and
  test_serial_comparison (escaping of every serial slice),
  test_usb_report_workflow (QEMU guest token = numeric serial 0001; helper
  computation reproduced for serials 0001-0005 x 3 boot sizes).
- Checks (Windows-native route; WSL still broken): behaviour probe on the
  baseline fails 6/8, passes 8/8 on the change (scratch
  `token129-scratch-20261102/probe-results.txt`); ruff (all CI selections),
  compileall, mypy --platform linux pass; per-file comparison of 102
  token-related files (pf-base/pf-new1): every new-only failure was an
  old-rule expectation, now updated; Confirm-related Tk tests in
  tk_runtime/ui_fit/reflow/adaptive (6 sizes) pass. Screenshots
  `token129-scratch-20261102/shots-{before,after}/`, console diff
  `console-{before,after}.txt`.
- Not run here: test_usb_report_workflow (fixtures need ~2.6 GB; C: has
  ~150 MB), GTK/Orca tests, full pytest, ISO/QEMU. Related #148/#152/#156:
  not found in repo/backlog/issues; #156 comparison decision recorded above.
- NEXT: hosted gate with #94/#127/#128 (owner chooses route); native review;
  merge in order #94 -> #127 -> #128 -> #129.
- 2026-11-02 / Claude (Opus 5.5), hosted gate. Owner asked to use free CI
  allowances. Findings: repo is public, so GitHub standard runners are free
  (Oct runner minutes $0 net; Actions storage was billed $0.51 org-wide);
  ci.yml uses Blacksmith labels (switching would be a workflow change).
  Blacksmith free tier 3,000 2-vCPU min/month per org, overage billed;
  org estimate from GitHub job timings (dashboard not accessible): Oct
  ~36,700 (mostly beamo-flasher), Nov 1-2 ~1,100. GCP not used (legacy per
  this guide). One `workflow_dispatch` of ci.yml on
  `feat/serial-suffix-token-129` @ c313878: run 41493625767 FAILED (Linux
  image gate 201 failed / 14,025 passed; Windows launcher tests passed; ISO
  and QEMU not reached). Causes: (1) #129 `_mark_token` did float() on
  `cget("bd")`, a Tcl_Obj on Debian 12 Tk 8.6.13; the TypeError retired the
  wizard on every Confirm screen (as 9aad14a); (2) #127
  `test_erase_record_127._decode` imported numpy, absent in the CI image.
  Plus the intended negative-test failure. Fixed: distances via
  winfo_fpixels(str()), TypeError caught and the mark hidden; new test
  `test_tk_mark_survives_distances_returned_as_tcl_objects` (fails on the
  old code with TypeError, passes now); Pillow-only zbar canvas
  (pixel-identical to the numpy canvas, zxing decodes it). zbar decode with
  ECI UTF-8 still unverified locally (pyzbar DLL needs a missing VC++
  runtime). Local: test_card_token_129 and test_erase_record_127 pass; CI
  ruff selections and mypy pass. X11-only Tk files skip on Windows by
  design. Two #128 Tk cases at 800x600 extra text
  (LAST_CHANCE; review callout extra-en) hang locally on #128, #129 and the
  fix alike; they passed in the hosted run. If #127 merges alone it needs
  the numpy fix too.
- Run 41518189715 on 71f06f6 (5fa1633 numpy-free decode + 71f06f6 Tcl_Obj
  mark fix): source tests, ISO and most QEMU passed; FAILED at
  bios-quick_zero: "never emitted a new exact marker
  BEAMO_WIPE_CONFIRM_MATCHED". Cause (harness, not product): the BIOS
  method boots attach the ISO with -cdrom, QEMU's default IDE serial is
  QM00003, and the quick_zero target serial 0003 shared its last 4. The
  guest rightly listed both and fell back to the older rule; the host helper
  models the boot media with no serial and typed 0003. Fix: CD-ROM-booted
  targets now use 7001/7002/7003 (UEFI default 7001); USB journeys keep
  0004/0005 (boot media serial BEAMOBOOT). New test
  `test_cdrom_booted_targets_keep_their_own_confirm_characters` checks each
  target against QM00001..QM00012. Local QEMU-related test failures are
  identical to the baseline's 19 Windows-environment failures.
- Run 41528619370 on 4fa4c15: source tests, ISO, all six BIOS method
  journeys (every Confirm matched, erase, report export), bios/uefi-usb,
  troubleshoot, speech and Secure Boot boots passed. FAILED at
  bios-sata-usb after Erase now: "never emitted a new exact marker
  BEAMO_WIPE_KEY_RETURN_RELEASED" (qemu-verify.sh send_key_for_marker
  release wait, 20 s, key-up retried at 5 and 10). Guest serial evidence
  (artifact ci-evidence-4fa4c15...-41528619370-1): the SATA erase reached
  WORKING and DONE before any Return release was acknowledged, and none
  followed on DONE. In the green PR #94 run (41300394923) and in all six
  method journeys here, the release was acknowledged during WORKING,
  before DONE. Not a Confirm/#129 step; the stack did not change key
  bindings (root <KeyRelease-Return> -> after_idle _release_return ->
  arm_done_keyboard). Unproven whether this is a timing race (fast 64 MB
  AHCI erase) or a DONE-screen effect of #127's record drawing; if the
  release is lost, Done stays unarmed until the next Return press/release.
- NEXT (owner decision): either one more ci.yml run on 4fa4c15+ to test
  the race hypothesis, or first investigate DONE-screen release handling
  (#127) in a Linux X11 guest. Then native review and the merge order.

## BW-130-STEPS — Preparation sub-steps in the step bar (IMPLEMENTED LOCALLY; HOSTED GATE, NATIVE REVIEW, MERGE PENDING)

- 2026-11-02, Claude (Opus 5.5). Branch `feat/step-progress-130` (stacked on
  `feat/serial-suffix-token-129` @ 946c622), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #130
  (UI review item 4) with #138 (one set of names) and #166 (Review last
  before Erase); #138/#166 are not recorded in this repo.
- Owner decision (2026-11-02, in chat): sub-steps, keeping the three stages
  Preparation -> Erase -> Result; step names reuse the start-screen roadmap.
- What changed: `wizard.BACK_SCREENS` (Back now uses it), `PREPARATION_PATH`
  (Back chain from Review: keyboard, owner, pick, confirm, method, review),
  `STEP_VARIANTS` (WHAT->owner, PICK_EMPTY/PICK_BLOCKED->pick,
  CHECKING->review), `journey_step_for()` and `Wizard.journey_step`
  (detours keyboard/Advanced/report help follow where they were opened;
  disk help, limits follow Back). `copy`: STEP_NAME_* (Check keyboard,
  Confirm ownership, Choose a disk, Confirm its identity, Choose a method,
  Review and erase), STEP_CAPTION "Step {n} of {total} · {name}",
  STEP_SPOKEN, `journey_step_caption/short/announcement`, `splash_roadmap()`
  (replaces SPLASH_ROADMAP; now adds Choose a method). Tk header shows the
  caption right of the brand (stepper narrows to leave room, hides if the
  stage names would not fit; caption falls back to "Step N of 6", never
  cut); strip fills the Preparation segment by step. GTK heading ATK
  description "Preparation, step N of 6: <name>."; curses/plain console
  header carries the same text (80 cols full, narrower "Step N of 6", very
  narrow dropped as before to protect the 16-row pick view). Web preview
  gets per-screen captions/strip fill from the same Python tables. fr/de/
  es/it strings added (native review pending, docs/translations.md).
- Files: wizard.py, copy.py, gallery.py, locales/{fr,de,es,it}.py,
  ui/tk_wizard.py, ui/accessible_wizard.py, ui/console_wizard.py,
  docs/screens.md, docs/translations.md; tests: new
  tests/test_step_progress_130.py (path = Back chain, every screen classed
  once, distinct labels, variants/detours on the real wizard, empty/blocked
  scenarios, erase/result fallback, roadmap = step names in 5 languages,
  console, web preview, rendered Tk header at 800x600/1280x820 x 3 text
  sizes, 4 languages at 800x600 standard/extra, strip fill), GTK test in
  test_accessible_runtime.py; updated test_journey_stages.py,
  test_ui_polish_20261027.py, test_ui_system.py (old "Preparation only"
  header expectations; still no "of 8", no percent).
- Checks (Windows-native; WSL broken): new tests pass (non-Tk 32/32; all 15
  Tk cases individually; one full-file run had a local Tcl flake that
  passes alone). Per-file comparison of 155 related files vs the
  untouched branch head: new-only failures were the 4 old-header
  expectations (updated) and ROADMAP_ARROW in the translation sweep (made
  private); the rest pass alone or fail identically on the baseline
  (export worker st_rdev, canvas progress). ruff (CI selections), mypy
  --platform linux, compileall pass. Screenshots
  `C:\Users\USERNAME\dev\BeamoTech\step130-scratch-20261102\shots-{before,after}\`,
  console/GTK text `console-{before,after}.txt`.
- Not run here: GTK/Orca runtime test (no gi), full pytest on Linux at
  72 DPI, ISO/QEMU, web preview in a browser (payload checked by test).
  Review at 800x600 extra text is skipped on Windows only (pre-existing Tk
  idle-layout loop); Linux CI runs it.
- NEXT: hosted ci.yml on the stack (#94/#127/#128/#129/#130; also tests the
  open SATA release-ack question in BW-129-TOKEN); native translation
  review; merge in order #94 -> #127 -> #128 -> #129 -> #130.

## BW-131-LANG — Language first; its usual layout follows (IMPLEMENTED LOCALLY; HOSTED GATE, ORCA VOICE, NATIVE REVIEW, MERGE PENDING)

- 2026-11-02, Claude (Opus 5.5). Branch `feat/language-first-131` (stacked
  on `feat/step-progress-130` @ 979b5ff), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #131
  (UI review item 5); #139/#140/#155 are not recorded in this repo.
- What changed: `keyboard.LANGUAGE_LAYOUTS` (en->us, fr->fr, de->de,
  es->es, it->it; shipped layouts only) and `LANGUAGE_ALTERNATIVE_LAYOUTS`
  (en->gb, es->latam, named as the obvious alternative; nothing else
  guessed). `Wizard.choose_language()` (used by every language picker):
  applies the language; on the keyboard screen it also applies the mapped
  layout through `_apply_layout_locked` (the same OS-apply + authorization
  invalidation as a manual pick) unless the person picked a layout
  (`layout_chosen`, notice "kept") or owner tick / disk / typed confirmation
  / authorization exists (notice "stays", layout untouched). Failed apply:
  old layout kept, existing failure message. `set_language()` unchanged
  (never touches the layout). Notice text `copy.keyboard_layout_notice`
  ("Keyboard set to AZERTY (French) to match Français. Keys do not match?
  Choose your keyboard below."). `lang.LANGUAGE_PICKER_LABEL` ("Language ·
  Langue · Sprache · Idioma · Lingua", untranslated). Tk: picker above the
  title, first in focus (initial focus on the chosen language), Left/Right
  and Space choose, Enter continues (radio-group keys; QEMU's Return still
  reaches Owner), focus remembered across redraws (layout card / check
  box), notice above the layout cards, HINT_KEYBOARD now starts
  "Left/Right" (key caps added in Tk and web). GTK: picker right after the
  heading, arrival on the chosen language, notice before layouts. Curses:
  language line + notice under the header, always on screen (F2 cycles);
  plain console lists L1..L5 first. Web preview: language first, page
  starts on its language's layout with the notice; Confirm's keyboard line
  follows the layout.
- Files: keyboard.py, lang.py, wizard.py, copy.py, gallery.py,
  locales/{fr,de,es,it}.py, ui/tk_wizard.py, ui/accessible_wizard.py,
  ui/console_wizard.py, docs/screens.md, docs/translations.md; tests: new
  tests/test_language_first_131.py (mapping, own names, auto-pick per
  language, back to English + UK alternative, Spanish + Latin American,
  manual override sticks, progress keeps layout and answers, off-screen and
  programmatic changes never touch layout, failed apply, preview reset,
  token comparison after each auto layout incl. partial/inner-space/other
  disk rejected, later manual change still clears confirmation, curses,
  plain console, web preview x5 languages, Tk first on screen/focus at
  800x600/1280x820 x 3 text sizes, French re-render incl. header/footer/
  primary, arrows+Enter, layout focus kept, Tk confirm box token per
  layout); GTK test in test_accessible_runtime.py; updated
  test_keyboard_layout.py, test_tk_keyboard_option_pass23_ui.py,
  test_ui_system.py, test_language_selection.py (old order/focus/regex).
- Checks (Windows-native): #131 tests 26 non-Tk + 14 Tk pass. Per-file
  comparison of 123 related files vs 979b5ff: new-only failures were the 4
  intended expectation changes (updated, pass); others were Tcl start-up
  flakes (pass alone), Windows cp1252 source reads (pass with UTF-8, as on
  Linux) or the sparse checkout without docs/evidence (environment). ruff
  (CI selections), mypy --platform linux, compileall pass. Screenshots
  `C:\Users\USERNAME\dev\BeamoTech\lang131-scratch-20261102\shots-{before,after}\`,
  console `console-before.txt`.
- NOT DONE: Orca speaking in the chosen language. Bookworm's Orca 43 speaks
  with its configured voice; the live image has no locale data, and
  switching would need restarting/reconfiguring Orca mid-session, which
  cannot be verified here (needs a Linux X11 + Orca + espeak-ng run). GTK
  labels and names do switch immediately. Owner decision needed.
- Not run here: GTK/Orca runtime tests (no gi), full Linux pytest, ISO/QEMU,
  real setxkbmap/loadkeys on the live image, browser check of the web view.
- NEXT: hosted ci.yml on the stack; Orca-voice decision; native review;
  merge #94 -> #127 -> #128 -> #129 -> #130 -> #131.

## BW-132-WORKING — Working screen reads at a glance (IMPLEMENTED LOCALLY; HOSTED GATE, ORCA SPEECH, NATIVE REVIEW, MERGE PENDING)

- 2026-11-02, Claude (Opus 5.5). Branch `feat/working-screen-132` (stacked
  on `feat/language-first-131` @ e319a6c), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #132
  (UI review item 6). Ref #133/#167/#168 are not recorded in this repo; not
  implemented here (the sound toggle already sits on Working).
- What changed: shared `ProgressView` glance in progress.py
  (`glance_percent` clamped to 99% on Working, `glance_headline`
  Starting…/Stopping…/Finishing…, `glance_time` "About N left" only from the
  existing gated estimate via `time_left()` (same upward rounding) else
  "Running for N", `glance_step` "Step k of n: Overwriting / Overwriting
  (pass i of n) / Checking (verification)" or the mismatch warning,
  `glance_stale`, `glance_notes`, `stopping_text`, `spoken_summary`) and
  `ProgressAnnouncer` (milestones >=5 s apart, else <=1 per 60 s). No parser,
  estimate-gate, runner or completion change; timing_text/status_text kept.
  Tk: big percent / Starting… slot, time line, step line, stale warning band,
  small notes; hidden lines collapse; tighter card on short windows; bar
  capped below full. Stopping screen: step + elapsed. GTK: one focusable
  label (large first line) + Gtk.ProgressBar named "Erase progress", both
  changed only when the announcer fires. Curses: same lines first. Plain
  console: paced summary. Web preview: same glance. Locales fr/de/es/it.
- Files: progress.py, gallery.py, locales/{fr,de,es,it}.py,
  ui/tk_wizard.py, ui/accessible_wizard.py, ui/console_wizard.py,
  docs/screens.md, docs/progress-timing.md, docs/translations.md,
  docs/accessibility-lowres-matrix.md. Tests: new
  tests/test_working_glance_132.py (38 non-Tk: starting/unknown/overwriting/
  verifying/stale/stopping/quick zero/three overwrites/mismatch, never 100%,
  time-left rounding, no-estimate, live wizard model, announcer pacing incl.
  a 10-hour bound, 4 locales, curses lines, plain console pacing; 18
  rendered Tk: 5 states x 3 text sizes at 800x600 on the live window, Stop
  present, Stopping text, lines hide/collapse); GTK expectations in
  test_accessible_runtime.py; updated expectations in test_tk_runtime,
  test_ui_fit_20261027, test_slow_unusual_interactions, test_preview_parity,
  test_console_pick, test_hidden_failures_visible, test_wizard_flow,
  test_console_escape_repeat_20260924, test_accountable_audit_2026_09_03,
  test_progress_timing (plain console prints the glance),
  test_accessibility_lowres, test_gallery_working_focus_pass35_ui (stub).
  Constant named GLANCE_OVERWRITE_ROUND (CI ruff S105 flags "*_PASS").
- Checks (Windows-native, 2026-11-02/03): new file 38 + 18 pass; it fails
  on e319a6c (collection error: no glance API). Per-file comparison of 267
  related files vs e319a6c: every new-only failure was an intended
  expectation change (updated, pass); the remaining failures are identical
  on the baseline (native launch, environment). Both trees time out on
  test_adaptive_layout / test_reflow_large_text /
  test_single_erase_warning_128; run per test, only Windows Tk idle-loop
  hangs remain (Review extra 800x600; reflow[working-size0] hangs on the
  baseline too). ruff (CI selections incl. S rules), mypy
  --ignore-missing-imports (Linux platform), compileall and node --check of
  the web preview JS pass. Lab: doctor + plan --project wipe PASS
  (preparation level only; no adapter covers this branch). Screenshots in
  scratch work132-scratch-20261102 shots-before / shots-final (27 each,
  visible.txt; console.txt has curses frames).
- NOT VERIFIED: Orca actually speaking the paced summary or progress bar
  (no GTK/Orca here); GTK tests; full Linux pytest, including the Working
  tests that need a real fake-erase launch (test_canvas_layout progress
  card, test_slow_unusual delayed progress, test_operation_sequence,
  test_write_vs_completion); ISO/QEMU; 72-DPI Xvfb fit.
- Deferred by scope: Ref #133 (walk away + sound up front), #167
  (start/expected times), #168 (screen stays lit); not in this repo's
  backlog.
- NEXT: hosted ci.yml on the stack head (owner approval); Orca check on the
  image; native translation review of progress.GLANCE_*; merge order
  #94 -> #127 -> #128 -> #129 -> #130 -> #131 -> #132.

## BW-133-SOUND — Walk away; a sound when the result is ready (IMPLEMENTED LOCALLY; HOSTED GATE, REAL AUDIO/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/finish-sound-133` (stacked on
  `feat/working-screen-132` @ d1ec2a3), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #133
  (UI review item 7). Ref #168 (screen stays lit) not in this repo; not done.
- Design: the existing design ties one session setting (`sounds_enabled`)
  to the outcome sound, so the Working toggle "Play a sound when it's
  finished" IS that setting (the result screen's Sounds on/off). Each erase
  (`_arm_running_wipe` -> `_begin_finish_sound_locked`) turns it on unless
  the person explicitly chose on/off earlier this session; the state carries
  to the result. Availability: `sound.output_status()` (live + unmuted
  output) runs on the audio worker as a new `background=True` submission
  that is skipped when the worker is busy and never cancels the sound
  dialog's or a person's request; checked when Working opens (retry 5 s
  while unknown) and every 60 s. Copy: beep promised only when available
  and on; otherwise "You can leave the computer and check back later." or
  "Sound isn't available on this computer — check back later." + reason;
  toggle greyed (Tk greyed _CheckRow, GTK insensitive + ATK description,
  curses no O key) and ignored by the model. Laptop advice POWER_KEEP
  follows the walk-away line once (Tk Working now shows it; GTK/curses
  already did). Sounds per outcome unchanged: finished only for
  "verified", attention for everything else incl. Quick zero. Repeats:
  every 60 s, max 5 plays, stop on any key/click/control (Tk _nav/_on_key/
  root ButtonPress, GTK button/key, curses key, plain typed answer), sounds
  off, or leaving the result. Bell fallback: curses `curses.beep()`, plain
  `\a` once (it blocks on input), only when no output was found.
- Files: audio_jobs.py, sound.py, copy.py, wizard.py, gallery.py,
  locales/{fr,de,es,it}.py, ui/tk_wizard.py, ui/accessible_wizard.py,
  ui/console_wizard.py, docs/screens.md, docs/screen-reader.md,
  docs/translations.md. Tests: new tests/test_finish_sound_133.py (36
  non-Tk + 6 Tk); GTK test in test_accessible_runtime.py; updated
  test_console_parity, test_console_pick (x2), test_tk_runtime (x2),
  test_gallery_working_focus_pass35_ui (intended: default on, new label,
  one redraw on first availability answer, switch button in web preview).
- Checks (Windows-native, 2026-11-03): new 42 pass; all fail on d1ec2a3.
  Per-file comparison of 290 related files vs d1ec2a3: new-only failures
  were intended expectation changes (updated, pass) or test doubles without
  the new API (UI calls now getattr-guarded; pass); two Tk results that
  flipped pass 3/3 on both trees (Windows Tk flakes). Timed-out files run
  per test: remaining failures identical on baseline (native launch, tmp
  permissions, KP_Enter keysym) or the known Windows Review-extra hangs.
  ruff (CI selections incl. S rules), mypy, compileall, node --check pass.
  Screenshots: scratch work133-scratch-20261103 shots-before /
  shots-final-{yes,no} / shots-after-checking (visible.txt, console.txt).
- NOT VERIFIED: real PulseAudio output/mute detection and playback on the
  image, Orca hearing the check box, GTK tests, terminal bell on real
  hardware, full Linux pytest, ISO/QEMU. Bell is best-effort, never promised.
- NEXT: hosted ci.yml on the stack head (owner approval); live audio check
  on the image; native review of the new strings; merge order #94 -> #127 ->
  #128 -> #129 -> #130 -> #131 -> #132 -> #133.

## BW-134-RESULT — Plain result headline and a short "What next" list (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/plain-result-134` (stacked on
  `feat/finish-sound-133` @ 572d35d), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #134
  (UI review item 8). Refs #170/#171/#172 are coordination only (not in this
  repo's backlog record; not done). Proposal recorded first (9ea6d68).
- OWNER APPROVAL (2026-11-03, in chat): "I approve it all, just do whatever is
  best for the overall user experience and convenience while also
  maintaining security and safety overall." Choices made under that: item 4
  verified = option A (the note above already carries the SSD limit);
  failure headlines = F2; Quick zero item 4 as proposed; item 1 reworded
  surface-neutral ("Shut down when you have finished." — the console has no
  button; Enter shuts down).
- APPROVED ENGLISH WORDING (as shipped, `outcomes.py`):
  - verified (Everyday, Three overwrites): "Done — this disk was erased and
    checked". Note: "The check read the disk back after the last overwrite.
    It covers the storage the disk shows; on an SSD, the drive's controller
    decides what remains. Other disks were not erased."
  - unverified (Quick zero only): "Done — this disk was overwritten with
    zeros (not checked)". Note: "Quick zero does not read the disk back, so
    nothing confirms the overwrite reached every part. On an SSD, the
    drive's controller decides what remains. Other disks were not erased."
  - What next: 1 "Shut down when you have finished." 2 "When the computer
    is off, remove the Beamo USB." 3 "Keeping this computer? If this was its
    main disk, install an operating system before you use it again." 4
    verified "Giving it away or selling it? This disk is ready to pass on." /
    Quick zero "Giving it away or selling it? Erase it again with Everyday
    first — it checks its work."
  - Failures: verification_failed "Not confirmed — the check after the erase
    failed"; engine_failed "Not finished — the disk reported an error";
    process_failed "Not finished — the erase ended with an error";
    completion_missing "Not confirmed — the erase may not have finished";
    indeterminate "Not confirmed — the result is unknown"; interrupted "Not
    finished — the erase was interrupted"; cancelled "Stopped — you stopped
    the erase before it finished"; occupied "Not finished — the disk was in
    use"; open_failed "Nothing erased — the disk could not be opened";
    geometry_unusable "Nothing erased — the disk could not be used safely";
    start_failed "Nothing erased — the erase could not start";
    stop_unconfirmed "Not confirmed — the erase may still be running".
    Preview unchanged.
- Design: `ResultView` (and `message`) unchanged, so evidence, sharing-copy
  validation, the saved report/README, RESULT.txt (QEMU check), the photo
  record and support codes are untouched. New `outcomes.PlainResult` /
  `plain_result()`, `Wizard.result_plain` (unsaved-evidence replaced
  messages map to their outcome's headline; a recovered session's notice
  leads the note) and `Wizard.result_technical`
  (`recovery.technical_status`: "<message>. Result code: <code>").
  Surfaces: Tk heading + note + What next above the support identity, the
  technical line behind Show more; GTK heading, focusable note/list (What
  next is an ATK heading), Technical details expander; curses title + list
  on the first 80x24 page, technical line in the tail; plain console
  headline, list, technical line; web preview stop screens use the
  headline. Finished outcomes no longer show the separate POST_ERASE_BOOT
  note or the AFTERCARE_SUCCESS paragraph (item 3 and the note say it once).
- Files: outcomes.py, wizard.py, recovery.py, gallery.py, locales/{fr,de,es,
  it}.py (22 strings each, drafts), ui/{tk_wizard,accessible_wizard,
  console_wizard}.py; docs screens.md, screen-reader.md, translations.md,
  runbook.md, storage-and-controller-limits.md, README.md. Tests: new
  tests/test_plain_result_134.py (42 non-Tk + 10 Tk); a GTK test added and
  5 GTK expectations updated in test_accessible_runtime.py; updated
  test_separate_footer_actions, test_console_parity, test_outcome_heading,
  test_post_erase_boot (x3), test_prepare_aftercare (x2),
  test_rendered_visible_behavior (x3), test_result_presentations (x2) —
  all intended wording changes (headline/list instead of message/next step).
- Checks (Windows-native, 2026-11-03): new tests 52 pass; all fail on 572d35d
  except the ResultView-fields guard (passes on both by design). Per-file
  comparison of 91 related + 14 doc-test files vs 572d35d: new-only failures
  were the intended expectations above (updated; pass), Tk Tcl/init
  glitches (pass individually), the sparse worktree's missing
  docs/evidence/ (physical_acceptance_111, secure_boot_expectations,
  usb_verification_docs; the archive baseline has it), and tmp
  PermissionError / symlink-privilege failures identical on the baseline.
  ruff (CI selections incl. S rules), mypy --platform linux, compileall,
  node --check of the gallery script and git diff --check pass.
  Screenshots: scratch work134-scratch-20261103 shots-before / shots-after /
  shots-after-de (visible.txt, console.txt).
- NOT VERIFIED: GTK/Orca tests and speech (no GTK on this host), full Linux
  pytest at 72 DPI, ISO/QEMU, native review of the FR/DE/ES/IT strings.
- NEXT: hosted ci.yml on the stack head (owner approval); native review;
  merge order #94 -> #127 -> ... -> #133 -> #134.

## BW-135-REPORT — Guided Save a report panel; two-action result footer (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA, QEMU, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/report-panel-135` (stacked on
  `feat/plain-result-134` @ 1d69a67), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #135
  (UI review item 9). Refs #127/#145/#153/#175 coordination only.
- WHAT CHANGED: the result footer keeps two actions (Erase another disk,
  Shut down; preview: Close preview, Run again). Report saving is a
  "Save a report (optional)" panel (heading = `REPORT_STATUS_TITLE`, was
  "Report status") with five numbered steps: 1 insert a separate FAT32/exFAT
  stick; 2 live line ("Looking for a USB…", "Found: SanDisk Ultra, 16 GB
  (FAT32)", "More than one new USB stick…", "This USB is formatted NTFS — use
  a FAT32 or exFAT stick.", or the precise refusal + next step); 3 Save report
  to USB; 4 where it was saved + file names (existing receipt, Ref #35); 5
  remove the report USB. Save is greyed with "Save is available when one
  suitable USB is found." until exactly one eligible stick is found. Retry
  evidence save lives in the panel; on evidence failure the panel moves under
  the disk summary (Tk: Retry right after the warning headline) so it stays
  in the first 800x600 view (Ref #153). Greyed footer actions show a reason
  ("…come back when saving finishes" etc.) in the footer note.
- SOUNDS (Ref #175 not decided in this repo): Tk/gallery put Sounds: on/off
  and Hear again with the other settings utilities in the footer assist
  strip (Tab-reachable; focus kept on the toggle after pressing); curses
  keeps "O: Sounds … H: Hear again" as the settings line under the two-action
  line; plain console prints them after the report; GTK keeps the Sound check
  utility (it had no Done sound buttons). Relocate when #175 decides.
- SAFETY / DETECTION: `support_export.probe_report_usb` = one read-only
  `lsblk` scan through the export's own baseline (boot USB + erased target
  required) and `select_export_volume`; returns state + model/size label +
  filesystem name only (no path/serial). Never mounts, opens, writes or runs
  anything else (test patches subprocess/os.open/mkdir to fail). Wizard polls
  it on a background thread every 1.5 s only while a save is possible (Done,
  not preview, evidence gate ok, not exporting, not saved); redraw only on
  change; detection resets at each export claim (stick pulled mid-save is
  looked for again). Live probe only in the kiosk (dry_run=False, no injected
  exporter). Save still runs the unchanged export with its two scans; the
  evidence gate, exactly-one-new-USB rule, boot/target exclusion and
  FAT32/exFAT 1.0 support (confirmed in code: vfat FAT32 + exfat 1.0) are
  unchanged. No erase discovery, boot exclusion, nwipe argv, token, countdown
  or method change; commit uses `safety:` because report-USB discovery gained
  a new read-only caller.
- FILES: new `src/beamo_wipe/report_panel.py`; `support_export.py` (probe),
  `wizard.py` (probe wiring/polling, `report_panel`, `done_actions_reason`),
  `copy.py` (+27 strings; `REPORT_STATUS_TITLE`, `REPORT_HELP_STAGES` changed;
  `CON_DONE_SAVE`/`CON_DONE_RETRY` replaced by `CON_PANEL_*`), locales
  fr/de/es/it (drafts), `ui/tk_wizard.py`, `ui/accessible_wizard.py`,
  `ui/console_wizard.py`, `gallery.py`; docs screens.md, screen-reader.md,
  runbook.md, ADVANCED.md, README.md, translations.md.
- TESTS: new `tests/test_report_panel_135.py` (probe states incl. no USB, two
  USBs, NTFS/FAT16/ext4/HFS+/unknown, mounted/read-only/two partitions,
  protected disks, scan failure, read-only guarantee; every panel state incl.
  saving/saved/failed/removed mid-save/evidence/preview; wizard polling;
  Tk footer two actions in 9 states + preview, greyed-has-reason, two-Tab
  QEMU path, evidence Retry in first view, sounds by Tab + focus kept, live
  redraw keeps focus, text sizes; curses and plain console). GTK: one new
  test + export-stages test updated in test_accessible_runtime.py (not run
  here). Updated: test_rendered_visible_behavior, test_separate_report_status
  (+ the files listed under CHECKS).
- CHECKS: Windows-native (WSL down), 2026-11-03. New test file: 77 pass
  (53 non-Tk, 24 Tk run one by one); all fail on 1d69a67 (no report_panel
  module). Per-file comparison vs 1d69a67 of 294 related files plus 34
  doc/QEMU-script files: new-only failures were intended pins of the old
  footer/"Report status"/export-stage wording (updated: test_rendered_visible_
  behavior, test_separate_report_status, test_export_stages,
  test_erase_record_127, test_warning_success_differentiation,
  test_language_selection EXCLUDED probe states; ES "use" -> "utilice"), the
  #134 first-view and German 800x600 fits (fixed by putting the footer note
  beside the sound links), and environmental ones identical to the baseline
  or explained: tmp PermissionError (_done_wizard/write_evidence_atomic),
  Tcl init glitches (pass alone), WSL/gh 401, the sparse worktree's missing
  docs/evidence/. ruff (CI selections incl. S rules), mypy --platform linux,
  compileall, node --check of the gallery script (en, de), bash -n
  qemu-verify.sh and git diff --check pass. QEMU: qemu-verify.sh now waits
  for BEAMO_WIPE_REPORT_USB_FOUND (fixed state-name marker emitted by Tk)
  instead of a fixed 5 s sleep before Tab, Tab, Space.
- KNOWN DEBT: copy.report_aftercare / export_stage_lines / EXPORT_STAGE_*
  are no longer used by any surface (kept with their tests; remove and port
  those tests to report_panel in a follow-up).
- SCREENSHOTS: scratch `work135-scratch-20261103` shots-before (1d69a67),
  shots-after, shots-after-de (visible.txt), console.txt.
- NOT VERIFIED: GTK/Orca tests and speech (no GTK here), full Linux pytest at
  72 DPI (WSL down), ISO/QEMU (the qemu-verify Tab-Tab-Space save path now
  needs the live probe to find the hotplugged stick within its 5 s sleep;
  covered locally only by the Tk two-Tab test), real USB sticks, native
  review of FR/DE/ES/IT strings.
- NEXT: hosted ci.yml on the stack head (owner approval) incl. QEMU report
  save; native review; #175 decides the final sound-settings place; merge
  order #94 -> #127 -> ... -> #134 -> #135.

## BW-136-REFRESH — Check disks again cannot silently clear confirmations (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/refresh-guard-136` (stacked on
  `feat/report-panel-135` @ 05161a5), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-readiness-20261026`. Backlog #136
  (UI review item 10). Safety-adjacent: `safety:` commit.
- BASELINE (05161a5): the utility showed on What/Owner (no disk list); the
  Check disks again screen from Review/Confirm focused "Check disks again",
  so Enter or a second F5 cleared every confirmation; the Tk screen-reader
  switch (F8 / utility) rescanned directly from any screen, including
  Confirm/Review, with no question at all.
- CHOICE: guarded dialog, not hiding, on Confirm and Review (also Method,
  Advanced, Limits). Why: a person who replugs a disk at Review needs the
  rescan where they are; hiding would send them back through several
  screens to Pick, where the same reset happens anyway with less
  explanation. The guard keeps it reachable but deliberate: Cancel is the
  default and emphasised button, Enter/Esc keep the answers, a second F5
  does nothing, and only the outlined Check disks again button (curses C,
  plain console the typed words) clears them.
- WHAT CHANGED: wizard `REFRESH_DIRECT_SCREENS` (What, Owner, Pick,
  empty, blocked, disk help) and `REFRESH_OFFERED_SCREENS` (Pick family +
  Confirm, Method, Review, Advanced, Limits); `refresh_offered`,
  `refresh_guarded` (unknown origin fails closed), `open_refresh_confirm(
  then_reader=)` only on offered screens; `begin_refresh` refuses a direct
  scan from any non-direct screen (incl. report help opened after Owner), so
  no surface can skip the dialog. Accepting runs the unchanged
  begin/finish_refresh reset (same fields cleared, lands on Owner). Pick's
  dialog is unchanged (normal action). Tk, GTK, curses, plain console and the
  web preview follow; the Tk F8 reader switch opens the same guarded dialog
  on those screens and opens the reader after acceptance. Pre-launch
  rediscovery/identity comparison (`confirm_erase`) untouched.
- COPY: "Check disks again?" + "This clears your confirmations and you will
  start again from choosing a disk: you tick the ownership box again, then
  choose the disk." (the requested sentence, extended because a rescan
  lands on the ownership question before Pick); Cancel; hints; curses/plain
  keys. FR/DE/ES/IT drafts.
- FILES: wizard.py, copy.py, locales fr/de/es/it, ui/tk_wizard.py,
  ui/accessible_wizard.py, ui/console_wizard.py, gallery.py; docs
  screens.md, screen-reader.md, README.md, translations.md. Tests: new
  tests/test_refresh_guard_136.py; test_accessible_runtime.py (2 updated,
  1 added; GTK not run here).
- CHECKS: Windows-native (WSL down), 2026-11-03. New test file: 52 pass
  (41 non-Tk, 11 Tk run one by one); on 05161a5 all fail except the Pick-
  unchanged guard (passes on both by design). ruff (CI selections), mypy
  --platform linux, node --check of the gallery script and git diff --check
  pass. Per-file comparison of 264 related test files vs 05161a5 (finished):
  34 files had new failures; triaged one by one, none a product bug. Almost
  all exercised exactly what #136 changed (direct `refresh_disks()` from
  Review/Confirm, now refused; rescans from Owner, now not offered; a second
  F5 or Enter accepting from Review). Those tests were moved to the dialog or
  to Pick so each still checks its original property, and several now prove
  the guard (direct rescan from Review returns False and changes nothing; F5
  never accepts the guarded dialog in Tk, GTK fakes and the web preview; a
  fresh Enter in the curses guarded dialog cancels). Fakes gained
  refresh_offered/refresh_guarded. Web preview: REFRESH_OFFERED moved inside
  the sliced script region and inlined in draw(). Also fixed: ES/FR/DE/IT
  "clears" used the erase verb (c856f2b). After the fixes the remaining
  failures in those files match 05161a5 (Windows tmp PermissionError,
  sparse docs/evidence), and the Tk/Tcl ones pass one by one.
- SCREENSHOTS: scratch `work136-scratch-20261103` shots-before (05161a5) and
  shots-after (owner/pick/confirm/review/dialog-from-pick/dialog-from-
  review at 800x600 and 1280x820, visible.txt with focus).
- NOT VERIFIED: GTK/Orca tests and speech (no GTK here), full Linux pytest
  at 72 DPI (WSL down), ISO/QEMU, native review of FR/DE/ES/IT strings.
- NEXT: hosted ci.yml on the stack head (owner approval); native review;
  merge order #94 -> #127 -> ... -> #135 -> #136.

## BW-137-START — Start screen opening line (IMPLEMENTED, BRANCH PUSHED; HOSTED GATE, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/start-line-137` (stacked on
  `feat/refresh-guard-136` @ c856f2b), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-137-20261103`. Backlog #137 (UI
  review item 11); Refs #138/#181 coordination.
- WHAT CHANGED: `copy.SPLASH_TAGLINE` "You already started from this USB.
  Next you will pick a disk to erase." -> "Erase a disk in a few steps.
  Nothing is erased until you choose Erase now." Tighter than the suggested
  "until you confirm": the ownership tick and typed check are confirmations
  that erase nothing; only the separate Erase now (`BTN_ERASE`) starts it,
  so the line names that control. FR/DE/ES/IT drafts name the translated
  button. Tk, GTK (splash heading), curses, plain console and the web
  preview read the same string. Docs: screens.md Splash row,
  translations.md.
- TESTS: tests/test_copy.py — exact English line + names BTN_ERASE; every
  language names its BTN_ERASE; reading-level guard (2 sentences, <=10
  words each, words <=7 letters; Ref #181). The first five fail on c856f2b;
  the reading-level guard passes on both (the old line was short too).
- CHECKS: copy/intro/language/translation-consistency files 237 pass;
  ruff, diff --check. Screens: scratch work137-scratch-20261103
  shots-before/shots-after (en 800x600 standard/large/extra, 1280x820; de).
  Per-file comparison of 109 splash/gallery test files vs c856f2b
  (finished): no new failures from #137; the two new-only lines were
  environmental (docs/evidence absent in this worktree; a Tcl flake that
  passes alone).
- NOT VERIFIED: GTK/Orca speech, Linux pytest at 72 DPI, ISO/QEMU, native
  review.
- NEXT: finish comparison, push branch; hosted gate on the stack head
  (owner approval); merge after #136.

## BW-138-STAGES — One stage vocabulary for the start roadmap and header (IMPLEMENTED, BRANCH PUSHED; HOSTED GATE, GTK/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/stage-names-138` (stacked on
  `feat/start-line-137` @ 57bac5a), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-138-20261103`. Backlog #138 (UI
  review item 12); decided with #130 (step bar) and #166 (Review last before
  Erase); #180 coordination only.
- BASELINE: header = stages Preparation/Erase/Result (stepper >=1000 px,
  progress strip) + "Step n of 6 · <step>"; start roadmap = 4 of the 6 step
  names ("Choose a disk → Confirm its identity → Choose a method → Review and
  erase"), no Erase/Result; last step "Review and erase" blurred into the
  Erase stage; GTK, curses and plain console showed no roadmap; offline
  helper still had the pre-#130 roadmap.
- DECISION (one vocabulary): stages Preparation → Erase → Result everywhere
  (stepper, strip, spoken stage, roadmap, helper); steps inside Preparation
  keep the #130 names except `STEP_NAME_REVIEW` "Review and erase" ->
  "Review" (FR Vérifier, DE Prüfen, ES Revisar, IT Controllare): Review is
  the step before the Erase stage (#166) and must not say erase.
- WHAT CHANGED: `copy.roadmap_parts(path)` = ("Preparation (6 steps)",
  "Erase", "Result") from `JOURNEY_LABELS` + `len(PREPARATION_PATH)` (the
  header's "Step n of N" total); `splash_roadmap` joins them; new
  `ROADMAP_STAGE_STEPS` "{stage} ({count} steps)" (4 drafts). Roadmap added
  to the GTK splash (focusable label), curses and plain console splash.
  helper/index.html card now "Preparation (6 steps) → Erase → Result.
  Nothing is erased until you choose Erase now." Docs screens.md,
  translations.md.
- TESTS: new tests/test_stage_names_138.py (roadmap = header stages; one
  source: patching JOURNEY_LABELS moves roadmap, header caption and spoken
  stage together, step count follows the path; Review has no erase verb in
  5 languages; web preview + helper; consoles + GTK source; Tk splash
  roadmap vs header stepper canvas text). Updated test_step_progress_130.py
  (3 pins) and test_journey_stages.py (comment). New tests fail on 57bac5a.
- CHECKS: stage/step/journey/language/translation files 258 pass non-Tk;
  Tk cases 22 pass one by one; ruff, mypy --platform linux. Screens:
  scratch work138-scratch-20261103 shots-before (57bac5a) / shots-after (en
  800x600 all sizes, 1280x820; de). Per-file comparison of 180 related
  files vs 57bac5a (finished): no new failures from #138; the two new-only
  lines were environmental (docs/evidence absent in this worktree; a Tcl
  flake that passes alone).
- NOT VERIFIED: GTK/Orca speech, Linux pytest at 72 DPI, ISO/QEMU, native
  review.
- NEXT: run the comparison, push; hosted gate on the stack head (owner
  approval); merge after #137.

## BW-139-SETUP — Setup screen order: language, text size, keyboard (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/setup-order-139` (stacked on
  `feat/stage-names-138` @ 126bd2a), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-139-20261103`. Backlog #139 (UI
  review item 13); #131/#140/#141/#142 coordination only (not changed).
- BASELINE (126bd2a): Tk showed language picker, then the "Check your
  keyboard" heading, lead and limits, then text size, then layouts and the
  check. Tab order was already language -> size -> layouts -> check, but
  visually text size sat inside the keyboard part. 800x600 body 585 px in a
  457 px view (standard), 830/437 (extra): the screen scrolls.
- CHOICE: reorder in one screen, not split. A split adds a seventh
  Preparation step and an extra Continue for everyone, renumbers the #130
  step bar and #138 roadmap, and reworks the Keyboard-layout detour; the
  reorder gives each job its own labelled section with matching Tab order.
- WHAT CHANGED: Tk `_text_size_section` (bold "Text size", segmented
  choices, hint) between the language picker and the keyboard title;
  KEYBOARD_LIMITS moved under the layout cards it describes. GTK: Text size
  and keyboard lead become focusable ATK headings in that order; limits
  after the layouts. Curses/plain: text-size note (graphical only) before
  the keyboard part; the console no longer prints "Choose a size... You can
  change it later." (it cannot). Web preview: same three sections. No copy
  added or translated. Docs screens.md.
- TESTS: new tests/test_setup_order_139.py (plain, curses, web preview, GTK
  source order; Tk section positions, Tab order, 800x600 fit at all three
  sizes). On 126bd2a all fail except Tab order (already correct there).
- CHECKS: new tests 10 pass (4 non-Tk + 6 one by one); ruff, mypy
  --platform linux. Screens: scratch work139-scratch-20261103 shots-before /
  shots-after (800x600 standard/large/extra incl. -bottom, 1280x820;
  report.txt with body height and Tab order: after 613/457 standard,
  extra scrolls as before, footer intact). Per-file comparison of 52
  related files vs 126bd2a: PENDING (queued after #136-#138).
- NOT VERIFIED: GTK/Orca run and speech, Linux pytest at 72 DPI, ISO/QEMU.
- NEXT: comparison, push; hosted gate on the stack head (owner approval).

## BW-140-KEYCHECK — Guided keyboard check (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, REAL X/CONSOLE KEYMAPS, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/keyboard-check-140` (stacked on
  `feat/setup-order-139` @ 9d93be5), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-140-20261103`. Backlog #140 (UI
  review item 14); #131/#139/#155 coordination only.
- DESIGN: "Optional check: press the key labelled Z here." The active
  layout turns that physical key into a character; Z sits in a different
  place on QWERTY (bottom row), QWERTZ (top row 6th) and AZERTY (top row
  2nd), so one key separates the shipped families (`keyboard.check_key`,
  table `_FAMILY_LETTERS` by US-key position). Within QWERTY (us, gb, es,
  latam, it) letters and unshifted digits are identical — what the typed
  confirmation needs — so the match line promises only "letters and
  numbers". Results: match; other (suggest de / fr / the language's usual
  QWERTY else us) with one-click switch; unclear (another letter). Not one
  letter (Shift, dead keys, digits) is not an answer. Advisory: never
  switches by itself, never blocks Continue; a failed switch keeps the
  layout and shows the existing failure message.
- SURFACES: Tk reads the X keysym on <KeyPress> in the check box, shows the
  result (green/amber) and a Switch button, focus stays in the box. GTK
  reads Gdk.keyval_name, names the box with the prompt, shows the result as
  an ALERT label that takes focus (Orca speaks it), then the Switch button.
  Curses compares the produced character (keymap from loadkeys); result in
  the footer, F3 switches. Plain console: a single letter is checked, SWITCH
  switches. Web preview: same rule table from Python, aria-live result.
  KEYBOARD_LEAD now says "Then press one key below to check it."
- FILES: keyboard.py, wizard.py, copy.py, locales fr/de/es/it (8 strings +
  2 changed + lead; drafts), ui/tk_wizard.py, ui/accessible_wizard.py,
  ui/console_wizard.py, gallery.py; docs screens.md, screen-reader.md,
  translations.md. Tests: new tests/test_keyboard_check_140.py.
- CHECKS: new tests 69 pass (55 non-Tk incl. 7 layouts x 3 families, 14 one
  by one incl. simulated Tk key events for us/fr/de/gb/it and mismatches,
  800x600 at all sizes); on 9d93be5: 66 fail, 2 general guards pass, 1
  skipped. translation/language/keyboard_layout files pass; ruff, mypy
  --platform linux, node --check (en, de). Screens: scratch
  work140-scratch-20261103/shots-after (Z match, Y mismatch; 800x600 all
  sizes, 1280x820). Related-file comparison vs 9d93be5: PENDING (queued).
- NOT VERIFIED: real X keysyms under setxkbmap and real console keymaps on
  the live ISO (simulated events only here), GTK/Orca speech, Linux pytest
  at 72 DPI, ISO/QEMU, native review.
- NEXT: comparison, push; live-ISO keyboard check per layout in the QEMU
  worker (owner approval for hosted gate).

## BW-141-FINEPRINT — Keyboard-layout fine print behind Show more (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/keyboard-fineprint-141`
  (stacked on `feat/keyboard-check-140` @ 7865ea1), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-141-20261103`. Backlog #141 (UI
  review item 15); Ref #50 (shared Show more).
- WHAT CHANGED: `copy.KEYBOARD_LIMITS` (wording unchanged) is no longer in
  the keyboard screen's main view. Tk: behind the shared `_more_link` Show
  more control under the chosen layout's note (Tab: layouts -> Show more ->
  check box; focus stays on it when toggled). GTK: collapsed Gtk.Expander
  "Show more" with a focusable, selectable label (Orca: "Show more,
  collapsed"). Web preview: the same `moreLink` disclosure. Curses/plain
  console (no disclosure control): printed after the layout list instead of
  before it; curses first 80x24 page no longer shows it, Up/Down reaches it.
  Docs screens.md, screen-reader.md.
- MEASURED (800x600 body height, before -> after): standard 613 -> 623
  (+10: the Show more control is taller than the one-line text it hides),
  large 815 -> 809, extra 864 -> 855. Less text either way; nothing clipped.
- TESTS: new tests/test_keyboard_fineprint_141.py (wording unchanged; plain
  and curses order/paging; GTK expander source; web preview disclosure; Tk
  hidden, Show more reveals and keeps focus, Tab order, 800x600 open and
  closed at all sizes). On 7865ea1 all fail except the unchanged-wording
  guard.
- CHECKS: 10 pass (4 non-Tk + 6 one by one); ruff, mypy --platform linux,
  node --check. Screens: scratch work141-scratch-20261103 shots-before
  (7865ea1) / shots-after (+report.txt). Related-file comparison: PENDING.
- NOT VERIFIED: GTK/Orca run and speech, Linux pytest at 72 DPI, ISO/QEMU.
- NEXT: comparison, push after #140.

## BW-142-BADGES — Layout number badges only with keyboard focus (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/layout-badges-142` (stacked on
  `feat/keyboard-fineprint-141` @ a27ea6f), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-142-20261103`. Backlog #142 (UI
  review item 16); Ref #174 (keyboard-shortcuts help) not built in this repo,
  so the shortcut is documented in the screen's key hint and docs.
- WHAT CHANGED: Tk builds a 1-7 key-cap per layout card but packs it only
  while a layout card has keyboard focus (FocusIn shows; FocusOut re-checks
  where focus went), or once Up/Down or a digit chose a layout on this
  visit; reset on the next visit. Toggled in place (no redraw); card height
  unchanged. Fixed in passing: the card's existing FocusOut binding lacked
  add="+", which would have replaced the new one. HINT_KEYBOARD: "Up/Down or
  1–7 chooses a layout" (4 language drafts; "1–7" renders as a key-cap).
  Shortcuts unchanged and always active (digits outside the check box).
  GTK button names keep "1 QWERTY (US) (selected)". Web preview: CSS hides
  `.kbd` until `.layout-cards:focus-within`. Consoles unchanged (their
  numbers are the typed commands). Docs screens.md.
- TESTS: new tests/test_layout_badges_142.py (hint in 5 languages; GTK name
  source; preview CSS; Tk hidden by default, shown on card focus and hidden
  when focus moves to the check box, no height jump, each digit 1-7 still
  selects and reveals, Up/Down reveals, reset next visit, 800x600 fit with
  and without at all sizes). On a27ea6f: 19 fail, 1 guard passes (GTK
  names), 2 skipped.
- CHECKS: 22 pass (6 non-Tk + 16 one by one); ruff, mypy --platform linux.
  Screens: scratch work142-scratch-20261103 shots-before / shots-after
  (default and focused; report.txt counts mapped badges). Related-file
  comparison: PENDING.
- NOT VERIFIED: GTK/Orca run, Linux pytest at 72 DPI, ISO/QEMU, native
  review of the hint.
- NEXT: comparison, push after #141.

## BW-143-OWNERREASON — Explain the greyed Choose a disk on Owner (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/owner-reason-143` (stacked on
  `feat/layout-badges-142`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-143-20261103`. Backlog #143 (UI
  review item 17). Ref #178 (improved disabled-button style) is not in this
  repo: the existing DISABLED_BG/FG style is kept; adopt #178 when it lands.
- WHAT CHANGED: new `copy.OWNER_CONTINUE_REASON` "Tick the box above to
  continue." (4 drafts). Tk: label in the footer's right cluster, left of
  the greyed Choose a disk, wraps at ~1/3 of the column; ticking redraws
  without it. GTK: focusable label after the box (hidden once ticked) and
  the button's ATK description, both synced in the toggle handler (no
  redraw). Curses: the line above the Owner footer keys while unticked. Web
  preview: span beside the button + aria-describedby. Gate unchanged.
  Docs screens.md.
- TESTS: new tests/test_owner_reason_143.py (copy, 4 languages, gate
  unchanged, curses footer, GTK source sync, web preview, Tk beside/left of
  the button, gone when ticked and back when cleared, 800x600 fit at all
  sizes). On 70ffcdc: 11 fail, 3 general guards pass.
- CHECKS: 15 pass (9 non-Tk + 6 one by one); ruff, mypy --platform linux.
  Screens: scratch work143-scratch-20261103 shots-before / shots-after
  (unticked/ticked; en all sizes + 1280x820; de).
- NOT VERIFIED: GTK/Orca run and speech, Linux pytest at 72 DPI, ISO/QEMU,
  native review.
- NEXT: related-file comparison, push after #142.

## BW-144-POWERBADGE — Power status as a header badge (IMPLEMENTED LOCALLY; EXISTING-TEST RUN, COMPARISON, HOSTED GATE, GTK/ORCA, REAL HARDWARE, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/power-badge-144` (stacked on
  `feat/owner-reason-143`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-144-20261103`. Backlog #144 (UI
  review item 18); Ref #165/#183 (erase-time power warnings) unchanged;
  Ref #175 coordination only.
- WHAT CHANGED: `power.PowerStatus.badge` -> PowerBadge(kind, text) with
  display (✓ only when plugged in) and spoken ("Power: …"): ac True ->
  ok "Plugged in"; ac False with a battery -> warn "On battery — plug in";
  ac None, no battery, complete -> neutral "Mains power"; anything else ->
  neutral "Power: unknown" (never plugged in when unknown). 5 strings, 4
  language drafts. `Wizard.power_badge` reads the cached monitor status
  (existing worker; never blocks). Tk: rounded badge after the brand in the
  header canvas; step caption/stepper start after it; header redrawn only
  when the badge changes. GTK: focusable label above the page on every
  screen, ATK name "Power: …", CSS class per state, updated in
  update_status. Curses: "[text]" appended to the header line when it fits
  (falls back to the short step form, never a second row). Plain console
  Owner prints the spoken badge. Web preview: header badge from the fake
  power scenarios. Owner (Tk, GTK, curses, plain, web preview) no longer
  shows the long power sentence; Review/Checking/Working/Stopping keep
  POWER_KEEP + the sentence. Splash: no header, no badge.
- TESTS: new tests/test_power_badge_144.py (9 power states, never plugged
  when unknown, text/spoken, 4 languages, monitor transition plugged ->
  battery with a slow driver not blocking, stale -> unknown, wizard
  follows monitor, curses header 80 cols, curses/plain Owner, GTK source,
  web preview payload, Tk badge per state, on Pick/Confirm/Method/Review,
  live unplug, Owner drops sentence while Review keeps its warning, header
  fits 800x600 at all sizes).
- CHECKS: 39 pass (25 non-Tk + 14 one by one); ruff, mypy --platform linux,
  node --check. Screens: scratch work144-scratch-20261103 shots-before /
  shots-after (owner per state at 800x600 and 1280x820; battery at
  large/extra). Existing power-related test files: RUNNING at commit time.
- KNOWN (from #140): keyboard.CHECK_KEY trips test_language_selection's
  swept-surface check; fix on #140 (EXCLUDED) and restack.
- NOT VERIFIED: real /sys power_supply on laptops and desktops (fake
  readings only), GTK/Orca speech, Linux pytest at 72 DPI, ISO/QEMU, native
  review.
- NEXT: triage the existing-test run, comparison, push after #143.
- 2026-11-03 EXISTING-TEST RUN: the single run of 21 power-related files
  died part-way (no summary); redone per file, e6ff9c4 vs 159dbe4.
  One real difference: test_laptop_power_ui expected the long power
  sentence on WHAT/OWNER (Tk label, curses "12%"/"Low battery"); those
  screens now carry the header badge -> the WHAT/OWNER cases check the badge
  (Tk header text, header-only redraw keeps focus and draw generation;
  curses "[On battery — plug in]"); the lid/power reminder is still checked.
  30 native cases one by one + console cases pass. finish_sound Tk case:
  flaky on the base only.

## BW-145-TEASER — One-line report notice on Owner (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/report-teaser-145` (stacked on
  `feat/power-badge-144` @ e6ff9c4), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-145-20261103`. Backlog #145 (UI
  review item 19); Ref #127 shipped (photo option leads), #135 panel;
  #25 confirm-before-discarding unchanged.
- WHAT CHANGED: `copy.REPORT_MEDIA_WHAT` (same key, new text): "Want a
  report? You can photograph a summary at the end, or save it to a second
  USB when asked." ("when asked" keeps the stick unplugged until the result
  screen; the full media rules stay in Need a report?). New LEARN_MORE,
  LEARN_MORE_REPORT_NAME, CON_REPORT_LEARN (4 drafts). Tk: one muted line in
  its own frame (no clipping at larger text) + ghost "Learn more" button
  opening the report help (Tab after the ownership box). GTK: label + body
  button "Learn more" named "Learn more about saving a report". Curses: the
  line + "R: learn more" (R already opens help on Owner). Web preview: line
  + link. Docs screens.md, translations.md.
- TESTS: new tests/test_report_teaser_145.py (exact copy, 4 languages,
  wanted report still confirms at shutdown, curses line and R, GTK source,
  web preview, Tk one line at 800x600 and 1280x820, Learn more by Tab +
  key opens help, fit at all sizes). Updated test_report_media_notice.py
  and test_report_usb_exfat_20261027.py: media rules now asserted in the
  report help, the Owner line asserts photo + "when asked". On e6ff9c4: 10
  fail; 4 general guards pass (#25 confirm, R opens help, fit large/extra).
- CHECKS: 15 pass (8 non-Tk + 7 one by one); ruff, mypy --platform linux,
  node --check. exFAT mount tests fail identically on e6ff9c4 (Windows:
  os.makedev, tmp perms). Screens: scratch work145-scratch-20261103
  shots-before / shots-after (en all sizes + 1280x820; de). Related-file
  comparison: PENDING.
- NOT VERIFIED: GTK/Orca run and speech, Linux pytest at 72 DPI, ISO/QEMU,
  native review.
- 2026-11-03 FOLLOW-UP: tests/test_translation_consistency_20261027.py
  paired REPORT_MEDIA_WHAT with REPORT_HELP_TITLE ("Need a report?"). The
  one-line text no longer cites that title (its Learn more link opens it,
  covered by test_report_teaser_145), so the pair is removed; 4 cases had
  failed on 7c0a793 (found by the #147 checks).

## BW-146-PLATFORMS — Platform bullet under Show more on Owner (IMPLEMENTED LOCALLY; COMPARISON, HOSTED GATE, GTK/ORCA, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/compat-showmore-146` (stacked
  on `feat/report-teaser-145` @ 7c0a793), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-146-20261103`. Backlog #146.
- WHY: in the live wizard the PC has already started from this USB, so
  "For 64-bit Intel/AMD Windows or Linux PCs that start from this USB. Not
  Apple Silicon Macs. Not Chromebooks." is pre-boot guidance. docs/claims.md
  checked: it is Amazon/pack listing copy (title + allowed bullet still say
  "Not Apple Silicon. Not Chromebooks."), with no rule placing it on any
  wizard screen; unchanged.
- WHAT CHANGED: copy.WHAT_BULLETS unchanged (still 3 items, still equals
  compat_story.PLATFORMS last, so translations/sweeps/helper injection are
  untouched). New render-time helpers copy.owner_bullets() (first two) and
  copy.owner_platforms_line() (the last), read at render time so a language
  switch follows. Tk: main box shows two bullets; the line leads the Show
  more panel's detail text. GTK: two-bullet label + a collapsed "Show more"
  Gtk.Expander with a focusable, selectable label (same pattern as #141).
  Curses/plain (no disclosure control): the line follows the supporting
  notes, just before "Check the box, then continue."; no longer a bullet.
  Web preview: payload `what` is two bullets, `platforms` leads Show more.
  Kept up front: helper/*.html (5 languages), desktop/web/index.html,
  desktop/main.go, desktop/readiness.go, docs/boot-card.md, README,
  docs/claims.md. Docs: screens.md row + Owner row; compatibility-matrix.md
  "every screen subtitle" corrected.
- TESTS: new tests/test_owner_platforms_146.py (split keeps all bullets and
  follows 4 languages; pre-boot pages/launchers/docs keep it; claims has no
  screen rule; curses + plain order; GTK expander source; web payload and
  Show more; Tk main view hides it at 800x600 and 1280x820, Show more by
  keyboard reveals it and keeps focus on the control, no clipping at all 3
  text sizes with Show more closed and open). Updated test_tk_runtime
  (min-size Owner: two bullets shown, platform line not) and
  test_accessible_runtime (bullet label text). On 7c0a793 the new file has
  9 failures (copy split, languages, consoles, web); pre-boot guards pass.
- CHECKS: new file 28 pass (18 non-Tk + 10 Tk one by one); ruff clean; mypy
  --platform linux: same 6 env-only errors as 7c0a793 (qrcode stubs, gi).
  Screens: scratch work146-scratch-20261103 shots-base / shots-new (en,
  800x600 standard/large/extra + 1280x820, main view and Show more scrolled).
  Related-file comparison (150 files vs 7c0a793): RUNNING
  (work146-scratch-20261103 pf-new-0x / pf-base-0x).
- NOT VERIFIED: GTK/Orca run and speech, Linux pytest at 72 DPI, ISO/QEMU,
  native translation review (no new strings).
- 2026-11-03 COMPARISON (150 files, aabf550 vs 7c0a793 archive): one real
  case, test_prepare_aftercare::test_console_what_wraps_prepare_bullets_at_
  80x24 (expected every WHAT_BULLETS word on curses page 1; the platform
  line now follows the notes) -> test now checks owner_bullets(). Reruns:
  modern_layout, ui_polish, language_first, owner_reason, last_chance pass
  on both (single-run Tk flakes). laptop_power_ui native redraw fails on
  both trees (inherited; see BW-144). physical_acceptance_111,
  secure_boot_expectations, evidence_tiers: worktree lacks docs/evidence
  files (environment, same as earlier tasks).

## BW-147-PARTNAMES — Partition names and file systems on Pick a disk (IMPLEMENTED LOCALLY, safety: commit; COMPARISON, HOSTED GATE, GTK/ORCA, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-03, Claude (Opus 5.5). Branch `feat/partition-names-147` (stacked
  on `feat/compat-showmore-146` @ aabf550), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-147-20261103`. Backlog #147 (UI
  review item 21); coordinates with #149 (one-line rows: the summary is one
  line) and #154 (BitLocker/LUKS named "BitLocker encrypted"/"LUKS
  encrypted"; nothing else of #154 implemented).
- WHY: cards said "Partition · 1 GB; Partition · 256 GB". lsblk already
  returns LABEL, PARTLABEL, FSTYPE, FSVER, PARTTYPE, PARTTYPENAME
  (LSBLK_COLUMNS unchanged), but only LABEL reached the screen.
- WHAT CHANGED (display only): models.VolumeFacts + ExcludedDevice.volume.
  discover.py: one kwarg, `node=node`, passed to inventory.excluded_device in
  the exclusion loop after selectable/eligible_paths are fixed (safety:
  commit). inventory: clean_volume_text (NFKC, drop C* incl. bidi/zero-width,
  whitespace -> space, quote marks -> ', <=2 stacked marks, 24-char cap with
  …), volume_facts, format_name, roles from PARTTYPE/PARTTYPENAME only (EFI
  system, Microsoft reserved, Recovery; PARTLABEL never a role; default GPT
  names ignored), "Windows" for the single unnamed NTFS/BitLocker partition
  beside MSR/WinRE, contents_summary (largest first, 2 shown + "+N more",
  3 shown when only one would hide, components with reasons never folded).
  card_nesting_text = intro + one summary line; Tk dense line likewise; GTK
  adds the summary to the disk button's accessible name (plain-text label
  kept, focusable); curses/plain via card_nesting_text; web preview payload
  key `contentsSummary` (escaped with esc(); payload "<" escaped). 8 new
  inventory strings, FR/DE/ES/IT drafts. Demo fixture demo_lsblk.json gains
  fstype/fsver/labels ("Work"/"Photos" NTFS, FAT32, ext4) that classify only
  as `data` (no visible contents hint or warning change). Docs: screens.md
  row, translations.md.
- TESTS: new tests/test_partition_names_147.py: fixtures with Windows
  (EFI/MSR/NTFS/WinRE) -> "Windows (NTFS) 237 GB · Recovery 1 GB · +2 more",
  BitLocker + LUKS, ext4/swap/EFI, unlabeled no-FS -> "Unknown format 32 GB",
  boot USB; every role/format; Windows only with evidence and one candidate;
  reasons never folded; FR/DE strings; 13 clean_volume_text cases; 8 hostile
  labels quoted and still a normal target; control/bidi labels still drop
  the disk as before; preview escaping; GTK plain text; display-only proofs
  (volume_facts blanked -> identical error/boot/selectable/disks/excluded
  reasons; labels/formats removed -> same targets; safety/identity/runner/
  wizard never read the facts; nested components never selectable);
  rendering runs no command and inventory has no mount/blkid/subprocess;
  curses (<=80 cols), plain console, GTK accessible name, preview payload,
  Tk at 800x600 + 1280x820 and fit at all 3 sizes. Updated
  test_group_partitions.py, test_pick_row_fit_20261028.py (pinned a line per
  partition). On aabf550 the new file errors at collection (VolumeFacts).
- CHECKS: new file 52 pass (45 non-Tk + 7 Tk one by one); group/pick-row/
  contents-hint/snapshot-language files pass; ruff clean; mypy --platform
  linux same 6 env-only errors as baseline; node --check on preview script.
  Eligibility probe (4 lsblk fields x 13 hostile/edge labels incl. bidi,
  zero-width, newline, imitation, 60-char, HTML) on aabf550 vs new with the
  same fixture: byte-identical (error, boot, selectable, disks, excluded
  reasons). Screens: scratch work147-scratch-20261103 shots-before (demo) /
  shots-after (demo + rich fixture with hostile label, 800x600 all sizes,
  1280x820, scrolled); curses-after.txt. Related-file comparison (370 files
  vs aabf550): QUEUED. test_language_selection CHECK_KEY failure is the
  known BW-140 item (same on aabf550). test_translation_consistency
  REPORT_MEDIA_WHAT/REPORT_HELP_TITLE fails on aabf550 too: a #145
  regression, fix pending on the #145 branch (see BW-145).
- NOT VERIFIED: GTK/Orca run and speech (no gi on this host), Linux pytest at
  72 DPI / DISPLAY=:99, ./preview --web in a browser, ISO/QEMU, real lsblk
  on hardware (root FSTYPE availability), native translation review.
- FOLLOW-UP (not done): a whole-disk file system with no partition table
  shows no line; the full partition list behind "+N more" is not offered
  elsewhere (coordinate with #149).
- 2026-11-04 COMPARISON (370 files, 1b17458 vs aabf550 archive): one real
  case, test_prepare_aftercare::test_demo_disks_without_fstype_stay_unknown
  (demo disks now carry file systems) -> now asserts demo disks are `data`
  with the plain warning, and the same disks with FSTYPE/labels stripped
  stay `unknown`. Reruns: compare_disks, finish_sound, language_first,
  tk_callback_ownership pass (single-run Tk/tmp flakes);
  release_asset hard-link test flips between runs on every tree (release
  code untouched); release_manifest strict fails on both. Worktrees are
  sparse checkouts without docs/evidence (core.sparseCheckout `!/docs/
  evidence/`), which explains physical_acceptance_111,
  usb_verification_docs and live_session_power receipt failures. The
  laptop_power_ui owner case is the #144 test fix (8693532), not yet in this
  tree until the restack.

## BW-139..147-STACK — Restack after comparisons; branches pushed (HOSTED GATE, GTK/ORCA, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Per-file comparisons (#139-#143 340
  files, #144 power 21, #145 report 35, #146 150, #147 370) found five
  stale tests, each fixed on the branch that caused it, then the stack was
  rebased (record conflicts resolved by keeping both entries):
  #139 95131db (test_text_size follows _text_size_section), #140 192be9f
  (CHECK_KEY excluded from the language sweep), #141 6498ec7, #142 7324be0,
  #143 8365e4e, #144 89ef7d7 (laptop_power_ui checks the badge on
  WHAT/OWNER), #145 14e57db (stale REPORT_MEDIA_WHAT/REPORT_HELP_TITLE pair
  dropped), #146 448b13a (80x24 check uses owner_bullets), #147 = this
  commit's parent 7059361 + this note (demo disks are data; bare stay
  unknown). Remaining comparison differences are environmental: worktrees
  are sparse checkouts without docs/evidence; Windows tmp PermissionError,
  os.makedev, Tcl init, fork limits; single-run Tk flakes pass on rerun.
- On the restacked head: the five fixed files, the nine task test files and
  group/pick-row files pass non-Tk; every Tk case of the task files,
  laptop_power_ui (30) and test_text_size run one by one pass; ruff clean.
- Branches feat/setup-order-139, feat/keyboard-check-140,
  feat/keyboard-fineprint-141, feat/layout-badges-142,
  feat/owner-reason-143, feat/power-badge-144, feat/report-teaser-145,
  feat/compat-showmore-146, feat/partition-names-147 pushed (feature
  branches; ci.yml runs only on PR/push to main, so no hosted job).
- PENDING (owner): hosted ci.yml on the stack head before merge; GTK/Orca
  and Linux 72 DPI runs (not available on this Windows host); native review
  of FR/DE/ES/IT drafts; merge order #94 -> ... -> #147; nothing released.
- HOST: C: had 0 MB free during this work; only my scratch baselines were
  removed (about 2.5 GB free after). The rest of the 487 GB volume is not
  mine to touch; the owner may want to review it.

## BW-148-SERIALONCE — Show the serial once on Pick a disk (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/serial-once-148` (stacked on
  `feat/partition-names-147` @ 1a2dc42), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-148-20261104`. Backlog #148 (UI
  review item 22). Ref #129 (token marks on Confirm) unchanged; #152 and
  #177 are not in the repo or backlog: the existing [bracket] comparison
  mark is kept as the distinguishing-characters highlight.
- WHY: the card showed the serial (the whole serial in [brackets] when the
  same-size serials shared nothing) and the note repeated the characters:
  "Compare serial number characters 1 to 14: S4EVNX0N123456. Check the full
  ID before choosing." (the demo's two 256 GB disks).
- WHAT CHANGED (display only): inventory.serial_comparison: the note names
  positions only, COMPARE_SERIAL = "Compare {position} with other disks of
  this size. {reminder}" (no {span}); when nothing is shared at either end
  there is nothing to mark: no brackets, no note (the same-size warning
  stays). curses/plain console cards show marked_id ([brackets]) like Tk and
  the web preview. The plain console no longer prints the whole Compare
  disks list (which repeats every serial) before the cards: it prints
  "Compare disks (C): read only." and shows the list on C, like curses, Tk
  and GTK. GTK/Orca: the disk button name has the plain serial once; the
  character-by-character reader stays in the Compare disks expander.
  FR/DE/ES/IT COMPARE_SERIAL drafts without {span}. Docs: screens.md row,
  translations.md.
- TESTS: new tests/test_serial_once_148.py (22): fixture with shared-prefix
  pair, nothing-shared pair (review case), 55-char serials differing in the
  middle; note never prints the characters; no brackets/note when nothing
  is shared; announcement reads the serial once; every language's template
  has only {position}/{reminder}; display-only proofs (identity fields,
  confirm token, targets identical with/without comparison; only identity/
  inventory call serial_comparison; marked text never accepted as the
  token; countdown 5); curses at 40/80 cols, plain console once + C on
  request, preview payload, GTK source check; Tk at 800x600 x 3 text sizes
  and 1280x820 (serial once, wraps, no clipping). 13 fail on 1a2dc42.
  Updated test_serial_comparison.py (whole-span case), test_console_
  fallback_complete.py, test_console_parity.py (2) and
  test_slow_unusual_interactions.py (1) (curses search ignores the marks).
- CHECKS (Windows-native route): new file 22/22 (Tk one by one); ruff clean;
  mypy --platform linux same 6 env-only errors; related-file comparison 419
  files vs 1a2dc42 (scratch work148-scratch-20261104 pf-new/pf-base,
  cmp.txt, rerun.txt): the only real differences were the three console
  tests above (fixed, pass); every other new-only failure passed on rerun
  (Tk/Tcl flakes) or fails on 1a2dc42 too (sparse docs/evidence, Windows
  tmp permissions, release_manifest). Screens: shots-before/shots-after
  (demo + lookalike fixture with a 55-char serial, 800x600 x 3 sizes,
  1280x820), text-before/text-after.txt (console, GTK names, Tk text, EN/FR),
  console-after.txt (curses 80/40 cols, plain console with C).
- NOT VERIFIED: GTK/Orca runtime and speech (no gi here), Linux 72 DPI on
  DISPLAY=:99, ISO/QEMU, hosted ci.yml, native FR/DE/ES/IT review.
- FOLLOW-UP (not done, for #152): the span is computed over the whole
  same-size group, so one unrelated same-size serial removes the mark for a
  lookalike pair (e.g. S4EVNX0N123456 / S4EVNX0N123999 / WXYZ12 at 500 GB).
  A pairwise distinguishing span is #152's scope.

## BW-149-COMPACTROWS — One-line disk rows that expand when selected (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA, LINUX 72 DPI, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/compact-rows-149` (stacked on
  `feat/serial-once-148` @ 0b54fa4), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-149-20261104`. Backlog #149 (UI
  review item 23). Coordinates with #147 (summary on the collapsed row),
  #148 (serial once, on the expanded card); #150/#151 not implemented.
- WHY: at 800x600 only about 1.5 disk cards were visible (six-disk fake
  fixture: 1 of 6 whole at every text size; 2 at 1280x820).
- WHAT CHANGED: Tk `_compact_disk_row`: an unselected eligible disk is one
  line (radio, model, "kind · connection · contents hint · contents summary",
  capacity), labels wrap to their grid cell and never clip (no label
  border/padding; long tokens soft-broken). `_disk_row` keeps the full card
  for the selected disk and the protected Beamo USB (banner unchanged,
  Ref #61). The selected card gains a Compare disks link on its heading line
  when another eligible disk has the same displayed size; it opens the
  existing read-only comparison (`_comparison_opener`) and focuses its first
  reader. `_disk_heading` returns (row, model column). Selection logic is
  unchanged (wizard.select_disk / move_selection by path; rows in path
  order). Web preview: `compactDiskRow` for unselected disks and Up/Down on
  Pick moving the selection by path (its hint already showed the arrows).
  Status tags: the protected USB keeps its banner; not-selectable devices
  stay in Other detected devices with their reasons (no new strings).
  GTK/Orca and curses/plain consoles unchanged: every disk keeps its full
  identity (Orca reads one button at a time; the console pages), same
  path-based selection. Docs: screens.md #149 row (visible-row numbers),
  #148 row now says the serial is on the selected card.
- VISIBLE WHOLE ROWS (six eligible + same-size warning, nothing selected):
  800x600 Standard 6, Large 5, Extra large 4 (FR 6/4/2); 1280x820 6 at every
  size (FR Extra large 5). Selected at 800x600 Standard: 4-5; the fullest
  card (same-size note, hint, partitions, link) still leaves 3 while the
  warning is in view.
- TESTS: new tests/test_compact_rows_149.py (16): collapsed rows without
  serial; expanded card with serial/notes/partitions; protected USB full
  card; Down/Up select and expand; selection follows the disk after the
  discovery order is reversed, Down goes to the next path; click selects;
  boot USB never chosen; Compare link only with a same-size peer and opens
  the reader by keyboard; 6 rows visible / >=4 with a typical selection;
  long model wraps without clipping at 800x600 x 3 sizes and 1280x820;
  web preview source checks. 7 fail on 717322e (the other 9 are guards that
  also hold before). Updated: test_serial_once_148 (Tk), test_pick_row_fit
  (arrival = compact facts, roomy row = selected), test_ui_fit (first disk,
  contents hint), test_tk_runtime (serial marks/label on the selected card),
  test_design_runtime (identity on the expanded row; compact model wraps),
  test_group_partitions (partitions on the selected card),
  test_adaptive_layout helper (links inside the scrolling Pick list are
  exempt like the scrolling body; footer actions still checked).
- CHECKS (Windows-native route): new file 16/16 one by one; every changed
  Tk case one by one (ui_fit 50, pick_row_fit 24, serial_once 4, tk_runtime
  7, canvas_layout 1, group_partitions 1, design_runtime 2); per-case Pick
  subsets of adaptive_layout (42 pass), reflow (2 hangs on Last chance/
  Working, the known local hang), ui_fit, tk_runtime; 20 focused Pick files
  and 30 further Pick-touching files compared with #148: no difference
  (tk_input_scroll_pass13, warning_success, ui_polish also identical but
  one Tcl init glitch on a Method case);
  preview files: failures identical on #148/#147 (symlink, macOS, tmp
  permissions, hosted JS gate path); node --check on the preview script;
  ruff clean. CORRECTION (2026-11-04, found during #150): c3117cb added
  28 mypy arg-type errors (untyped **flat options to tk.Label in
  _compact_disk_row); the earlier "mypy same 6" was wrong. Fixed by the
  typing-only follow-up commit on this branch (flat: dict[str, Any]);
  mypy --platform linux is back to the same 6 env-only errors (gi,
  qrcode stubs). Environmental, fail on #148 too:
  tk_runtime pick_list_keeps_scroll_position_on_click (restore window
  closes before the canvas has a height on this loaded host),
  canvas_layout progress/modern_polish links (flow stops at Last chance),
  design_runtime result tab order (tmp PermissionError), ui_rework review,
  accessibility_lowres (2). Screens: scratch work149-scratch-20261104
  shots-before / shots-before-sel / shots-after (demo + six-disk fixture,
  nothing selected and nvme0n1/sda/sdc selected, 800x600 x 3 sizes,
  1280x820, FR) with visible.txt counts; web/ (headless Chrome 900x1100,
  before/after, nothing selected and first disk selected).
- NOT VERIFIED: Linux 72 DPI on DISPLAY=:99, GTK/Orca runtime, ISO/QEMU,
  hosted ci.yml, a browser keyboard run of the preview's Up/Down.
- FOLLOW-UP (not done): curses could use the same collapsed rows at 80x24;
  the preview's "ConnectionNVMe" (missing gap between label and value) is
  pre-existing (same on #148); with the selected card in view, Tk's
  ensure-visible can scroll earlier rows out (by design).

## BW-150-REVIEWACTIVATE — Double-click or Enter on a disk opens Review this disk (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/review-on-activate-150`
  (stacked on `feat/compact-rows-149` @ 54f8c81), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-150-20261104`. Backlog #150 (UI
  review item 24). Ref #149 (compact rows: the row a double-click starts on
  expands, so the second press is matched by disk, not by position).
- BASELINE: Tk Enter with a disk selected already ran continue_pick
  (focus lands on Review this disk); Tk double-click only selected (second
  and third press stayed on Pick); GTK disk buttons already did
  select_disk + continue_pick on activation (its "row-activated"); curses
  Enter and the plain console's number already reviewed; web preview Enter
  on a card only selected. HINT_PICK already says "Enter reviews this
  disk"; no copy changed (no translation or footer-fit churn).
- WHAT CHANGED (safety:, 7ade9ee; guard fix fbc4b44):
  - Tk: rows call `_press_disk(path, event)`. Two presses on the same disk
    (by path), within DOUBLE_CLICK_MS 500 and 8 px, where the first press
    selected it, call `_review_disk`, which runs the footer primary's own
    command (`_nav(wizard.continue_pick)`) only if that button is enabled.
    A second press on another disk (rows move when one expands) is a plain
    click on that disk. After the review opens Confirm, `_pointer_quiet`
    makes `_Button._press` and `_CheckRow._press` ignore presses for 500 ms
    (event time; monotonic fallback), so the rest of the double-click or a
    quick third click cannot press Back / Show more / any Confirm control.
  - GTK: `_select` (disk button activation) unchanged in effect; after a
    pointer activation that left Pick it sets `_pointer_quiet_until`, and
    every `button()` click ignores pointer clicks inside that window
    (Gtk.get_current_event type/time). Key and AT-SPI activations are never
    ignored.
  - Web preview: `reviewDisk(pointer)` is the footer action; Enter on a
    card reviews (repeat ignored), Space only selects, a click pair on the
    same card path within 500 ms / 8 px reviews; capture-phase listeners
    swallow mousedown/mouseup/click/dblclick for 500 ms after.
  - Unchanged gates: continue_pick clears the token and authorization;
    unconfirmable identity stays on Pick with AMBIGUOUS_IDENTITY; boot USB
    card and Other detected devices never chosen; Enter in that reader is
    swallowed.
  - Docs: screens.md #150 row; accessibility-lowres-matrix Pick row.
- ALSO (#149 defect found here, 54f8c81 on feat/compact-rows-149): c3117cb's
  untyped `**flat` Label options caused 28 mypy arg-type errors; typed as
  dict[str, Any]; BW-149's "mypy same 6" corrected in its entry.
- TESTS: new tests/test_review_on_activate_150.py (22): Tk double-click at
  800x600 and 1280x820 opens Confirm only (empty token, no authorization,
  no erase, Confirm continue still refused); typed token never carried
  over after Back; second press on another disk only selects; slow / moved
  presses are two clicks; double-click is the footer action (disabled
  button = nothing); tail of the double-click cannot press Back or Show
  more, both work after 500 ms; unconfirmable disk shows the reason; boot
  card never chosen; Enter reviews once, X11 repeat pair cannot act again;
  Enter on unconfirmable shows reason; Enter in Other detected devices does
  nothing. GTK via fake gi (real button()/_select): pointer click reviews,
  sets the window, tail click ignored, key/AT-SPI never ignored, later
  clicks work, token reset, unconfirmable stays with reason. curses: Down +
  Enter reviews, held Enter cannot act again; unconfirmable shows reason.
  Plain console: number = review. Preview: source checks and a Playwright
  run (Enter, Space, double-click; skips without Playwright/Chrome).
  8 fail on 02f2e74 (5 Tk, 2 GTK, 1 preview); the other 14 guard
  behaviour that already held.
- CHECKS (Windows-native route): new file 22/22 one by one (Playwright 2
  skipped: not installed here; hosted ci-hosted.sh installs it); ruff
  clean; mypy --platform linux 6 env-only errors (gi, qrcode stubs);
  node --check on the preview script; headless Chrome probe of the real
  preview page (web-probe-after.txt): Space selects, repeated Enter
  ignored, Enter -> confirm with empty token, double-click by path ->
  confirm, tail click on Back swallowed, click pair on two disks / moved
  8+ px / 700 ms apart only selects, Back works after the window.
  RELATED-FILE COMPARISON: 210 related files (scratch related-files.txt)
  run per file on 7ade9ee and 54f8c81 (pf-new.txt / pf-base.txt,
  cmp.txt): 13 failures only on #150, each rerun on both trees
  (rerun.txt). 3 were real: test_audit_20260908_wizard click tests built
  a fake _Button with no Tk, and the new guard caught only TclError
  (AttributeError). Fixed in fbc4b44 (safety:): the guard returns False
  unless a live wizard answers exactly True; the audit file and the #150
  Tk tests pass again. The other 10 fail the same way on #149 (Windows
  tmp PermissionError, Last chance timing on this loaded host) or pass on
  rerun (canvas_layout, modern_layout).
- SCREENS: scratch work150-scratch-20261104 before/ and after/ (demo, Tk
  800x600 and 1280x820 x Standard/Large/Extra large: pick-*, dblclick-*
  (before: still Pick; after: Confirm, empty token, button disabled),
  enter-*; probe.txt per state).
- NOT VERIFIED: GTK/Orca runtime and speech (no gi here; fake-gi test
  only), Linux 72 DPI on DISPLAY=:99 with a real X server double-click,
  ISO/QEMU, hosted ci.yml (Playwright cases), a real-mouse double-click in a
  browser (synthetic events only).
- FOLLOW-UP (not done; separate safety item, needs owner decision): a fast
  double-click on a footer button can also press the next screen's button
  under the pointer. Verified on Tk at 800x600 (scratch footer_dbl.py, same
  on 54f8c81): Confirm (token typed) "Choose erase method" double-click went
  CONFIRM -> METHOD -> LAST_CHANCE, skipping the Method screen; the 5 s
  countdown still held (Erase now disabled). Pre-existing, every screen;
  GTK likely similar (not run). The #150 pointer guard could be applied to
  every screen-changing pointer activation; not done here because it
  changes all footer buttons and many existing flow tests.

## BW-151-DISKORDER — Disks listed internal first, then external, stable order (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/disk-order-151` (stacked on
  `feat/review-on-activate-150`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-151-20261104`. Backlog #151 (UI
  review item 25). Ref #149 (compact rows; Up/Down by disk identity).
- BASELINE: every view sorted eligible disks by device path (Tk rows,
  GTK buttons, curses blocks, plain console numbers, Compare disks "Disk
  N", wizard Up/Down, web preview JS). Mixed fixture (scratch
  fixture-mixed.json): NVMe SK hynix, USB WD Elements (/dev/sda), SATA
  Samsung, hot-plug SATA Toshiba, USB SanDisk: the USB backup drive was
  second, ahead of the internal SATA SSD.
- WHAT CHANGED (safety:, 1b14bdd; test follow-ups b370508, a4f9db0): new src/beamo_wipe/disk_order.py
  pick_order/pick_sort_key/location_group. Groups: 0 NVMe/SATA/SAS/virtio
  not removable/hot-plug; 1 the same transports hot-plug (dock, enclosure,
  hot-swap bay; location not guessed); 2 other eligible transports; 3 USB.
  Within: bus rank, model (casefold), serial, WWN, capacity, path. Used by
  Wizard.move_selection, Tk _pick, GTK pick buttons, curses _pick_blocks,
  plain console numbering, inventory.comparison_entries numbering, and the
  web preview (payload "order"; JS sorts by it). Selection, token and
  authorization unchanged: select_disk by path; _operation_key uses sorted
  identities (order-independent). Protected Beamo USB keeps its place.
  #149/#150 tests that assumed path order now use pick_order.
  Docs: screens.md #151 row; #149 row "device order" -> shown order.
  After (mixed fixture): NVMe SK hynix, SATA Samsung, hot-plug SATA
  Toshiba, USB SanDisk, USB WD Elements, identical in Tk (all sizes),
  curses, plain console, Compare numbers and Up/Down; same with lsblk
  order reversed. Demo: nvme0n1, sdd, sda (was nvme0n1, sda, sdd).
- TESTS: new tests/test_disk_order_151.py (28): mixed fixture order;
  location groups (12 cases); within-group key incl. ties to path; all 720
  permutations of the lsblk order give the same list; never adds/drops a
  disk; Check disks again with the same disks in reverse order keeps the
  order (and returns to Owner with no selection); re-sorting the list
  cannot change the chosen disk, its token or Confirm target; Up/Down step
  from the chosen disk in the shown order; a rescan in another order keeps
  the target and authorization key, countdown still governs Erase now;
  Compare "Disk N", curses (protected first), plain console numbers and
  number 5 choosing that disk; GTK loop and source checks; preview payload
  order and JS sort; Tk rows top-down at 800x600 and 1280x820, Down and
  click select by disk, protected card still after the list. With only the
  new module copied to 7ade9ee, 10 fail (all view/wizard order tests);
  without it all 28 fail at import.
- CHECKS (Windows-native route): new file 28/28 one by one; updated
  test_compact_rows_149 / test_review_on_activate_150 one by one: 16/16 and 22/22;
  ruff clean; mypy --platform linux 6 env-only errors (a loop variable in
  the plain console was renamed: the typed pick_order made mypy see a
  reused name); node --check; headless Chrome preview: cards, disks() and
  ArrowDown all nvme0n1, sdd, sda (web-order-after.txt).
  RELATED-FILE COMPARISON: 185 related files (related-151.txt) on #151
  against #150 (124 shared with the #150 run; 22 more run on #150 for a
  baseline, pf-base-extra.txt). Real: seven older tests assumed path order
  (test_zero_serial_identity_pass5, test_wizard_flow, test_compare_disks,
  test_slow_unusual_interactions x3, test_tk_runtime); they now take the
  order from pick_order (b370508, a4f9db0) and pass. Not caused by #151:
  test_audio_responsiveness timing limits (fails on #150 too / passes on
  one of three reruns on this loaded host), install-cloud-triggers bash
  10 s timeout, release_manifest (no ISO here), the #150 GTK fake-gi test
  (passes on rerun).
- SCREENS: scratch work151-scratch-20261104 before/ and after/ (mixed
  fixture, Tk 800x600 and 1280x820 x Standard/Large/Extra large) with
  order.txt (every view's order, reversed-lsblk check).
- NOT VERIFIED: GTK/Orca runtime and speech order (no gi here; source and
  fake-gi checks only), Linux 72 DPI on DISPLAY=:99, ISO/QEMU, hosted
  ci.yml, real hardware transports (eMMC/MMC, Thunderbolt, SAS) beyond
  fake lsblk.
- RISKS / NOTES: grouping trusts lsblk TRAN and RM/HOTPLUG (untrusted
  metadata); it only affects order, never eligibility, identity or
  authorization. A hot-plug SATA/NVMe bay inside the PC is listed after
  fixed internal disks (location is not guessed). eMMC (TRAN "mmc", bus
  "MMC") is group 2, after hot-plug internal transports and before USB.

## BW-152-SERIALDIFF — Bold and underline the serial characters that tell look-alike disks apart (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/serial-diff-152` (stacked on
  `feat/disk-order-151`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-152-20261104`. Backlog #152 (UI
  review item 26). Ref #66 (distinguishing logic), #129 (Confirm token marks,
  unchanged), #148 (serial once; this closes its pairwise follow-up).
- BASELINE (scratch work152-scratch-20261104/before, fixture-lookalike.json):
  one contiguous [bracket] span from the group's common prefix/suffix:
  512 GB pair MX500A1B2C3/MX500A7B2C9 marked "1B2C3" (7-11) though only 7
  and 11 differ; 2 TB look-alikes ZFL0ABCD/ZFL0ABXD lost every mark because
  an unrelated Y7Q9KLMN had the same size; Tk drew brackets in an all-bold
  serial; note "Compare characters 11 to 14 with other disks of this size."
- WHAT CHANGED (safety:, 963c95c; test follow-up df97b81): inventory.serial_differences (replaces
  serial_comparison): pairwise against every same-size disk; strip shared
  prefix/suffix (per-character casefold, offsets preserved); same remaining
  length -> only differing characters, else the whole remainder; a peer
  sharing nothing is not a look-alike and adds no mark; union over
  look-alikes; shorter contained serial keeps SERIAL_LONGER; duplicates/
  missing/case-only unchanged (no marks). DiskIdentityView.comparison_marks
  (runs) with derived comparison_start/end, comparison_segments, marked_id
  ([brackets] per run). Tk: regular mono serial + bold copies with a 2 px
  underline placed over each run (wrap-aware; any text/height mismatch hides
  all marks). Web preview: <b class="diff"> (bold + underline) on a regular
  serial; payload serialMarks. GTK: Pango <b><u> on the disk button label;
  accessible name stays plain and includes the note. curses/plain console:
  [brackets] per run (terminal bold/underline can render as colour only).
  Note (visible + Orca): "Differs from the other 512 GB disk at characters
  7 and 11. Check the full ID before choosing." / "the similar 256 GB
  disk(s)". New keys COMPARE_SERIAL_OTHER, _SIMILAR_ONE, _SIMILAR_MANY,
  POSITION_MANY, POSITION_ITEM_RANGE, POSITION_AND; FR/DE/ES/IT drafts.
  Docs: screens.md #152 row (+ #148 row pointer), translations.md.
- TESTS: new tests/test_serial_diff_152.py (47): marks for 2, 3 and 4
  similar disks, two separate characters, different lengths (longer marks
  what the shorter lacks; inserted/longer middle), case-only, nothing
  shared; unrelated same-size serial no longer hides look-alike marks;
  exact notes (other / similar one / similar many, positions with runs);
  duplicates/missing/boot/other sizes unmarked; display only (id, token,
  confirmable unchanged; Confirm has token marks, no compare marks); every
  language's templates and placeholders; curses + plain console brackets;
  preview payload/CSS/markup; GTK markup via fake gi (escaped, bold+underline
  runs, plain text identical, note in the spoken text); Tk at 800x600 x 3
  text sizes and 1280x820 for a 2-run, 1-run and wrapped 55-character
  serial: marks sit on the right characters, label is the plain serial in
  regular weight, a changed label text hides all marks; unmarked serial
  stays bold. 45 fail on d53f40f (2 guards pass). Updated:
  test_serial_comparison (multi-run, wording, preview), test_serial_once_148
  (wording, templates, function name), test_security_hardening_new (escaped
  pieces, span class).
- CHECKS (Windows-native route): new file 47/47 (GTK/Tk cases one by one);
  updated files pass except test_as_int_logs_on_malformed (Windows tmp
  PermissionError, environmental); ruff clean; mypy 6 env-only errors;
  node --check; headless Chrome DOM probe (web-probe-after.txt): marks
  ["1","3"] / ["3456"] / ["C"] / ["7"], weight 700, underline, base 400;
  unmarked serial stays 700.
  RELATED-FILE COMPARISON: 92 related files (related-152b.txt) on #152
  against #151 (81 shared with the #151 run; 11 more run on #151,
  pf-base-extra.txt). Real: test_canvas_layout's overlap check flagged the
  drawn mark copies (pick, 5 sizes) and test_serial_once_148 expected the
  bracketed serial in the Tk label (3 sizes); both updated in df97b81 and
  pass one by one. test_zero_serial_identity_pass5 was the #151 order
  test (fixed on #151). Flakes that pass on rerun: pick_row_fit
  en-800x600-selected, owner_reason_143 fit, power_badge_144 Confirm/
  Method/Last chance header.
- SCREENS: scratch before/ and after/ (Tk: nvme0n1 at 800x600 x 3 sizes and
  1280x820; sda, sdc, sdd, sde at 800x600), zoom-serial.png (before/after
  crops), web-after-sda.png, text.txt per run (EN/FR notes, curses lines).
- NOT VERIFIED: GTK/Orca runtime and speech (no gi; fake-gi markup test
  only), Linux 72 DPI with DejaVu Sans Mono (bold/regular advance assumed
  equal, as for the #129 mark), ISO/QEMU, hosted ci.yml, native review of
  the FR/DE/ES/IT drafts.
- NOTES: when two look-alikes' remaining parts differ in length the whole
  remainder is marked (e.g. A9B2C3D8 vs A1B2C3D4X marks 2-8); the
  same-size warning text ("Two disks are the same size") is pre-existing
  and unchanged with several same-size groups.

## BW-153-KEYHINTS — Arrow key-caps in ink, no stray period in hints (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `fix/key-hints-153` (stacked on
  `feat/serial-diff-152`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-153-20261104`. Backlog #153 (UI
  review item 27). Ref #174 (not implemented here).
- BASELINE (scratch work153-scratch-20261104/before, web-before-*.png,
  web-hint-before-zoom.png): Tk (roomy windows) and the web preview render
  hint key names as caps. The ↑ ↓ caps used a font glyph: the UI font lacks
  it and the fallback came out thin and tinted orange (CSS colour was ink;
  Tk fg INK), unlike the bold ink Enter/Esc caps. HINT_PICK "Click a disk,
  or use Up/Down.  Enter ..." left a period 4 px after the ↓ cap in Tk ("use
  ↑ ↓ ."); HINT_CONFIRM "... then Enter." had the same. The scan of every
  HINT_* plus the other Tk footer texts in all five languages found only
  these two.
- WHAT CHANGED (696af15, not safety: copy/styling only): Tk _kbd draws
  arrow caps (↑ ↓ ← →) on a canvas in INK, height matched to a letter cap's
  label; _hint_bar packs a cap followed by punctuation with 1 px instead of
  4 px. Web preview renderHint draws arrow caps as currentColor SVG (role
  img, aria-label = the arrow) and marks a cap followed by punctuation
  kbd-hug (no margin). Copy: HINT_PICK "Click a disk, or use Up/Down to
  choose one.  Enter reviews this disk.  Esc goes back.", HINT_CONFIRM
  "Type exactly what we ask for, then press Enter to continue."; FR/DE/ES/IT
  drafts with no sentence ending on a key. GTK and consoles show key names
  as text (unchanged). Docs: screens.md #153 row; translations.md note.
- TESTS: new tests/test_key_hints_153.py (13): every language's hints and
  footer texts never put punctuation right after a key name; exact EN copy;
  Tk arrow caps are drawn canvases filled INK, letter caps INK, no typed
  arrow, equal cap heights; Keyboard hint draws left/right/up/down; Pick
  hint has no piece starting with "."; punctuation after a cap sits within
  1 px, a word keeps its gap; preview source (paths, currentColor, aria,
  hug, CSS); Playwright run (skips here). 11 fail on 33a324f (the 2
  Playwright cases skip).
- CHECKS (Windows-native route): new file 13/13 one by one (2 skipped);
  ruff clean; mypy 6 env-only errors; node --check; headless Chrome DOM
  probe: after, ↑ ↓ are SVG caps, same computed colour as Enter/Esc, no
  text node starting with "." after a cap.
  RELATED-FILE COMPARISON: 13 hint/footer/keyboard test files
  (related-153c.txt) per file on #153 and #152: identical results (no
  failure only on #153); failures common to both are environmental (see
  pf-new.txt / pf-base.txt). test_ui_fit_20261027 and test_adaptive_layout
  timed out as whole files on both trees, so they were run case by case on
  #153 (each-fit.txt): ui_fit 262/262; adaptive_layout 93/94, the one case
  (test_extra_large_text_keeps_actions_at_800x600) hangs on #152 too (the
  known local Last chance/Working hang), not from #153.
- SCREENS: before/ and after/ (Tk 1280x820 EN/FR Owner, Pick, Confirm,
  Method + zoomed hint crops, hints.txt piece lists for all languages),
  web-before/after-pick|confirm|keyboard.png, web-hint-before-zoom.png.
- NOT VERIFIED: Linux 72 DPI with DejaVu (the Tk arrows no longer depend on
  the font), hosted ci.yml (Playwright), native review of the FR/DE/ES/IT
  hint drafts, keyboard hint at 800x600 (plain text there, by design).
- PRE-EXISTING (not from #153): test_keyboard_layout::test_keyboard_hints_
  name_every_layout_shortcut fails on #149 54f8c81, #152, #153, #154 and
  #155 alike ("1–" in HINT_KEYBOARD, the language-neutral 1–7 cap). Needs
  its own item: either the test or the hint is out of date.

## BW-154-ENCTAG — Tag disks 'BitLocker (Windows encryption)' / 'Encrypted (LUKS)' (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/encrypted-tag-154` (stacked on
  `fix/key-hints-153`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-154-20261104`. Backlog #154 (UI
  review item 28). Ref #147 (contents line, FORMAT_BITLOCKER/FORMAT_LUKS).
- BASELINE (scratch work154-scratch-20261104/before, fixture154.py): no
  view tagged encryption; only the #147 summary said "Windows (BitLocker
  encrypted) 510 GB" / "LUKS encrypted 998 GB". Observed, unchanged: a USB
  stick with only a BitLocker To Go partition is classified "Windows found
  on this disk" (discovery treats BitLocker as a Windows mark; pre-existing).
- WHAT CHANGED (ea575f5, test follow-up 65d77ac; feat: display only; no discovery, selection or
  identity change): inventory.encryption_tags(children) from the
  VolumeFacts.fstype lsblk already gave for partitions and opened volumes
  (any depth): "bitlocker" -> TAG_BITLOCKER "BitLocker (Windows
  encryption)", "crypto_luks" -> TAG_LUKS "Encrypted (LUKS)", both when
  both. Tk: in the compact row details after the connection; on the
  expanded card an outlined (1 px border, ink bold) tag row above the
  contents hint. GTK: label under the disk button and in its spoken name.
  curses + plain console: own line under the serial. Web preview: payload
  encryptionTags; compact details and .enc-tag pills on the card. FR/DE/ES/
  IT drafts. Docs: screens.md #154 row; translations.md note.
- DESIGN NOTE: a whole-disk file system (LUKS on the raw disk, no
  partition table) has no nested component and is not tagged. Tagging it
  needs the disk's own FSTYPE on Disk, which session_recovery serialises
  with an exact field set; left as a follow-up rather than widen this
  display item into discovery/recovery.
- TESTS: new tests/test_encrypted_tag_154.py (14): fixture with BitLocker
  (Windows), LUKS (Linux), plain NTFS, ext4, whole-disk LUKS, BitLocker To
  Go USB, and a disk with an opened LUKS volume plus BitLocker: exact tags;
  display only (same eligible set and tokens with FSTYPE stripped; only
  presentation modules read the tags); copy in every language keeps the
  product name and has no unlock/key/password/recovery words; curses +
  plain console lines; GTK source; preview payload/markup/CSS; Tk rows and
  card tags at 800x600 Standard/Extra large (EN, FR) and 1280x820, not
  clipped, no tag on an untagged card. All 14 fail on 5958278.
- CHECKS (Windows-native route): 14/14 (Tk cases one by one); ruff clean;
  mypy 6 env-only errors; node --check; headless Chrome DOM probe (web-probe-after.txt): rows for nvme0n1/sdd carry the BitLocker tag, nvme1n1 the LUKS tag, sda/sdb/sdc none; the selected card shows one enc-tag; web-after-pick.png shows both.
  RELATED-FILE COMPARISON: 20 related files (related-154.txt) per file on
  #154 and #153: test_partition_names_147's GTK source check expected the
  spoken-name line without the tag (updated in 65d77ac); its Tk summary
  case passes on rerun; test_design_runtime timed out as a whole file and
  per case is 56/57 with the known Windows tmp-permission result-tab case.
  The Confirm-related 109-file run (#156 vs #154) adds nothing new.
- SCREENS: before/ and after/ (Tk: nothing selected 800x600 Standard/Extra
  large and 1280x820; nvme0n1 selected 800x600 x 3 sizes and 1280x820;
  nvme1n1 selected), text.txt (tags, summaries, curses blocks EN/FR),
  web-after-pick.png.
- NOT VERIFIED: GTK/Orca runtime and speech, Linux 72 DPI, real lsblk
  output for BitLocker/LUKS on hardware (fake lsblk only), ISO/QEMU, hosted
  ci.yml, native review of the drafts.

## BW-155-LAYOUTHINT — Confirm shows keyboard help only after a wrong entry (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/confirm-layout-hint-155`
  (stacked on `feat/encrypted-tag-154`), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-155-20261104`. Backlog #155 (UI
  review item 29). Ref #140 (keyboard check), #156 (token comparison, not
  changed here).
- BASELINE (scratch work155-scratch-20261104/before): Confirm always showed
  "Keyboard: QWERTY (US) · Language: English" (every view, every state). A
  layout change from Confirm cleared the owner tick, the chosen disk and the
  entry and sent the owner back to Owner (_invalidate_after_layout_change_
  locked), which #155 asks not to do unless required. Curses Confirm had no
  way to open the layouts (K is typed into the token).
- WHAT CHANGED (safety:, 9ca6e1a):
  - Wizard: _confirm_mismatch, set by a complete non-matching entry
    (set_confirm_input) or continue_confirm on a non-matching non-empty
    entry; reset on each continue_pick. confirm_layout_hint = on Confirm,
    seen, and not matching. Display only.
  - Layout change opened from Confirm (_keyboard_from == CONFIRM): owner
    tick and selected disk kept, token unchanged (from the disk), a
    non-matching entry cleared, no authorization (none exists before
    Method), Esc/Continue return to Confirm. From any other screen: the
    previous full reset (Method/Last chance included; the apply/erase-claim
    race test still holds).
  - Tk: line removed; hint row (wrapping sentence + ghost "Change" button
    under it) packed only while confirm_layout_hint, synced on each
    keystroke and on Enter; Enter on Confirm now calls continue_confirm in
    every case (it moves only on a match); new _reveal_in_body scrolls the
    hint into view on short windows/large text (refactored the focus reveal
    into _apply_body_reveal; focus reveal behaviour unchanged).
  - GTK: hint label (focusable) + Change button, hidden (no_show_all) until
    a wrong entry; Enter in the entry records a wrong entry (never moves).
  - curses: hint + "F2: Change" after a wrong entry; F2 opens the layouts;
    Enter on a wrong entry records it. Plain console: hint after a wrong
    answer; K (already printed) opens the layouts.
  - Web preview: hint + Change (returns to Confirm), same keep/clear rule
    via layoutChanged(); the suggestion switch now resets like the wizard.
  - Copy: CONFIRM_KEYBOARD_LINE removed; CONFIRM_LAYOUT_HINT,
    CONFIRM_LAYOUT_CHANGE, CON_CONFIRM_LAYOUT_KEY + FR/DE/ES/IT drafts.
    Docs: screens.md #155 row; translations.md.
- TESTS: new tests/test_confirm_layout_hint_155.py (21): hidden while
  typing the right characters, shown after a complete wrong entry, stays
  while editing, hidden on a match; Enter/Continue on a short wrong entry
  counts and never advances; a new visit starts hidden; copy and every
  language; layout change from Confirm keeps owner/disk/token, clears a
  wrong entry, returns to Confirm and every later gate still applies
  (token, method, countdown, no erase); Esc returns to Confirm; a failed
  apply changes nothing; changes from Method/Last chance still start over;
  plain console and curses (hint, F2 opens layouts); GTK and preview source;
  Tk hidden/shown/hidden at 800x600 Standard/Extra large and 1280x820,
  Change opens the layouts, Enter on a short wrong entry shows it. 19 fail
  on 008ef12 (2 guards pass). Updated: test_language_first_131 (from
  Confirm keeps; new test: from Method still clears), test_language_
  selection (hint in every view).
- CHECKS (Windows-native route): new file 21/21 (Tk one by one); related
  keyboard files per case on #155 and #154: test_keyboard_check_140 69/69
  on both (an earlier fr-z-match failure was a flake); test_keyboard_layout
  88/89 on both, the same failure (test_keyboard_hints_name_every_layout_
  shortcut: "1–" found in HINT_KEYBOARD) which also fails on #149 54f8c81,
  i.e. pre-existing and not from #150-#156; ruff clean; mypy 6 env-only errors; node
  --check.
  RELATED-FILE COMPARISON: 109 Confirm-related files (work156-scratch
  related-156.txt) per file on #156 (which contains #155) and #154: the
  only failure only on #156 is a #152 Tk mark case that passes on rerun.
  Six files timed out as whole files on both trees; their Confirm cases
  run one by one on #156: ui_fit 42/42, reflow_large_text 2/2,
  single_erase_warning_128 33/33, adaptive_layout has none, tk_runtime
  18/19 with test_graphical_refresh_restarts_full_authorization[confirm]
  failing identically on #154 and #149 (refresh from Confirm now opens the
  guarded dialog first; pre-existing, not from #150-#156).
- SCREENS: before/ and after/ (Tk Confirm empty / complete wrong / short
  wrong + Enter at 800x600 Standard, Large, Extra large and 1280x820; FR
  Extra large) with text.txt.
- NOT VERIFIED: GTK/Orca runtime and speech, Linux 72 DPI, a real X
  keyboard-layout switch (fake applier only), ISO/QEMU, hosted ci.yml,
  native review of the drafts.

## BW-156-TOKENFEEDBACK — Show which typed confirmation character is wrong (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-04, Claude (Opus 5.5). Branch `feat/token-feedback-156` (stacked
  on `feat/confirm-layout-hint-155` @ 9e94fc7), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-156-20261104`. Backlog #156 (UI
  review item 30). Ref #129 (card token), #155 (timing of the help).
- RULE (documented in docs/screens.md "Comparison (#156)", decided with
  #129 and unchanged here): safety.token_matches strips leading/trailing
  whitespace and compares case-insensitively; inner spaces count; no
  partial match; another disk's token never matches.
- BASELINE: after a wrong entry Confirm showed only the #155 keyboard hint
  (work155-scratch-20261104/after); no per-character feedback anywhere.
- WHAT CHANGED (safety:, 10e06dc; written as 8d0e09f on the pre-rebase stack): new src/beamo_wipe/token_feedback.py
  (display only): marks typed characters that differ from the token at the
  same position (spaces set aside and marked on their own), counts
  missing/extra, never prints an expected character. Wizard.confirm_feedback
  (#155 timing). Tk: typed value (mono, [brackets]) and problem line above
  the keyboard sentence, refreshed per keystroke. GTK: focusable label,
  spoken name without brackets. curses/plain console: two lines. Web
  preview: JS port (parity 72/72 with Python, parity.txt). Copy TOKEN_*
  + FR/DE/ES/IT drafts. Docs: screens.md, translations.md.
- TESTS: new tests/test_token_feedback_156.py (40): gate re-asserted (outer
  spaces accepted x5, inner spaces rejected x4, case rule, wrong/missing/
  extra rejected, another disk's token rejected); each of 4 wrong
  positions reported; several/missing/extra; stray space; match/empty ->
  none; never reveals expected characters (6 inputs); every language's
  placeholders; wizard timing; Enter on a short wrong entry explains and
  never advances; countdown 5 and separate Erase now unchanged; only the
  wizard imports the module and token_ok never consults it; plain console,
  curses, GTK source, preview source; Tk at 800x600 Standard/Extra large
  and 1280x820. The file fails at import on #155 (9ca6e1a; 05aba30 before the rebase), the module being new.
- CHECKS (Windows-native route): 40/40 one by one; test_card_token_129,
  test_confirm_layout_hint_155, test_console_confirm_repeat pass;
  test_wizard_flow happy_path fails on #150 too (Windows tmp
  PermissionError); its path-order test was a #151 leftover, fixed on
  feat/disk-order-151 (b370508); ruff clean; mypy 6 env-only; node --check;
  Python/JS parity 72/72.
  RELATED-FILE COMPARISON: 109 Confirm-related files (related-156.txt)
  per file on #156 and #154 (cmp.txt): the only failure only on #156 is
  test_serial_diff_152 Tk mark [sda, Large], which passes on rerun. Six
  files timed out as whole files on both trees; their Confirm cases one by
  one on #156 (each-confirm.txt): ui_fit 42/42, reflow 2/2,
  single_erase_warning_128 33/33, tk_runtime 18/19 with the pre-existing
  refresh-from-Confirm case (fails on #154 and #149 too);
  test_keyboard_layout per case 88/89 on #155 and #154 (pre-existing
  hint-shortcut case, fails on #149 too).
- SCREENS: work156-scratch-20261104/after (Tk Confirm empty / wrong /
  short + Enter at 800x600 x 3 sizes and 1280x820; FR Extra large).
- NOT VERIFIED: GTK/Orca runtime and speech, Linux 72 DPI, ISO/QEMU,
  hosted ci.yml, native review of the drafts.

## BW-157-CONFIRMSPACE — Balance Confirm and keep its card and warning in view (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/confirm-spacing-157` (stacked
  on `feat/token-feedback-156` @ 5680c3e), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-157-20261104`. Backlog #157 (UI
  review item 31). Ref #128 (warning), #155 (help after a wrong entry),
  #156 (feedback).
- BASELINE (work157-scratch-20261104/before, metrics.txt): on roomy windows
  Confirm's block sat at the top with a large empty area under the entry
  (gap under the status 190 px at 1280x820, 391 px at 1920x1080, 16 px above
  the title); at 800x600 Extra large a wrong entry scrolled the #155 help
  into view and the #128 warning out of it.
- WHAT CHANGED (Tk only; no token, countdown, gate or copy change):
  Confirm centres its block on roomy windows with a spacer measured as if
  the wrong-entry help were showing, so nothing moves when it appears; short
  windows and larger text use tighter gaps (the warning keeps its full-size
  text); the #156 feedback moved into the status line right under the entry
  (a "!" mark and warning outline, not colour alone); the #155 reveal never
  scrolls the disk card or the warning out of view (`_reveal_in_body(keep=)`).
  Commit d55220e. FOLLOW-UP COMMIT (a123294): the status line kept a wrap
  length at the zone's full width although its pill shrinks to the text;
  test_reflow_large_text's card-wrap check failed on both Confirm sizes
  (passes on #156). It now wraps only when the text is wider than the room
  beside the icon.
- FILES: src/beamo_wipe/ui/tk_wizard.py, tests/test_confirm_spacing_157.py
  (new, 15 cases; 12 fail on 5680c3e), tests/test_token_feedback_156.py (Tk
  case reads the status line), docs/screens.md.
- CHECKS (Windows-native route): test_confirm_spacing_157 15/15;
  test_token_feedback_156, test_confirm_layout_hint_155 pass; ruff clean;
  mypy --platform linux clean. RELATED-FILE COMPARISON (#157 vs #156, 32
  files whole plus the Confirm cases of 6 big files, work157-scratch-20261104
  pf-*.txt / each-*.txt): only-on-#157 failures were
  test_card_token_129 Tcl-mark and test_refresh_guard_136 pick dialog (both
  pass alone), test_ui_rework review safe default (also fails alone on #156:
  the 5 s countdown ends during the slow test under load) and
  test_reflow_large_text Confirm x2 (real; fixed by the follow-up, which
  passes the reflow case plus #155/#156/#157 files; with the fix, Confirm
  cases one by one: ui_fit 42/42, reflow 2/2, single_erase_warning_128
  33/33, card_token_129 2/2, tk_runtime 18/19 with the pre-existing
  refresh-from-Confirm case; work159-scratch-20261105/fix157-each.txt).
  Pre-existing on both: tk_runtime refresh-from-Confirm.
- KNOWN, NOT CAUSED HERE: on this Windows host Review before erasing at
  800x600 Extra large never settles in Tk's idle loop (draws in 0.4 s, then
  root.update() does not return) on #156 and #157 alike — the recorded
  "Windows Tk idle-loop hangs (Review extra 800x600)". Linux 72 DPI not
  checked here.
- SCREENS: work157-scratch-20261104/before and after (Confirm empty / wrong
  at 800x600 x3 text sizes, 1024x600, 1024x768, 1280x720, 1280x820 x3,
  1280x1024, 1920x1080), metrics.txt.
- NOT VERIFIED: GTK/Orca runtime, Linux 72 DPI, ISO/QEMU, hosted ci.yml.
  Not pushed to main; merge order #94 -> ... -> #156 -> #157.

## BW-158-LIMITSLINE — One-line SSD limits under the method cards (OWNER CHOSE OPTION B 2026-11-07; IMPLEMENTATION IN PROGRESS)

- 2026-11-05, Claude (Opus 5.5). Backlog #158 (UI review item 32). Branch
  `feat/method-limits-line-158` (no commits; @ d55220e), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-158-20261105` (clean; the
  measurement prototype was reverted). Scratch:
  `work158-scratch-20261105` (shots158.py; before/, opt-base/, opt-A/,
  opt-B/, opt-C/ with metrics.txt and screenshots).
- STATUS: the task requires explicit owner approval before implementing or
  merging anything that depends on the decision. No approval was available
  in the session, so it stopped at the proposal. Coordinate with #159
  (implemented after, below), #160, #161, #186.
- FINDING: the two acceptance criteria conflict on today's cards. At 800x600
  the title block and disk card take ~190 px and each method card was
  140–180 px, so no placement of the limits text alone puts all three cards
  above the fold. Baseline: the limits panel is already below the fold on
  every short window (800x600, 1024x600, 1280x720) and Quick zero was never
  fully visible at any measured size.
- OPTIONS MEASURED (SSD, Tk, before #159):
  A. As worded: one line directly under the cards. The line is never visible
     without scrolling at any size (fails Ref #18).
  B. One line between the disk card and the cards. Always visible at every
     size and text size; cards no better than today at 800x600.
  C. B plus compact unselected cards (title and sentence only). Line always
     visible; all three cards fully visible at 1280x720 and 1280x820, still
     not at 800x600 or 1024x768.
  D. Keep today's panel.
  #159 (title, sentence, time line) now shrinks the cards to 102–125 px,
  which is the prerequisite for any "all three cards above the fold" goal;
  B or C must be re-measured on top of #159 once chosen.
- RECOMMENDATION: B (line above the cards, full text under its Show more
  and "Storage limits (L)"), re-measured after #159; it is the only option
  that keeps the limits visible without scrolling at 800x600 and largest
  text (Ref #18).
- CLAIMS CHECK (for owner sign-off): the line "On SSDs, overwriting may not
  reach every hidden area." stays within docs/claims.md ("SSD results depend
  on the drive's controller"; "overwrites the storage the drive exposes"; no
  sanitize/secure-erase claim). The full storage.OVERWRITE_LIMITS text stays
  one action away. Open owner questions: is a one-line summary prominent
  enough for docs/method-and-storage-wording-validation.md's "prominent SSD
  limits"; HDD and unknown disks show a notice today too — keep a line for
  them ("Hidden or remapped sectors may remain.") or SSD/NVMe only.
- NEXT ACTION: owner picks A/B/C/D and confirms the claims wording; then
  implement on `feat/method-limits-line-158` rebased onto the #159 branch,
  with a `safety:`-free UI commit, tests and before/after screenshots.

## BW-159-METHODCARDS — Method cards show title, one sentence and a time line (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/method-cards-159` (stacked
  on `fix/confirm-spacing-157` @ 595224a; commits 741e417 feat, 2a0fa29
  fix), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-159-20261105`. Backlog #159 (UI
  review item 33). Ref #158 (above), #160, #161.
- BASELINE (work159-scratch-20261105/before, metrics.txt): each card had
  five to seven lines (sentence, overwrite count, check, rough guide, extra
  note, Everyday limits note): 140–231 px tall. When the size was unknown
  the time guide was hidden, so cards could not be compared on time.
- WHAT CHANGED (presentation only; METHODS, argv, verification, gates and
  copy of existing strings unchanged; not a `safety:` change):
  * copy.method_time_line(method, disk): the existing cautious guide
    (progress.time_guide ranges, "not promised"), or the new
    TIME_GUIDE_UNKNOWN "Time depends on the disk." (FR/DE/ES/IT drafts).
  * Tk card: title + chip (Recommended / More overwrites / No check), the
    one sentence (Quick zero's says it does not check the result), and a
    clock + time line with that card's own Show more on the same row. The
    counts, check sentence, Three overwrites note and Everyday limits note
    open under it. Show more never chooses a method (Enter, Space or click;
    focus stays on it after the rebuild; opened details scroll into view
    without moving the card's top away). Clicking the card or 1/2/3 still
    chooses. Last chance still states the exact counts.
  * Web preview: same card; the choice (role=button) and the toggle are
    siblings, never nested; per-disk `methodTimes` in the payload.
  * GTK, curses, plain console: layouts unchanged; every method now has
    its time line (Orca name and visible line), unknown size included.
  * Docs: screens.md, progress-timing.md, accessibility-lowres-matrix.md,
    translations.md.
- RESULT (Tk 800x600..1280x820, all text sizes): cards 102–125 px (from
  140–231); at 800x600 Standard Everyday and Three overwrites are fully
  visible (was Everyday only), at 1280x720 all three.
- TESTS: new tests/test_method_cards_159.py (23): time line = guide when
  known; "Time depends on the disk." for 4 unknown-size cases, no disk and
  no estimate; translated, no digits; method mapping unchanged; Tk cards
  show only title/sentence/time for HDD, SSD and unknown; cards <= 120 px at
  800x600; Show more opens only its card, never chooses, keeps focus,
  closes; Enter and Space on it never advance; details scroll into view
  (Standard, Extra large); card click still chooses, gates unchanged; no
  clipping at 3 sizes with details open; plain console and curses show the
  unknown line; preview payload, sibling toggle, handler never sets the
  method. OLD-CODE: on d55220e 19 of the 21 cases then in the file failed
  (pf-base.txt; the mapping check passes by design); the two later cases
  (keyboard toggle, details scroll) need the new toggle. Updated:
  test_tk_runtime (method facts and the Everyday limits-note fit open the
  card's Show more first); test_ui_polish unknown-size case now expects
  "Time depends on the disk." with a clock on every card (2a0fa29).
- CHECKS (Windows-native route): test_method_cards_159 23/23 (Tk cases one
  by one); ruff clean; mypy --platform linux clean. RELATED-FILE
  COMPARISON (79 files whole, #159 vs #157 base d55220e, pf-new/pf-base
  .txt; Method cases of 4 big files, each-new.txt): only-on-#159 were
  test_ui_polish unknown-size (intended, updated), test_slow_unusual
  refresh loop (REAL: Check disks again called .clear() on the open-details
  set, which a partially built app lacks; fixed in 2a0fa29 by assignment,
  failure set of that file now identical to base), power_badge and
  step_progress header (pass alone), test_time_guide_other_views
  collection error (passes on rerun). Big files: ui_fit Method 20/20,
  reflow 2/2, tk_runtime 28/29 with refresh-from-Method failing on base too
  (with Confirm and Last chance). Post-rebase stack check on the #161 tip:
  new files of #157/#159/#160/#161 pass, reflow 4/4, ui_polish Method
  25/25; only the pre-existing test_ui_system selector failure (#144
  `.powerbadge`, see BW-160).
- SCREENS: work159-scratch-20261105/before, after (Tk Method for SSD, HDD,
  unknown size at 800x600 x3 text sizes, 1024x600, 1024x768, 1280x720,
  1280x820 x3; metrics.txt; cmpshots.py), web-before-*/web-after-*
  (preview 800x600 and 1280x900, closed and with Quick zero open),
  web-probe-after.txt, curses-unknown.txt.
- NOT VERIFIED: GTK/Orca runtime and speech, Linux 72 DPI, ISO/QEMU,
  hosted ci.yml, native review of TIME_GUIDE_UNKNOWN drafts. Not pushed to
  main; merge order #94 -> ... -> #157 -> #159.

## BW-160-EVERYDAYCAVEAT — Everyday 'checks only exposed storage' caveat off the main card (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/everyday-caveat-160`
  (stacked on `feat/method-cards-159` @ 0205571; commit 18cfe5a), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-160-20261105`. Backlog #160 (UI
  review item 34). Ref #158 (proposal, owner decision pending), #159.
- CLAIMS CHECK: docs/claims.md and docs/storage-and-controller-limits.md do
  not require copy.EVERYDAY_LIMITS ("This checks only storage the disk
  exposes. It does not promise how long it will take. A saved report is not
  extra proof of hidden areas.") on the card. The method-selection warning
  they do require (storage_limits.OVERWRITE_LIMITS via the storage limits
  notice and "Storage limits (L)") stays on the Method screen, unchanged
  (#158's subject). A test pins both facts.
- BASELINE: original code — the caveat was the last paragraph of the
  Everyday card (work159-scratch-20261105/before/method-*-800x600.png);
  GTK showed it as a focusable label on the Method screen; the plain
  console appended it to Everyday's line (work160-scratch-20261105/
  console-before.txt); curses paged it after the choices. #159 had already
  moved it under the Everyday card's Show more in Tk and the web preview.
- WHAT CHANGED (presentation only; wording, METHODS, argv and gates
  unchanged): GTK puts it in a collapsed Show more expander (pattern of
  #141/#146) named "Show more: Everyday", label focusable and selectable;
  plain console prints "Everyday: <caveat>" after the three choices instead
  of inside Everyday's line. Curses unchanged (already paged after the
  choices, Up/Down to read more). docs/screens.md row.
- FILES: src/beamo_wipe/ui/accessible_wizard.py,
  src/beamo_wipe/ui/console_wizard.py, tests/test_everyday_caveat_160.py
  (new, 9), tests/test_accessible_runtime.py (expander asserted),
  docs/screens.md.
- TESTS: wording and claims facts; storage limits notice still on the
  Method screen; plain console line order; curses 80x25 first page keeps
  the choices and the caveat follows them; GTK source expander; preview
  caveat only in opened details; Tk caveat hidden until Show more at
  800x600 Standard and 1280x820 Large, method unchanged. OLD-CODE: on the
  original code (d55220e) the preview and both Tk cases fail; on #159
  (e270780) the plain console and GTK cases fail
  (work160-scratch-20261105/oldcode-*.txt).
- CHECKS (Windows-native route): 9/9 (Tk cases one by one); ruff clean;
  mypy --platform linux clean; console/copy/ui_system/language/method
  files pass except pre-existing failures that also fail on the original
  code: test_method_operation_copy evidence/report cases (Windows temp
  files) and test_ui_system::test_gallery_identity_selectors_cannot_clip
  (the #144 `.powerbadge` nowrap rule; FOLLOW-UP, not caused here: the
  gallery's identity selectors must either avoid nowrap or the test must
  exempt the header badge — decide with #144's owner).
- SCREENS: work160-scratch-20261105/after (Tk Method 800x600 Standard and
  Extra large, 1280x820: closed and Everyday open; metrics.txt says the
  caveat is hidden closed and shown open), console-before/after.txt.
- NOT VERIFIED: GTK/Orca runtime (gi unavailable on this host; the
  expander and its spoken name are untested at runtime), Linux 72 DPI,
  ISO/QEMU, hosted ci.yml. Not pushed to main; merge order ... #157 ->
  #159 -> #160.

## BW-161-RARELYNEEDED — Three overwrites tagged 'Rarely needed' with a Show more reason (IMPLEMENTED LOCALLY — COPY APPROVED BY OWNER 2026-11-07; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/rarely-needed-161` (stacked
  on `feat/everyday-caveat-160` @ cec9ecf; commit a8f2a2c), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-161-20261105`. Backlog #161 (UI
  review item 35). Ref #159.
- OWNER SIGN-OFF REQUIRED (task requirement; not yet given): the English
  copy below. Do not merge #161 until the owner approves it or supplies
  replacement wording; translations are drafts for native review.
  * Chip (replaces "More overwrites", which only repeated the title):
    "Rarely needed".
  * Show more explanation (methods.EXTRA_WORK_DOD): "Three times the
    overwrites of Everyday, so it takes longer. Extra passes do not reach
    hidden storage. Everyday is the usual choice. This is not a DoD
    certificate."
- CLAIMS CHECK: within docs/claims.md and docs/storage-and-controller-
  limits.md — "Extra passes do not reach hidden storage" is the existing
  approved sentence ("Additional overwrite passes do not fix these
  limitations"); "takes longer" is factual (4 full-disk passes vs 2);
  "This is not a DoD certificate." is docs/ADVANCED.md's wording (kept as
  required); no "DoD certified", certification, guarantee or
  unrecoverability claim. ES/IT first drafts "No es un certificado DoD" /
  "Non è un certificato DoD" read as "DoD certified" and failed
  test_language_selection; reworded to "El patrón DoD no supone ningún
  certificado." / "Il modello DoD non comporta alcun certificato."
- BASELINE: work161-scratch-20261105/before (Tk Method closed and with
  Three overwrites open: EN 800x600 Standard/Extra large, 1280x820, DE
  800x600, FR 1280x820 Large; metrics.txt), console-before.txt.
- WHAT CHANGED (copy and placement only; dodshort, rounds=1, verify=last,
  noblank, argv unchanged): methods.MARK_MORE_OVERWRITES ->
  MARK_RARELY_NEEDED; EXTRA_WORK_DOD reworded (EN + FR/DE/ES/IT drafts).
  Tk and preview show the neutral chip (not the warning colour) and the
  reason under the card's Show more (#159). GTK: the explanation left the
  radio label for that method's Show more expander ("Show more: Three
  overwrites", #160 pattern). Plain console: "[Rarely needed]" on the
  choice, "Three overwrites: <reason>" after the choices; curses: the
  paged note is prefixed with the method name. Docs: screens.md,
  translations.md.
- TESTS: new tests/test_rarely_needed_161.py (10): tag and wording;
  claims (ADVANCED.md sentence, "DoD" kept, Everyday named, forbidden
  phrases incl. ES/IT/FR/DE forms, every language); method mapping
  unchanged; plain console; curses first page and paged reason; GTK source
  (not in the radio label, in the expander); preview payload; Tk chip
  visible, neutral colour, reason only after Show more, no clipping (EN
  Standard/Extra large, DE). OLD-CODE (#160 @ 3910f41): 9/10 fail (the
  mapping check passes by design). Updated: test_ui_system chip text.
- CHECKS (Windows-native route): 10/10 (Tk cases one by one); ruff
  clean; mypy --platform linux clean; console, copy, ui_system,
  language (incl. ES/IT forbidden-claim checks), translation, gallery and
  method files pass except pre-existing failures that also fail on #160:
  test_ui_system selector (#144), test_export_worker_locale and
  test_language_snapshot (Windows subprocess/environment). Post-rebase
  stack check (all #157–#161 files) passes.
- SCREENS: work161-scratch-20261105/after (same states as before),
  console-after.txt; preview work159-scratch-20261105/web-after161-*.png.
- NOT VERIFIED: owner copy sign-off, GTK/Orca runtime, Linux 72 DPI,
  ISO/QEMU, hosted ci.yml, native review of the drafts.

## BW-162-COUNTDOWNCOPY — Review lead: 'Erasing starts only when you press Erase now' (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/countdown-copy-162` (stacked
  on `feat/rarely-needed-161` @ bae2823; commit beab555 safety:), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-162-20261105`. Backlog #162 (UI
  review item 36). Ref #163 (not implemented here).
- BASELINE: copy.LAST_LEAD "Check the selected disk and method. The
  countdown never starts erasure." (FR/DE/ES/IT equivalents), read by Tk,
  GTK, curses, the plain console and the web preview payload
  (work162-scratch-20261105/before: Tk Review before erasing counting and
  at zero, EN 800x600 Standard/Large, 1280x820 Standard/Extra large, DE
  800x600, FR 1280x820 Large; metrics.txt).
- WHAT CHANGED (copy only; countdown, Erase now gate, argv unchanged):
  LAST_LEAD = "Check the selected disk and method. Erasing starts only
  when you press Erase now."; FR/DE/ES/IT drafts name each language's own
  Erase now label (Effacer maintenant / Jetzt löschen / Borrar ahora /
  Cancella ora). The helper page already says "Nothing is erased until you
  choose Erase now" (unchanged). Docs: screens.md, translations.md.
- FILES: src/beamo_wipe/copy.py, locales/{fr,de,es,it}.py,
  tests/test_countdown_copy_162.py (new, 13), tests/test_console_parity.py,
  tests/test_design_runtime.py, tests/test_tk_runtime.py (pinned the old
  sentence), docs/screens.md, docs/translations.md.
- TESTS: exact English lead; every language names its own BTN_ERASE and
  drops the old sentence; gate unchanged (zero enables Erase now, runner
  not started, still on Review); plain console; curses; GTK source and
  preview payload (EN, DE); Tk at 800x600 Standard/Large and 1280x820
  Extra large: lead shown unclipped, zero enables Erase now, nothing
  starts. OLD-CODE (#161 @ 5fa619c): 9/10 non-Tk cases fail (the gate check
  passes by design).
- CHECKS (Windows-native route): 13/13 (Tk cases one by one);
  test_design_runtime countdown, tk_runtime review/countdown (6),
  console_parity Last chance (4) pass one by one; ruff clean; mypy
  --platform linux clean; copy, ui_system, language, translation, gallery,
  confirmation-gate and curses erase-gate files pass except the
  pre-existing test_ui_system selector failure (#144, see BW-160).
- KNOWN, NOT CAUSED HERE: Review before erasing at 800x600 Extra large
  never settles in Tk's idle loop on this Windows host (recorded "Windows
  Tk idle-loop hangs (Review extra 800x600)"; reproduced on #156 and #157
  with the old copy). That state is left out of the new test and the
  screenshots; Linux 72 DPI still unchecked.
- SCREENS: work162-scratch-20261105/before and after (same states).
- NOT VERIFIED: GTK/Orca runtime and speech, Linux 72 DPI, ISO/QEMU,
  hosted ci.yml, native review of the drafts. Not pushed to main; merge
  order ... #157 -> #159 -> #160 -> #161 (after copy sign-off) -> #162.

## BW-163-COUNTDOWNREADY — Review ring shows a check mark and 'Ready', not '0' (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/countdown-ready-163`
  (stacked on `fix/countdown-copy-162` @ f798714; commit e7d7e06 safety:),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-163-20261105`. Backlog
  #163 (UI review item 37). Ref #162.
- BASELINE (work163-scratch-20261105/before, metrics.txt): at zero the Tk
  ring showed "0" (PRIMARY) with COUNTDOWN_READY beside it; GTK only
  changed a plain label's text (no announcement); curses footer "Enter to
  erase."; plain console went straight to its ERASE prompt; preview ring
  "0".
- WHAT CHANGED (presentation only; countdown, gate, argv unchanged):
  copy.COUNTDOWN_READY_WORD "Ready", copy.COUNTDOWN_AVAILABLE "Erase now is
  available." (+ FR/DE/ES/IT drafts naming each BTN_ERASE). Tk: check mark
  drawn in the full ring, the number's window item hidden, "Ready" (bold,
  PRIMARY) packed above the caption only when ready and removed if the
  countdown restarts. GTK: an ALERT label "Ready. Erase now is available."
  hidden (no_show_all) until erase_enabled, then shown — no grab_focus, so
  focus stays on Back. curses footer "Ready. Enter to erase."; plain console
  prints "Ready. Erase now is available." before "Type ERASE to start".
  Preview: SVG check, "Ready" word, sr-only role=status line (best effort:
  the preview redraws each second). translation consistency now also
  checks COUNTDOWN_AVAILABLE and LAST_LEAD name BTN_ERASE. Docs:
  screens.md, translations.md.
- FILES: src/beamo_wipe/{copy,gallery}.py, locales/{fr,de,es,it}.py,
  ui/{tk_wizard,accessible_wizard,console_wizard}.py,
  tests/test_countdown_ready_163.py (new, 11), tests/test_design_runtime.py
  (was '0'), tests/test_translation_consistency_20261027.py,
  docs/screens.md, docs/translations.md.
- TESTS: copy in every language; gate unchanged; curses footer only when
  enabled; plain console line; GTK source (alert, no focus move, toggled by
  erase_enabled); preview payload/markup; rendered Tk ready state at
  800x600 Standard/Large, 1280x820 Extra large, DE 800x600 (check mark,
  hidden number, Ready above caption in view, no clipping, nothing
  started); restarted countdown removes Ready and the check mark.
  OLD-CODE (#162 @ f798714): 10/11 fail (the gate check passes by design).
- CHECKS (Windows-native route): 11/11 (Tk one by one); ruff clean; mypy
  --platform linux clean (a create_line overload error found and fixed
  before commit); related non-Tk files: failure set identical to #162 (9
  pre-existing export/cancel/evidence cases in
  test_accountable_audit_2026_09_03 and the #144 selector case); Tk:
  design_runtime countdown, ui_fit 40/40, review_visible, #162 Tk cases
  pass; tk_runtime 23/26 with refresh-from-Last-chance and both KP_Enter
  cases failing on #162 too; single_erase_warning_128 42/44 with the two
  800x600 Extra large Review cases hanging (known Windows Tk idle-loop
  hang, BW-162).
- SCREENS: work163-scratch-20261105/before and after (counting and ready:
  EN 800x600 Standard/Large, 1280x820 Standard/Extra large, DE 800x600,
  FR 1280x820 Large).
- NOT VERIFIED: Orca actually speaking the alert (GTK unavailable here),
  Linux 72 DPI, ISO/QEMU, hosted ci.yml, native review of the drafts.

## BW-164-REVIEWMETHODONCE — Review describes the method once (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/review-method-once-164`
  (stacked on `feat/countdown-ready-163` @ 3beb2c2; commit d0415be safety:),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-164-20261105`. Backlog
  #164 (UI review item 38). Keeps #33's operation summaries intact.
- BASELINE (work164-scratch-20261105/before, console-before.txt): Review
  showed "One overwrite, followed by verification." and "Everyday: 1
  overwrite pass: random data. Then we check the last overwrite." on Tk
  (bold + muted; below the countdown when stacked), GTK, curses, the plain
  console and the web preview.
- WHAT CHANGED (presentation only; METHODS, argv, verification, gates
  unchanged): copy.REVIEW_METHOD_LINE "{method}: {operation}" (FR
  "{method} : {operation}"; DE/ES/IT drafts), Wizard.review_method_line =
  method title + #33's operation summary, e.g. "Everyday: One overwrite,
  followed by verification." / "Quick zero: One overwrite. Verification is
  not performed." Review shows only that line on every surface; Working and
  Done keep their method lines. Preview payload `reviewLine`.
- FILES: src/beamo_wipe/{copy,wizard,gallery}.py, locales/{fr,de,es,it}.py,
  ui/{tk_wizard,accessible_wizard,console_wizard}.py,
  tests/test_review_method_once_164.py (new, 18), test_console_parity,
  test_method_operation_copy, test_tk_runtime (method facts on Review),
  test_ui_rework, test_console_enter_interleaved_pass25_ui (mock gains
  review_method_line), docs/screens.md, docs/translations.md.
- TESTS: line per method incl. verification yes/no and no "verified" for
  Quick zero; every language keeps name + operation; plain console and
  curses show it once and no pass detail; GTK source; preview markup; Tk
  at 800x600, 1280x820, 1280x820 Extra large for Everyday and Quick zero:
  exactly one method line, no clipping, nothing enabled or started.
  OLD-CODE (#163 @ 3beb2c2): 18/18 fail.
- CHECKS (Windows-native route): 18/18 (Tk one by one); ruff clean; mypy
  --platform linux clean; non-Tk related files vs #163: only new failure
  was the pass25 mock lacking review_method_line (fixed); remaining
  failures identical to #163 (Windows /tmp/beamo-wipe permission cases in
  test_last_chance_operation / test_operation_identity, evidence and
  export cases). Tk one by one: ui_fit Review 124/124, single_erase_128
  Review (not Extra 800x600) 37/37, #163 Tk 6/6, ui_rework review 1/1,
  tk_runtime 27/30 with refresh-from-Last-chance and both KP_Enter cases
  failing on #163 too.
- SCREENS: work164-scratch-20261105/before and after (Review counting and
  ready, EN 800x600 Standard/Large, 1280x820 Standard/Extra large, DE
  800x600, FR 1280x820 Large), console-before/after.txt.
- NOT VERIFIED: GTK/Orca runtime, Linux 72 DPI, ISO/QEMU, hosted ci.yml,
  native review of REVIEW_METHOD_LINE drafts.
- QUEUE AT THIS POINT (owner prompts received, in order; each gets its own
  branch stacked on the previous): #165 curses Review focus (edit script
  ready in work165-scratch-20261105/edit_curses.py), #166 step name "Final
  check" (work166-scratch-20261105/edit_step.py), #167 Working start/finish
  times (owner question: the wall clock is never trusted today, so only the
  relative form would show), #168 keep the screen on during an erase
  (xset s off around nwipe via the SleepInhibit pattern; QEMU check
  blocked without an authorized isolated VM).

## BW-165-REVIEWENTERFOCUS — Enter on Review presses only the focused button on every surface (IMPLEMENTED LOCALLY, safety: commit; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, REAL TERMINAL, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `safety/review-enter-focus-165`
  (stacked on `fix/review-method-once-164` @ dbe5793; commit 1603a08 safety:),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-165-20261105`. Backlog
  #165 (UI review item 39), SAFETY-SENSITIVE. Ref #49 (Enter activates only
  the focused control), #162.
- CURRENT BEHAVIOUR DOCUMENTED (before):
  * Tk: Enter runs only the focused _Button's command; Review focuses Back;
    Erase now has takefocus=0 until enabled, then Tab reaches it; Enter on
    a focused disabled Erase now does nothing; with no button focused Enter
    does nothing; held/X11-repeat Return is claimed once.
  * GTK: on Review, Enter clicks only a focused, sensitive registered
    action; arrival focus is the warning label (no-op); Erase now is
    insensitive during the countdown; held Return/KP_Enter/Space repeats
    (same server timestamp) are swallowed.
  * curses: no focus. Once the ready frame was painted, a single Enter on
    Review called confirm_erase() (_handle); during the countdown Enter was
    ignored; held/repeated Enter needed a 1 s quiet gap. Footer "Ready.
    Enter to erase."
  * plain console: after the countdown it asks "Type ERASE to start:";
    anything else goes back.
- WHAT CHANGED (curses only; the wizard gate is unchanged): Review shows
  `[> Back <]    [ Erase now ]` (focus marked with > <, not colour only)
  and Tk's hint "Esc goes back. Tab to Erase now, then Enter after the
  countdown." Focus starts on Back and returns there on arrival, on leaving
  and whenever Erase now is not enabled (restarted countdown); Tab,
  Shift-Tab, Left and Right move it; Erase now takes it only on a painted
  ready frame. Enter presses the highlighted button: Back goes back (also
  during the countdown, as Tk/GTK), Erase now calls confirm_erase() only on
  a painted, enabled frame. _handle no longer erases on a bare Enter (fail
  closed). copy.CON_LAST_ERASE ("Enter to erase.") removed with its locale
  entries; the ready line is #163's "Ready. Erase now is available." Docs:
  screens.md, compatibility-matrix.md KB-07.
- FILES: src/beamo_wipe/ui/console_wizard.py, src/beamo_wipe/copy.py,
  locales/{fr,de,es,it}.py, tests/test_review_enter_focus_165.py (new, 16),
  tests/test_countdown_ready_163.py, tests/test_separate_footer_actions.py,
  docs/screens.md, docs/compatibility-matrix.md.
- TESTS: curses scripted loop (fake terminal, fake monotonic clock, erase
  starts recorded): Enter during the countdown -> back; Enter right after
  the countdown on default focus -> back; Tab then Enter -> one erase start;
  Shift-Tab/Left/Right likewise; Tab twice -> back; Tab during the
  countdown cannot reach Erase now; restarted countdown returns focus to
  Back; _handle never erases on 10/13/KEY_ENTER; footer text; plain console
  still needs ERASE. Tk: Enter during and right after the countdown ->
  back, Erase now not focusable while counting, Tab-focused Erase now +
  Enter -> erase. GTK (skips without gi): Enter on the warning or an
  insensitive Erase now does nothing; on a sensitive focused Erase now it
  starts. OLD-CODE (#164 @ dbe5793): the 8 curses behaviour cases fail
  (incl. the fail-closed _handle case); BTAB/LEFT/RIGHT, plain console and
  the Tk cases pass there by design (Tk/plain behaviour was already right).
- UPDATED EXISTING GATE TESTS (guarantees kept, key sequence adds Tab
  before the erasing Enter): test_curses_rendered_erase_gate_pass18 (the
  two launch arrivals; the early/crossing arrivals still launch nothing),
  test_curses_review_page_pass18_ui, test_curses_review_paint_pass6,
  test_console_key_origin_pass5 (S-after-start cases), test_preview (Review
  hint), test_countdown_ready_163 and test_separate_footer_actions
  (footer). Removed unused copy.HINT_LAST_CHANCE and CON_LAST_ERASE.
- CHECKS (Windows-native route): 16/16 (Tk/GTK one by one; GTK skips
  without gi); ruff clean; mypy --platform linux clean; 46 console/review/
  footer/gate files vs #164: no #165-only failure after the updates above
  (one test_keyboard_layout DE fit case failed under load and passes 20/20
  alone); Tk one by one: tk_runtime Review 23/26 with the same three
  pre-existing cases as #163/#164, separate_footer 3/3, #163 Tk 6/6.
- SCREENS: console-before.txt / console-after.txt (curses Review frame).
  The Tk/GTK Review is unchanged.
- NOT VERIFIED: GTK runtime (gi unavailable here), a real terminal's
  KEY_BTAB/Left/Right codes, Linux 72 DPI, ISO/QEMU, hosted ci.yml.

## BW-166-FINALCHECKSTEP — Header names Review as the final check (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/final-check-step-166`
  (stacked on `safety/review-enter-focus-165` @ 2e1c48a; commit ef88356),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-166-20261105`. Backlog
  #166 (UI review item 40). Ref #130, #138.
- BASELINE (work164-scratch-20261105/before/last-en-standard-1280x820-*):
  the header said "Step 6 of 6 · Review" beside the stepper with
  Preparation highlighted.
- DECISION: "Final check", not the example "Final check before erasing":
  #138 decided (and test_stage_names_138 pins) that step names never use
  the erase verb because Review comes before the Erase stage. "Final check"
  says it is the last step; the stage stepper keeps Preparation (Review is
  still preparation per #130/#138). Owner may override the wording.
- WHAT CHANGED (copy only): copy.STEP_NAME_REVIEW "Final check" (FR
  "Dernière vérification", DE "Letzte Prüfung", ES "Última comprobación",
  IT "Controllo finale"; drafts). Header "Step 6 of 6 · Final check",
  spoken "Preparation, step 6 of 6: Final check.", same in curses, the
  plain console and the web preview (one source). Long translations still
  fall back to "Step 6 of 6" when they do not fit (existing rule).
- FILES: src/beamo_wipe/copy.py, locales/{fr,de,es,it}.py,
  tests/test_final_check_step_166.py (new, 10), tests/test_stage_names_138,
  test_step_progress_130, test_journey_stages, docs/screens.md,
  docs/translations.md.
- CHECKS (Windows-native route): 10/10 (Tk one by one); stage/journey/step
  files pass except test_journey_stages curses 80x24 Pick (fails on #160
  and #165 too); ruff clean; mypy --platform linux clean; language, ui_system,
  console files pass except the known #144 selector case; Tk step-bar
  header 9/17 with test_tk_long_translations_fit_at_800x600 x8 failing on
  #165 too (the #144 power badge's header text is not in that test's
  allowed list; FOLLOW-UP with #144).
- SCREENS: work166-scratch-20261105/after (Review header, same states as
  BW-163/164).
- NOT VERIFIED: Orca speech, Linux 72 DPI, ISO/QEMU, hosted ci.yml, native
  review of the drafts.

## BW-167-WORKINGTIMES — Working says when it started and when to come back (IMPLEMENTED LOCALLY; OWNER DECIDED 2026-11-07: RELATIVE TIMES ONLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/working-times-167` (stacked
  on `fix/final-check-step-166` @ 4c3465b; commit 2d5bde9), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-167-20261105`. Backlog #167 (UI
  review item 41). Ref #36 (clock confidence), #132 (glance), #133.
- OWNER QUESTION (asked 2026-11-05, unanswered): may the OS clock ever be
  treated as trusted for Working's clock times? Existing logic never trusts
  it (evidence.wall_timestamps records os_utc/injected as "unverified"; no
  "verified" source exists). So the live USB shows the relative wording;
  the clock-time wording is implemented and tested behind
  Wizard.wall_clock_trusted (False; only an explicit True enables it).
- BASELINE (work167-scratch-20261105/before): the large time line was
  "About 50 minutes left" (validated estimate) or "Running for 12 minutes";
  an "Elapsed: …" note appeared with an estimate.
- WHAT CHANGED (presentation only; estimate gates, completion, evidence
  unchanged): ProgressView gains wall_now / wall_trusted; glance_time is
  untrusted: "Started 12 minutes ago · about 50 minutes left" (or just
  "Started 12 minutes ago" without an estimate, "· less than 1 minute
  left" under a minute); trusted: "Started 2:02 PM · expected around 3:05
  PM" (finish rounded up to 5 min; FR/DE/ES/IT 24-hour). Invalid monotonic
  clock hides the started part; unusable wall time falls back to relative.
  The Elapsed note is removed. One source for Tk (font_size_big), GTK
  (glance + paced Orca summary), curses, the plain console and the web
  preview. progress.GLANCE_RUNNING removed. Docs: progress-timing.md,
  translations.md.
- FILES: src/beamo_wipe/{progress,wizard}.py, locales/{fr,de,es,it}.py,
  tests/test_working_times_167.py (new, 9), test_working_glance_132,
  test_progress_timing, test_tk_runtime, docs/progress-timing.md,
  docs/translations.md.
- TESTS: untrusted with/without estimate and under a minute; trusted
  times, 5-minute rounding at and past the mark; unknown/broken clocks;
  no Elapsed note; DE/FR wording and every language complete; the live
  wizard never claims trust (and only True enables it) next to the
  evidence confidence logic; preview payload; Tk line in the large font for
  both. OLD-CODE (#166 @ 4c3465b): 9/9 fail.
- CHECKS (Windows-native route): 9/9 (Tk one by one); ruff clean; mypy
  --platform linux clean; glance/progress/language/console files pass
  except pre-existing failures that also fail on #166:
  test_progress_timing freeze-evidence and real-runner ETA cases (Windows
  tmp / SIGUSR1), test_gallery_working_focus_pass35_ui (renderPowerBadge
  missing from the extracted script, #144), test_ui_system selector (#144),
  tk_runtime keyboard_only_flow_reaches_working (needs a real start). Tk:
  working_glance_132 18/18, tk_runtime Working/timing 11/12.
- SCREENS: work167-scratch-20261105/before, after (untrusted), and
  after-trusted (flag set): EN 1280x820 with/without estimate, 800x600
  Standard/Large, DE 800x600, FR 1280x820 Large.
- NOT VERIFIED: Orca speech of the new line, Linux 72 DPI, ISO/QEMU,
  hosted ci.yml, native review of the drafts.
- QUEUE (owner prompts received, in order): #168 keep the screen on during
  an erase, #169 result-screen key hints, #170 report-status line only on
  failure, #171 compact result summary card.

## BW-168-SCREENAWAKE — Keep the screen lit while erasing (IMPLEMENTED LOCALLY; QEMU / LIVE X CHECK BLOCKED; HOSTED GATE, ISO BUILD, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/screen-awake-168` (stacked
  on `feat/working-times-167` @ f3e6b72; commit 33a7278), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-168-20261105`. Backlog #168 (UI
  review item 42). Ref #39 (SleepInhibit), #132, #133.
- WHERE BLANKING COMES FROM: packaging/live/.../etc/X11/xorg.conf.d/
  10-beamo.conf (ServerFlags BlankTime 10, Standby/Suspend/OffTime 0) and
  the launcher usr/local/bin/beamo-wipe (`xset s 600 s blank s on`, `xset
  dpms 0 0 0`). DPMS never powers the panel down; the screensaver blanks.
- WHAT CHANGED: sleep_inhibit.SleepInhibit (the existing power helper the
  real NwipeRunner starts/stops around nwipe) now also runs `xset s off`
  when the erase starts and `xset s 600 s blank s on` (the launcher policy)
  when it stops, only if it turned blanking off. Live USB only, never dry
  run or preview, never without DISPLAY or /usr/bin/xset; DISPLAY and
  XAUTHORITY are passed explicitly into the clean subprocess env; timeout
  5 s; failures logged (power/display_blanking_change_failed) and never
  block the erase. DPMS, lid, suspend, power-button handling untouched.
  The "screen may go dark" note left Tk and GTK Owner and the web preview;
  curses and the plain console keep it (X settings cannot keep a Linux
  console lit). The offline helper keeps its sentence (blanking still
  applies outside an erase). OLED burn-in: considered; the Working screen
  changes over time (percentage, bar), and dimming is not available via
  xset, so no dim mode was added.
- FILES: src/beamo_wipe/sleep_inhibit.py, ui/tk_wizard.py,
  ui/accessible_wizard.py, gallery.py, copy.py (comment),
  tests/test_screen_awake_168.py (new, 11), tests/test_tk_runtime.py (Owner
  no longer shows the note), docs/live-session-power.md, docs/screens.md.
- TESTS: start runs `xset s off` with DISPLAY, stop restores the launcher
  policy once; argv only touches the screensaver; never runs when not
  live, in dry run, without DISPLAY or xset; xset OSError/timeout/non-zero
  never block the erase and nothing is restored; the note only in the
  console fallbacks and not in the preview; Tk Owner shows the power
  reminder without the note. OLD-CODE (#167 @ f3e6b72): 7/11 fail (the 4
  "never runs" cases pass by design).
- CHECKS (Windows-native route): 11/11 (Tk one by one); ruff clean; mypy
  --platform linux clean (a log_diag argument type error found and fixed);
  power/copy/language/console files pass except pre-existing failures also
  on #167 (test_live_session_power spawn case: Windows tmp; receipts case:
  docs/evidence excluded from this sparse checkout) and the #144 selector
  case; tk_runtime Owner 9/9.
- BLOCKED / NOT VERIFIED: the acceptance check "screen stays on during a
  long fake erase; blanking restored afterwards" needs a real X session in
  an isolated x86_64 Linux VM with a disposable target (no host-disk
  passthrough) and the CI image build; no isolated guest is authorized on
  this host (AGENTS.md), so it is pending. Hosted ci.yml not run.
- SCREENS: work168-scratch-20261105/before and after (Owner at 800x600,
  1280x820, 1280x820 Large; metrics.txt shows the note before/after).

## BW-169-RESULTHINTS — Result-screen key hints say exactly what happens (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/result-hints-169` (stacked on
  `feat/screen-awake-168` @ eb07f50; commit 58ef52d), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-169-20261105`. Backlog #169 (UI
  review item 43). Ref #174.
- BEHAVIOUR DOCUMENTED (before): Tk preview result: Enter runs the preview
  again (accept_done_keyboard -> reset_for_preview), Esc does nothing
  (back() is a no-op on DONE), hint "Enter continues. Esc goes back."; Tk
  live: Enter requests shutdown, Esc nothing, hint "Enter requests
  shutdown."; web preview result: default hint, Enter did nothing unless a
  button had focus; curses: "Enter: run again    C: close" (preview) /
  "Enter: shut down" (live), Esc nothing; GTK shows no key hints.
- WHAT CHANGED: copy.HINT_DONE_PREVIEW "Enter runs the preview again."
  (FR/DE/ES/IT drafts); Tk preview result uses it; the web preview result
  shows it and Enter (not on a focused control) runs the preview again,
  like its Run again button and the Tk preview; the stopped preview screen
  keeps its own hint. Live unchanged. No result screen offers Esc or a way
  back into a completed erase. Docs: screens.md.
- FILES: src/beamo_wipe/{copy,gallery}.py, locales/{fr,de,es,it}.py,
  ui/tk_wizard.py, tests/test_result_hints_169.py (new, 8), docs/screens.md.
- TESTS: copy in every language starts with Enter and never mentions Esc;
  back() is a no-op on a result (preview and live); preview Enter runs
  again, live Enter requests shutdown; curses footers; web preview hint and
  Enter handler (ignores focused controls); Tk preview/live hint rendered.
  OLD-CODE (#168 @ eb07f50): 3/8 fail (copy, web, Tk preview); the others
  pin behaviour that was already right.
- CHECKS (Windows-native route): 8/8 (Tk one by one); ruff clean; mypy
  --platform linux clean; preview/gallery/translation/language/ui_system/
  console/result/erase-another files: failure set identical to #168 (36
  pre-existing Windows/env cases).
- SCREENS: work169-scratch-20261105/before and after (Tk result screen,
  preview and live, 1280x820; metrics.txt has the hint text).
- NOT VERIFIED: Linux 72 DPI, hosted ci.yml, native review of the drafts.

## BW-170-REPORTNOTICE — 'Saving a report does not change the result' only after a failed save (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/report-notice-170` (stacked on
  `fix/result-hints-169` @ 0db2331; commit 4c6213a), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-170-20261105`. Backlog #170 (UI
  review item 44). Ref #96 (separation), #135 (report panel).
- BASELINE (work170-scratch-20261105/before): every report panel state
  (ready, failed/unavailable, saved) showed "Saving or checking a report
  does not change the erase result." (plus the unsaved-report warning when
  not saved); the web preview's report panel showed it too.
- DECISION: show it only after a failed save (report export or evidence
  save), where it reassures, rather than under Show more: it is one line
  and only useful at that moment. Not shown twice when the failure text
  (recovery.MEANING_REPORT_ONLY) already says it.
- WHAT CHANGED: report_panel.build_report_panel composes the notice: the
  reassurance only for failed / evidence / unavailable-after-error panels
  without that sentence already, the unsaved-report warning whenever not
  saved. Tk, GTK and curses already render panel.notice, so all follow; the
  web preview drops the line. Erase result and report panel stay separate.
- FILES: src/beamo_wipe/{report_panel,gallery}.py,
  tests/test_report_notice_170.py (new, 9),
  tests/test_separate_report_status.py (now expects the line only after a
  failed save).
- TESTS: absent from ready/saving/saved/unavailable views; the unsaved
  warning kept except when saved; after a failed report save (with and
  without Save offered) and an evidence failure it is said exactly once;
  preview panel has no notice; every surface renders panel.notice. OLD-CODE
  (#169 @ 0db2331): 7/9 fail.
- CHECKS (Windows-native route): 9/9; ruff clean; mypy --platform linux
  clean; test_separate_report_status passes except
  test_export_failure_then_retry_preserves_erase (Windows tmp
  PermissionError, pre-existing).
- SCREENS: work170-scratch-20261105/before and after (verified result,
  report idle / failed / saved, 800x600 and 1280x820; metrics.txt).
- NOT VERIFIED: Orca reading of the failure panel, Linux 72 DPI, hosted
  ci.yml.

## BW-171-RESULTCARD — One compact result card instead of the repeated method line (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/result-card-171` (stacked on
  `fix/report-notice-170` @ f4b5cfa; commit 937da72), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-171-20261105`. Backlog #171 (UI
  review item 45). Ref #127 (photo record), #134, #172.
- BASELINE (work171-scratch-20261105/before): the result screen showed the
  "This disk" card, then (after the report panel) the method line again
  ("Everyday: 1 overwrite pass: …"); start/end times only in the photo
  record; GTK and consoles printed the method line too.
- WHAT CHANGED (presentation only; outcomes, evidence and reports
  unchanged): erase_record.ResultCard / build_card / check_text and
  Wizard.result_card. The card's facts are the photo record's own fields
  (disk, capacity, serial, method, started/ended with the record's
  clock-confidence labels "Started (clock not verified)" / "Ended (…)"),
  plus a Check result row from the on-screen outcome: Verified / Not
  checked (Quick zero) / Stopped (cancelled, interrupted) / Not confirmed
  (completion_missing, indeterminate, stop_unconfirmed) / Failed (the
  rest); preview "Preview: nothing was erased", no times. Elapsed stays
  the line under the headline. Without a final record the card uses the
  same disk/method facts and no times. Tk: the "This disk" box becomes the
  "Summary" card (same identity rendering and Show more) with the fact
  rows; the repeated method line is gone. GTK: identity, then a "Summary"
  heading and a LIST of focusable LIST_ITEM labels. curses / plain
  console: "Label: value" lines in place of the method line. Web preview:
  Method and Check rows in a list. FR/DE/ES/IT drafts.
- FILES: src/beamo_wipe/{erase_record,wizard,gallery}.py,
  locales/{fr,de,es,it}.py, ui/{tk_wizard,accessible_wizard,
  console_wizard}.py, tests/test_result_card_171.py (new, 20),
  tests/test_console_parity.py, tests/test_method_operation_copy.py (Done
  now expects "Method: <title>" instead of the repeated method line).
- TESTS: for every outcome in test_result_presentations.CASES the card's
  disk/method/time values equal the photo record's, RESULT.txt names the
  same method, the check result maps as above and never says Verified
  unless verified, Method precedes Check; Quick zero never reads verified;
  preview card; check_text rules; every language; consoles show the rows
  and not the method line; GTK source list roles; preview payload; Tk
  card at 800x600 and 1280x820 (rows equal Wizard.result_card, no
  clipping, no method line). OLD-CODE (#170 @ f4b5cfa): 20/20 fail.
- CHECKS (Windows-native route): 20/20 (Tk/GTK-source one by one); ruff
  clean; mypy --platform linux clean; 13 files that use the method line,
  record or card vs #170: only the intended expectation changes above
  (updated); test_ui_rework canvas controls [confirm] fails on #170 and
  back to #155 (REGRESSION FROM #155: the hidden keyboard-help row's Change
  button is an unmapped control) — fixed separately as BW-155B.
- SCREENS: work171-scratch-20261105/before and after (verified result,
  report idle / failed / saved, 800x600 and 1280x820).
- NOT VERIFIED: Orca reading the list, Linux 72 DPI, ISO/QEMU, hosted
  ci.yml, native review of the drafts. #172 (rebalance) builds on this.

## BW-175-HELPMENU — One fixed Help & settings menu on every screen (IMPLEMENTED LOCALLY; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/help-settings-menu-175`
  (stacked on `feat/result-card-171` @ a39794d; commit 9548946, `safety:`),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-175-20261105`. Backlog
  #175 (UI review item 49). Ref #135, #144, #174, #179.
- BASELINE (work175-scratch-20261105/before, metrics.txt): footer tools
  changed per screen — Owner: Keyboard layout, Text size, Need a report?;
  Pick/Confirm: Keyboard layout, Text size, Check disks again; Method:
  Advanced, Keyboard layout, Check disks again, Need a report?; Review:
  Keyboard layout, Check disks again; Working: none; Done: Sounds: off,
  Hear again; Splash and Keyboard: none. Curses footer showed "R: Need a
  report?" and "K: Keyboard layout" on some screens.
- WHAT CHANGED: new src/beamo_wipe/help_menu.py (pure model: fixed ORDER,
  MenuItem key/label/enabled/reason, rules) + Wizard.help_menu(),
  Wizard.activate_help_item() (the one guarded path), can_open_advanced,
  KEYBOARD_OPEN_SCREENS / REPORT_HELP_SCREENS (named, unchanged sets).
  Items: Text size, Language and keyboard, Sounds, High contrast (disabled:
  "Not available in this version", until #179), Report help, Advanced
  (Method only — existing limit kept), Keyboard shortcuts (the screen's keys).
  Disabled items stay listed with a reason. Text size: locked on the final
  check and short status screens; enabled elsewhere (was footer-only on
  first screens); consoles: disabled with the existing TEXT_SIZE_CONSOLE
  reason. Tk: "Help & settings" first in the footer tools on every screen
  (splash and status screens get a minimal footer with just it), F10,
  popup above it, kept inside the window. GTK: Gtk.MenuButton + popover,
  unavailable items are focusable labels with "Label — reason" for Orca,
  F10. Curses: F10 opens a full-screen menu (1–7, Up/Down, Enter, Esc),
  "F10: Help & settings" first in the optional footer line; the wizard keeps
  ticking. Plain console: MENU. Web preview: same items and rules from the
  payload (P.helpMenu), aria-disabled + describedby, F10, height capped to
  the window. Removed from the footer: Text size, Keyboard layout, Need a
  report?, Advanced, Sounds on/off. Kept: Check disks again, Screen-reader
  view, Diagnostic, Hear again. R, K and A keys in curses still work and
  are listed under Keyboard shortcuts. FR/DE/ES/IT drafts (key names stay
  English). Docs: docs/screens.md row, docs/screen-reader.md.
- SAFETY: opening reads only; while open the menu owns the keyboard (Esc
  closes it — never Back or Stop; Enter presses only a focused menu control
  — never Erase now; Tab/arrows stay inside); a screen change closes it;
  focus returns to its button; curses holds the closing Enter/Esc so the
  same press cannot act on the screen behind. No token, countdown, method,
  disk selection or nwipe change.
- FILES: src/beamo_wipe/{help_menu (new),copy,wizard,gallery}.py,
  locales/{fr,de,es,it}.py, ui/{tk_wizard,accessible_wizard,
  console_wizard}.py, docs/{screens,screen-reader}.md,
  tests/test_help_menu_175.py (new, 70), and updated expectations (settings
  reached through the menu): tests/test_console_parity.py,
  test_separate_footer_actions.py, test_modern_layout_20261031.py,
  test_preview.py, test_tk_runtime.py, test_slow_unusual_interactions.py,
  test_report_panel_135.py, test_gallery_method_focus_pass22_ui.py.
- TESTS: model (every Screen lists all items in order, disabled ⇒ reason,
  Advanced only on Method, text-size lock), reading changes nothing,
  no item starts an erase on a ready Review, settings/keyboard return,
  every language; Tk (first in footer on 7 screens and no old links, F10 /
  Esc / focus return, reasons, Tab trapped, Enter+Esc on ready Review never
  erase, Esc on Working never asks to stop, text size keeps focus, shortcuts
  page, fits at 800x600 std/extra and 1280x820 large, screen change
  closes); curses (F10 on every footer, reasons, Advanced from Method, ready
  Review never erases, Confirm typing untouched); plain console; GTK source
  (first, owns Esc, F10) + runtime (skipped without gi); preview payload
  rules, source order, node logic. OLD-CODE (#171 @ a39794d): fails at
  collection (no help_menu module).
- CHECKS (Windows-native route): test_help_menu_175 69 passed + 1 skipped
  (GTK runtime, no gi); Tk cases one by one 20/20; ruff clean; mypy
  --platform linux clean. 36 related files vs #171 base (base 168
  pre-existing Windows failures): 44 new at first — all footer-link
  expectations (updated above), plus three real issues fixed: GTK
  KEY_F10 read before the menu check (stub Gdk), FR/DE/ES/IT key names
  must stay English, menu focus reset on redraw (now tracked per item).
  After fixes every one of them passes alone except baseline failures
  (gallery keyboard_setup_choices layoutChanged; Windows tmp
  PermissionError; Windows confirm_erase). 9 base failures passed in this
  run (timing flakes in progress_timing / slow_unusual / ui_rework review).
- SCREENS: work175-scratch-20261105/{before,after} (9 screens × 800x600
  std/extra, 1280x820 std/large; after adds -menu.png; 35/35 menus fit),
  {before,after}/webd + after/webe (web preview, headless Chrome on a
  scratch copy), {before,after}/curses.txt (80x24). Footer height: same on
  Owner/Pick/Confirm/Method/Review/Done; Keyboard 92→122 and Working 84→114
  (one tool row added); splash gains a 39 px footer.
- NOT VERIFIED: GTK popover with Orca, Linux 72 DPI, ISO/QEMU, hosted
  ci.yml, native review of the drafts. Interaction with #174 (collapse key
  hints): the shortcuts page already lists the screen's keys.

## QUEUE — UI review items received 2026-11-05, not started (Claude)

- Pending, in order, each to be stacked on the previous branch:
  BW-155B (Confirm keyboard-help row builds its Change button only while
  shown; test_ui_rework canvas controls [confirm]), #172 (balance result
  screen), #173 (align footer link row; re-measure after #175), #174
  (collapse key hints; #175's Keyboard shortcuts page is the natural home),
  #176 (one selected style), #177 (regular-weight serials, DejaVu Sans
  Mono), #178 (readable disabled buttons + reasons), #179 (high contrast;
  enable the #175 menu item), #180 (glossary + banned-synonym lint), #181
  (reading level check), #183 (Windows "Restart to boot options" — never run
  shutdown on this host; tests with a fake runner; Windows VM check
  BLOCKED, no VM authorized), #184 (brand → boot key, one shared table),
  #185 (Intel VMD/RST empty state; `safety:`; owner to approve warning
  wording).
- #182 (code signing): OWNER DECISION REQUIRED — see BW-182-SIGNING.

## BW-182-SIGNING — Code-sign the Windows launcher (OWNER DECIDED 2026-11-07: STAY UNSIGNED FOR NOW; NOTHING PURCHASED OR CREATED; DEFERRED)

- 2026-11-05, Claude (Opus 5.5). Backlog #182 (UI review item 56). No code,
  workflow, account or purchase change. Research by web sources dated up to
  2026-10-27; prices marked UNCONFIRMED come from resellers or mirrors and
  must be checked before buying.
- TODAY: `Start Beamo Wipe.exe` has no Authenticode signature
  (docs/desktop-entry-design.md, docs/boot-card.md tell users to expect the
  SmartScreen "unknown publisher" warning). Releases are signed and
  published by `release.yml` job `publish` on a Linux Blacksmith runner,
  which already authenticates to Google Cloud (project beamo-wipe) by
  GitHub OIDC; no long-lived key is on a developer machine.
- KEY FACT FOR THE DECISION: no option removes the warning on day one.
  Since Feb/Aug 2024 Microsoft treats EV and OV the same (Trusted Root
  Program 3.D.3; EV "no longer bypasses SmartScreen"). Reputation builds
  per publisher certificate over weeks and hundreds of clean downloads;
  signing every release with the same identity carries it forward. Signing
  does replace "Unknown publisher" with the company name immediately.
- OPTIONS
  A. Microsoft Artifact Signing (formerly Trusted Signing), Basic:
     about $9.99/month (5,000 signatures; UNCONFIRMED figure, Microsoft says
     "starts at $9.99/month"); keys in Microsoft HSMs; 3-day certificates,
     so timestamps are mandatory (timestamp.acs.microsoft.com). Needs an
     Azure paid subscription, a new GitHub→Azure OIDC trust, organization in
     an eligible region, business identifier, domain email, ID check (1–20
     business days); a 3-year business-history rule is reported (Q&A, not in
     current docs; UNCONFIRMED). Billing starts at account creation. Signs
     from Linux with jsign `TRUSTEDSIGNING` (official GitHub action is
     Windows-only).
  B. OV certificate with the key in Google Cloud KMS (HSM protection level):
     certificate about €139–€380/year depending on CA (Certum €209 cloud,
     Sectigo ~$220 via resellers UNCONFIRMED) plus ~$1–2.50/month for the
     HSM key; the CA must accept Google's key attestation (some charge an
     attestation fee, UNCONFIRMED). Validity now max 460 days (CA/B CSC-31,
     from 2026-03-01), so yearly renewal/re-issue. Reuses the existing
     GitHub→Google OIDC publisher identity; signs on the Linux runner with
     jsign `GOOGLECLOUD`, RFC 3161 timestamp, verify with osslsigncode.
     Validation: business address, phone call, D-U-N-S preferred (free).
  C. OV via a CA cloud signer (SSL.com eSigner ~$180–240/year for 240
     signings + certificate; DigiCert KeyLocker ~$700–1,000/year): no own
     HSM key, but a third-party signing credential to store as a CI secret.
  D. EV: ~$300–500+/year, stricter validation, no SmartScreen benefit over
     OV since 2024. Not recommended.
  E. Stay unsigned: keep the documented warning and boot-card guidance.
- RECOMMENDATION: B if the company prefers to keep signing inside the
  existing Google Cloud release identity (no new cloud trust, no secret to
  store); A if the company meets Artifact Signing eligibility (region, ~3
  years of business history) and accepts an Azure subscription — cheapest
  per year. Either way: sign only in `release.yml` `publish` (never on a
  developer machine), RFC 3161 timestamp, verify the signature and the
  timestamp in the same job before upload, record the signer and thumbprint
  in the signed release manifest/inventory, and document user verification
  (Explorer → Properties → Digital Signatures, or
  `Get-AuthenticodeSignature`).
- OWNER DECISIONS NEEDED: (1) option A, B, C or E; (2) budget; (3) the legal
  entity name/country that should appear as publisher and whether it has
  ~3 years of history (for A); (4) who completes CA/Microsoft identity
  validation (cannot be done by an agent).
- AFTER APPROVAL (not started): release.yml signing step behind the
  production environment; secrets/identities only in the CI store; tests
  that the publish script refuses an unsigned or untimestamped exe; docs
  (release docs, boot-card wording "unknown publisher" → "Beamo… verified
  publisher" only once signing ships). Go 1.26.8 and launcher behaviour
  unchanged.
- SOURCES: learn.microsoft.com/windows/apps/package-and-deploy/smartscreen-reputation;
  …/code-signing-options; learn.microsoft.com/azure/artifact-signing/{faq,quickstart,how-to-signing-integrations};
  learn.microsoft.com/security/trusted-root/program-requirements;
  cabforum.org/2025/11/17/ballot-csc-31-maximum-validity-reduction;
  docs.cloud.google.com/kms/docs/reference/pkcs11-jsign; ebourg.github.io/jsign;
  shop.certum.eu/code-signing.html; ssl.com/guide/esigner-pricing-for-code-signing.
- 2026-11-09, Claude (Opus 5.5), research sub-agent. Owner direction
  2026-11-10: prepare so only the purchase remains. LOCAL ONLY, uncommitted, in
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-dec-20261110` (branch
  `fix/owner-decisions-20261110` = origin/main d1c8508). Nothing bought, no
  account, no secret, no push, no hosted run.
  * DECISION RECORDED in `docs/code-signing.md`: Microsoft Artifact Signing
    Basic, US $9.99/month (Azure retail price API, read 2026-11-09), + tax.
    Runner-up: SSL.com OV $129/yr + Google Cloud HSM key ($75 attestation +
    KMS fee). Fallback in same service: individual validation (US/Canada only;
    shows the owner's own name).
  * NEW: `scripts/sign_windows_launcher.py` (jsign 7.6 TRUSTEDSIGNING, pinned
    jar hash, RFC 3161 timestamp, osslsigncode verify, --dry-run) and
    `tests/test_sign_windows_launcher_182.py` (23 passed natively on Windows).
    `release.yml` NOT changed (signing must happen before desktop-build.json
    records the launcher hash; snippet is in the doc).
  * OWNER: confirm legal entity name, country, founding year (3-year rule
    unconfirmed), business ID; then do the purchase steps in the doc and hand
    back the variable names listed there.
  * CODE STILL NEEDED AFTER PURCHASE (not purchase work): opt-in signing hook in
    `scripts/build_desktop.py` before hashing + tests; `verify` job
    `id-token: write` (owner trust decision) + snippet; Microsoft roots PEM at
    `packaging/signing/` with pinned hash; release refusal of unsigned launcher
    when enabled; Blacksmith runner tool check (az, Java, osslsigncode); real
    Windows 10/11 SmartScreen/Smart App Control check; boot-card wording only
    after a signed release ships.

## BW-155B — Confirm layout hint held a hidden Change button (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/layout-hint-build-155`
  (stacked on `feat/help-settings-menu-175` @ 27f4f0b; commit 25362d9),
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-155b-20261105`.
  Regression from #155 found during #171.
- WHAT CHANGED: tk_wizard._confirm keeps an empty hint frame;
  _sync_layout_hint builds the sentence + Change (_build_layout_hint) when
  the hint shows and destroys them when it hides. Same look when shown.
- FILES: src/beamo_wipe/ui/tk_wizard.py, tests/test_layout_hint_build_155b.py (new, 3).
- TESTS / CHECKS: new file 3/3 pass, 3/3 fail on #175 @ 27f4f0b;
  test_ui_rework canvas controls [confirm] now passes (fails on 27f4f0b);
  test_confirm_layout_hint_155 Tk 5/5, test_confirm_spacing_157 15/15 (one
  by one); ruff and mypy --platform linux clean.
- NOT DONE: no new screenshots (rendering of the shown hint is unchanged);
  Linux 72 DPI, hosted ci.yml not run.

## BW-172-BALANCE — Balance the result screen (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, GTK, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/result-balance-172` (stacked
  on `fix/layout-hint-build-155` @ 2e5c3e7; commit a00a936), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-172-20261105`. Backlog #172
  (UI review item 46). Ref #134, #135, #171.
- BASELINE (work172-scratch-20261105/before, before-preview): every live
  result scrolls (content 1,165–1,708 px in a 403–855 px view, 800x600 to
  1920x1080, every text size); the preview result just fits at 1920x1080.
  "Empty space below" no longer reproduces; the top-heavy part was the
  72 px badge + gaps (~180 px) pushing the summary and What next down.
- WHAT CHANGED (Tk): badge 56 px (48 short), tighter heading/elapsed gaps;
  a top spacer (_balance_result) centres the result when it fits the view
  and stays 0 when it scrolls. GTK (native scrolled list), curses and the
  web preview have no fixed-height hero: unchanged. docs/screens.md.
- FILES: src/beamo_wipe/ui/tk_wizard.py, docs/screens.md,
  tests/test_result_balance_172.py (new, 7).
- TESTS / CHECKS: new 7/7 pass, 7/7 fail on 2e5c3e7 (one by one); ruff,
  mypy --platform linux clean; related Tk result tests one by one:
  test_result_card_171 3/3, test_report_panel_135 24/24,
  test_report_notice_170 9/9, test_ui_rework 6/6; test_tk_runtime "done"
  83 cases, 69 fail — every one already failing on #175 (recorded
  after_failed.txt: Windows tmp PermissionError, Windows erase start,
  older Done expectations), none new.
- SCREENS: work172-scratch-20261105/{before,after-shots172} (4 outcomes ×
  800x600 std/large/extra, 1280x820 std/extra, 1920x1080) and
  {before-preview,after-shots172p}; 800x600 first view now reaches the
  third What next step.
- NOT VERIFIED: displays taller than 1080 (Windows screen limit here),
  Linux 72 DPI, hosted ci.yml.

## BW-173-ALIGN — Footer link row and key-hint row share one left edge (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `fix/footer-align-173` (stacked on
  `fix/result-balance-172` @ 1a1ef13; commit 9c3e7ba), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-173-20261105`. Backlog #173
  (UI review item 47). Ref #174, #175.
- BASELINE (work173-scratch-20261105/before/metrics.txt): link text vs hint
  start offset -11 px (text hint) / -14 px (hint starting with a key-cap)
  on Owner, Pick, Method at 800x600 and 1280x820, every text size; web
  preview about 16 px.
- WHAT CHANGED: _Button.text_inset() (pill inset 3 + padding); _text_start()
  (a hint's first glyph or key-cap); _footer_shell packs the hint and the
  Done note with that indent (wraplength reduced to match). Web preview
  .fhint padding-left 17 px. GTK/curses: no pixel layout to align.
- AFTER (work173-scratch-20261105/after/metrics.txt): offset +1 px (Tk
  bbox rounding) in all 18 combinations.
- FILES: src/beamo_wipe/ui/tk_wizard.py, src/beamo_wipe/gallery.py,
  tests/test_footer_align_173.py (new, 14).
- TESTS / CHECKS: new 14/14 pass, 14/14 fail on 1a1ef13 (one by one); ruff,
  mypy --platform linux clean; related Tk one by one:
  test_separate_footer_actions 10/10, test_modern_layout footer 1/1,
  test_help_menu_175 tk 20/20, test_report_panel_135 footer 9/9,
  test_ui_rework 6/6.
- NOT VERIFIED: Linux 72 DPI fonts (offset is font-independent: padding
  only), web preview screenshot after (CSS checked by test), hosted ci.yml.

## BW-174-SHORTCUTS — Footer key hints collapse into one Keyboard shortcuts item (IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/shortcuts-collapse-174`
  (stacked on `fix/footer-align-173` @ 01cb4e6; commit dbf3574), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-174-20261105`. Backlog #174
  (UI review item 48). Ref #173, #175, #142.
- DECISION: collapse (not "hints after the first key press"): one footer
  height (no row appearing under the pointer), two rows on every screen;
  keys one step away (visible, Tab-reachable item; F10 → Help & settings →
  Keyboard shortcuts); GTK/Orca keeps the keys in its popover; curses keeps
  its key lines (keys are its only input). Trade-off: Review's "Tab to Erase
  now, then Enter after the countdown" is now on the shortcuts page only;
  Enter on Review still presses the focused Back by default (#165).
- BEFORE/AFTER (work174-scratch-20261105/{before,after}/metrics.txt):
  footer height 122→97 (800x600), 136→107 (800x600 extra), 142→113
  (1280x820), 148→119 (1280x820 large) on Owner/Pick/Confirm/Method/Review/
  Done; Working 114→89; Done 800x600 extra 136→107 (note moved into the
  action row). Shortcuts page shots: after/shortcuts-*.png.
- WHAT CHANGED: tk_wizard _footer_shell (no hint row; Keyboard shortcuts
  item; Done note in the action row when the tools line is full),
  _help_footer (same item), _open_shortcuts, shortcuts page (sentence per
  line, key-caps via _hint_bar, Close when opened directly, Esc closes,
  focus back to the item); gallery (hidden .fhint, #shortcuts-button,
  openShortcuts/closeHelp focus); docs/screens.md.
- FILES: src/beamo_wipe/ui/tk_wizard.py, src/beamo_wipe/gallery.py,
  docs/screens.md, tests/test_shortcuts_collapse_174.py (new, 25), and
  updated (hint now read on the shortcuts page): tests/test_key_hints_153.py,
  test_keyboard_layout.py, test_result_hints_169.py,
  test_separate_footer_actions.py, test_footer_align_173.py.
- TESTS / CHECKS: new 24/24 + 1 skip (known Windows Tk Review 800x600
  Extra hang) pass; on 01cb4e6 24 fail. 11 hint-related files vs #173:
  only the intended hint-row expectations changed (updated, then pass one
  by one); test_ui_system gallery selectors fails on both (pre-existing
  #144). ruff, mypy --platform linux clean.
- NOT VERIFIED: web preview screenshots (logic by node test, CSS by test),
  Linux 72 DPI, hosted ci.yml.

## BW-176-SELECTED — One selected style across controls (IMPLEMENTED LOCALLY; HOSTED GATE, GTK RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/selected-style-176` (stacked
  on `feat/shortcuts-collapse-174` @ 76c8eff; commit a2461f9), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-176-20261105`. Backlog #176
  (UI review item 50). Ref #179 (high contrast can swap the token).
- BASELINE (work176-scratch-20261105/before): radio dot + edge on cards,
  filled navy pill in the size switch, edge-only language chips; web
  preview language shown as "> English" text.
- WHAT CHANGED: Tk token SELECTED_FILL/EDGE/EDGE_W/INK; _draw_selected_mark
  (brand circle + white check), _icon_radio uses it; layout/disk/method
  cards and language chips use the token (chips gain the mark); size switch
  selected segment = "selected" _Button variant (2 px edge, tint, mark).
  GTK: CSS class selected-choice on the selected language, text size and
  layout buttons (names keep "(selected)"). Web: .sel .radio check,
  .choice/.tick chips, size switch "btn choice sel" with aria-pressed.
  docs/screens.md row.
- FILES: src/beamo_wipe/ui/{tk_wizard,accessible_wizard}.py,
  src/beamo_wipe/gallery.py, docs/screens.md,
  tests/test_selected_style_176.py (new, 6), tests/test_modern_polish_20261101.py
  (size switch expects the "selected" variant).
- TESTS / CHECKS: new 6/6 pass, 6/6 fail on 76c8eff; contrast: selected
  ink 7:1+ on tint, edge 3:1+ on surface/bg/track, white check 4.5:1+;
  10 related files vs #174: no new failures (test_ui_system gallery
  selectors pre-existing on both). ruff, mypy --platform linux clean.
- SCREENS: work176-scratch-20261105/{before,after} (keyboard, pick, method
  at 800x600 std and 1280x820 large) and {before,after}/web.
- NOT VERIFIED: GTK CSS rendering (no GTK here), Linux 72 DPI, hosted ci.yml.

## BW-177-SERIAL — Regular-weight serials, highlights bold (IMPLEMENTED LOCALLY; TK LETTER SPACING GAP; HOSTED GATE, GTK RUNTIME, LINUX 72 DPI, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/serial-type-177` (stacked on
  `feat/selected-style-176` @ 8a7dd36; commit acd2517), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-177-20261105`. Backlog #177
  (UI review item 51). Ref #129, #148, #152.
- FONT: the live image ships fonts-dejavu-core; _mono_family picks DejaVu
  Sans Mono first. Rendered DejaVu Sans Mono 2.37.3 (jsDelivr npm
  dejavu-fonts-ttf, sha256 b4a6c3e4…c582 regular) with Pillow:
  dotted 0 vs O, 1 with flag and foot, l with tail, I with serifs; regular
  and bold have the same advance (work177-scratch-20261105/zoom.png,
  glyphs.png). No font change needed.
- WHAT CHANGED: Tk _meta_line serial font_mono_bold → font_mono (marked
  _beamo_serial); #129 token overlay and #152 difference marks stay
  font_mono_bold. GTK identity: SERIAL_SPAN (monospace, weight normal,
  letter_spacing 768 = 0.75 pt) around the identifier for every identity
  label, #129 token span (bold, double underline) inside it; label text
  unchanged for Orca. Web: .mono.ser weight 400, letter-spacing .06em.
- GAP (requirement "slight letter spacing"): Tk fonts have no tracking.
  Thin/hair spaces take a full cell in a monospace font and break the
  #129/#152 character-for-character overlays. Proper Tk spacing needs a
  per-character canvas renderer for identifiers including both overlays —
  proposed follow-up, not done here (confirmation display is safety-adjacent).
- FILES: src/beamo_wipe/ui/{tk_wizard,accessible_wizard}.py,
  src/beamo_wipe/gallery.py, tests/test_serial_type_177.py (new, 6).
- TESTS / CHECKS: new 6/6 pass; on 8a7dd36 5 fail (the font-order guard
  passes on both). Related (#129 card token, canvas layout, Confirm
  spacing 157, result card 171, ui_rework, #148/#152) vs #176: no new
  failures. ruff, mypy --platform linux clean.
- SCREENS: work177-scratch-20261105/{before,after} (pick, confirm, method;
  800x600 std, 1280x820 extra); no clipping (test at both sizes).
- NOT VERIFIED: GTK markup rendering (no GTK here), Linux 72 DPI hinting of
  the dotted zero at 14 px, hosted ci.yml.

## BW-178-DISABLED — Readable disabled buttons with reasons (IMPLEMENTED LOCALLY; HOSTED GATE, GTK RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/disabled-buttons-178` (stacked
  on `feat/serial-type-177` @ 5ff66a2; commit 17afdf8), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-178-20261105`. Backlog #178 (UI
  review item 52). Ref #143, #179.
- BASELINE (work178-scratch-20261105/before/metrics.txt): disabled primary
  = DISABLED_BG #E8ECF1 / DISABLED_FG #6E7989, no outline — label 3.72:1,
  pill vs white footer 1.19:1. Reasons beside the button: Owner only
  (#143); Pick none; Confirm and Review only in the body.
- WHAT CHANGED: tokens DISABLED_FILL #F0F5FA, DISABLED_EDGE #6A84A1 (dashed
  4/3), DISABLED_INK #4A6684 in _Button for disabled primary/danger/
  secondary (ghost/quiet/segment unchanged: 4.4:1 on white); _primary_btn
  reason= (shown only while disabled; _set_primary_enabled keeps it in
  step): Owner (OWNER_CONTINUE_REASON, same text), Pick
  PICK_CONTINUE_REASON, Confirm CONFIRM_CONTINUE_REASON, Review
  REVIEW_ERASE_REASON, Diagnostic busy DISABLED_BUSY. GTK button:disabled
  CSS; web button.btn:disabled. FR/DE/ES/IT drafts. Other disabled controls
  already carry reasons (Done note, report Save/Retry, Working finish
  toggle, Help & settings items).
- CONTRAST (measured): label 5.43:1 on fill; edge 3.87:1 on white.
- FILES: src/beamo_wipe/{copy,gallery}.py, locales/{fr,de,es,it}.py,
  ui/{tk_wizard,accessible_wizard}.py, tests/test_disabled_buttons_178.py (new, 14).
- TESTS / CHECKS: new 14/14 pass, 14/14 fail on 5ff66a2 (one by one);
  related (#143, #157, #162, #163, #165, ui_system, design_runtime,
  modern_*) vs #177: no new failures except test_confirm_spacing_157
  roomy [size1], which fails identically on #177 — bisected to #174, fixed
  below. ruff, mypy --platform linux clean.
- SCREENS: work178-scratch-20261105/{before,after2} (owner, pick, confirm,
  review; 800x600 std, 1280x820 large).
- NOT VERIFIED: GTK CSS rendering, Linux 72 DPI dash rendering, hosted
  ci.yml, native review of the drafts.

## BW-174B — Confirm help moved the status line by 1 px (REGRESSION FROM #174; FIXED LOCALLY)

- 2026-11-05, Claude (Opus 5.5). Same branch, commit a7b0188.
  test_confirm_spacing_157 roomy [1280x720] failed from #174 @ 76c8eff on
  (passes on #173 @ 01cb4e6): the taller body flipped the centring spacer
  by 1 px when the wrong-entry help appeared. The #174 comparison had not
  included test_confirm_spacing_157. Fix in _balance_confirm: the status
  pill's measured one-line height (not an estimated linespace per extra
  line), and the Change button's height from the font (BW-155B builds the
  button only while the help shows). test_confirm_spacing_157 15/15,
  test_layout_hint_build_155b 3/3, test_confirm_layout_hint_155 Tk 5/5.

## BW-179-CONTRAST — High-contrast theme on every screen (IMPLEMENTED LOCALLY; OWNER DECIDED 2026-11-07: BOOT ENTRY UNCHANGED; HOSTED GATE, GTK/ORCA RUNTIME, LINUX 72 DPI, NATIVE REVIEW, MERGE PENDING)

- 2026-11-05, Claude (Opus 5.5). Branch `feat/high-contrast-179` (stacked
  on `feat/disabled-buttons-178` @ e60c7fa; commit dfd8786), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-179-20261105`. Backlog #179 (UI
  review item 53). Enables the #175 Help & settings item.
- BASELINE: no theme; the Help & settings High contrast item was greyed
  ("not in this version"). Screens: work179-scratch-20261105/std178
  (setup screen before), work175/work178 scratch for the other screens.
- WHAT CHANGED (colours only; no wizard step, guard, token, countdown,
  method, argv or discovery change):
  - Model: `Wizard.high_contrast` (start from BEAMO_WIPE_HIGH_CONTRAST=1),
    `set_high_contrast(bool)`, `toggle_high_contrast()`; app.py carries it
    into the next session (Erase another disk). help_menu: the item is
    enabled, labelled "High contrast: on/off", and keeps the menu open.
  - Tk: `_HIGH_CONTRAST_PALETTE` / `apply_palette(high)` swaps every colour
    token (white page, black ink and edges, PRIMARY #002A54, DANGER
    #8A0000, OK #0A4A22, SELECTED edge 3 px black, yellow preview stripe);
    `_sync_palette` recolours the persistent chrome on each draw; colour
    parameter defaults resolve at call time (found by AST scan); 3 px
    black focus ring. Setup screen: "Contrast" segmented choice
    (Standard contrast / High contrast) after Text size.
  - GTK/Orca: switches `gtk-theme-name` to HighContrast (restores the
    starting theme when off) plus a thick-focus CSS block; starts on when
    the desktop theme already is a contrast theme; setup-screen buttons.
    Also fixes a #178 bug: an older `button:disabled` rule later in the CSS
    overrode the #178 disabled colours; removed.
  - Curses: bold white on black (init_pair + bkgd), F4 on the first
    screen. Plain console unchanged (terminal colours).
  - Web preview: `.shell.hc` variables, 4 px focus outline, menu item and
    setup-screen choice.
  - Copy: MENU_HIGH_CONTRAST_ON/OFF, CONTRAST_TITLE, CONTRAST_STANDARD
    ("Standard contrast" — not "Standard", which is a text size),
    CONTRAST_HIGH, CONTRAST_LEAD, CON_CONTRAST_KEY; FR/DE/ES/IT drafts.
  - docs/screens.md: High contrast row; Help & settings row updated.
- CONTRAST (asserted in test_palette_contrast): every text/background pair
  7:1 or more; white on filled buttons 7:1 or more; edges and focus 3:1 or
  more; selected edge 3 px. Selection keeps the drawn check (not colour
  alone).
- FILES: src/beamo_wipe/{app,copy,gallery,help_menu,wizard}.py,
  locales/{fr,de,es,it}.py, ui/{tk_wizard,accessible_wizard,console_wizard}.py,
  docs/screens.md, tests/test_high_contrast_179.py (new, 26),
  tests/test_help_menu_175.py, tests/test_selected_style_176.py (GTK
  selected-choice count 3 → 4: contrast uses the #176 token).
- TESTS / CHECKS: new 26/26 pass; on e60c7fa all fail or error (50
  FAILED/ERROR lines). Related comparison (19 files: ui_system,
  design_runtime, modern_*, canvas_layout, card_token_129,
  confirm_spacing_157, console_parity, help_menu_175, keyboard_layout,
  language_first_131, result_card_171, review_enter_focus_165,
  selected_style_176, setup_order_139, shortcuts_collapse_174, ui_rework,
  disabled_buttons_178) vs #178: no new failures (run_179c vs run_178; two new tmp_path setup ERRORs in test_keyboard_layout came from a concurrent pytest pruning the shared Windows temp folder and pass when rerun alone). The first run found 5 new
  failures, all from the contrast choice reusing the label "Standard"
  (size-button counts 4 ≠ 3); fixed by the "Standard contrast" label and a
  regression assertion that contrast and size labels never share a name.
  ruff, mypy --platform linux clean.
- SCREENS: work179-scratch-20261105/high (every screen + menu, high,
  800x600 standard and 1280x820 large), high2 / std179 / std178 (setup
  screen after the label fix; before), web3 (web preview high contrast).
- OWNER DECISION: the accessible boot entry does not turn high contrast
  on. It needs a live-image (boot parameter / environment) change;
  BEAMO_WIPE_HIGH_CONTRAST=1 is ready. Not done without approval.
- NOT VERIFIED: GTK HighContrast theme rendering and Orca on the live
  image, Linux 72 DPI, curses on a real VT, hosted ci.yml, native review
  of the FR/DE/ES/IT drafts.

## BW-180-GLOSSARY — One name for each thing, with a banned-synonym check (IMPLEMENTED LOCALLY; SAFETY-MODULE WORDING FOLLOW-UP; HOSTED GATE, NATIVE REVIEW, MERGE PENDING)

- 2026-11-06, Claude (Opus 5.5). Branch `feat/one-name-180` (stacked on
  `feat/high-contrast-179` @ 16e45f2; commit e339343), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-180-20261105`. Backlog #180.
- BASELINE (work180-scratch-20261105/lint_before.txt, scan1/scan2.txt):
  120 banned-synonym hits on English surfaces — boot/live/original/Beamo
  boot USB for the Beamo USB, wipe for erase, PC/machine for computer,
  drive for disk, refresh, second USB, "turn the PC off", offline
  helper/page; translations split "clé USB de démarrage" vs "clé USB Beamo"
  (and DE/ES/IT equivalents, 13 each).
- WHAT CHANGED: docs/glossary.md (Use / For / Not / Notes table plus "Not
  renamed"); tests/test_glossary_180.py parses it and checks copy.py
  constants, prose string constants in src/beamo_wipe (no docstrings; not
  locales/, safety.py, nwipe_runner.py), scripts/stage_live_assets.py,
  helper/index.html, desktop/web/{index.html,app.js}, desktop/*.go, and
  README.md / helper/README.md / docs/screen-reader.md (code stripped);
  ALLOWED exceptions each must still occur. Text edits across copy,
  inventory, recovery, identity, outcomes, progress, storage_limits (+ the
  mirrored docs/storage-and-controller-limits.md), diagnostic_report,
  support_export, wizard, app (CLI help), gallery comments, helper, launcher
  page/app.js/readiness.go, USB README, README, screen-reader.md; locales:
  the Beamo USB in every language (44 strings); translations.md row.
  "Do not turn the PC off" became "Keep the computer on" (the stale block
  must never say "shut down"; test_stale_progress).
- FILES: 27 source/doc files + docs/glossary.md, tests/test_glossary_180.py
  (new, 89 cases), 14 tests updated for the new wording.
- TESTS / CHECKS: new 89/89 pass; on 16e45f2 the file errors at collection
  (no glossary) and with the glossary copied in fails 6 (lists the old
  synonyms). Full suite per file (702 files, 600-900 s cap each) on both
  trees: after single-file reruns of every difference, no new failure on
  #180 (three Tk cases — compact_rows_149 selected-disk, last_chance
  quick_zero, report_panel_135 [found] — fail alone on both trees; the
  rest flipped both ways only under the parallel run). Not run: four
  files that hang/time out on Windows Tk on both trees
  (test_adaptive_layout, test_reflow_large_text,
  test_single_erase_warning_128, test_tk_runtime). Go 1.26.8 `go test
  ./...` ok before and after, go vet and gofmt clean; ruff, mypy
  --platform linux, node --check app.js clean.
- SCREENS: work180-scratch-20261105/{before,after} (Boot helper top,
  launcher page via headless Chrome).
- FOLLOW-UP (needs a safety: review): safety.py guard texts ("Boot USB
  appeared as a selectable disk…", "target disk"), nwipe_runner.py
  messages ("A wipe is already running.") and their translations keep the
  old words; listed under "Not renamed" in docs/glossary.md.
- NOT VERIFIED: native review of the FR/DE/ES/IT wording, hosted ci.yml,
  Linux 72 DPI, GTK runtime.

## BW-187-OWNERCARRY — Keep the ownership tick when erasing several disks in a row (OWNER APPROVED OPTION A; IMPLEMENTED LOCALLY; HOSTED GATE, LINUX 72 DPI, GTK/ORCA RUNTIME, FULL DRY-RUN ERASE ON LINUX, NATIVE REVIEW, MERGE PENDING)

- 2026-11-06, Claude (Opus 5.5). Branch `feat/owner-carryover-187` (stacked
  on `feat/one-name-180` @ 065a8dd; record only), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-187-20261106`. Backlog #187 (UI
  review item 61). Safety-sensitive: any change to owner_ok persistence is
  a gate change (`safety:` commit, focused tests, owner approval).
- BASELINE (code read on 065a8dd; screens
  work187-scratch-20261106/before: owner, pick, done at 800x600 standard
  and 1280x820 large):
  - Erase another disk (#103) ends the wizard with wants_new_session; the
    app loop (app._run_session) builds a brand-new Wizard, runner and
    discovery ("never reset live authority fields in place") and carries
    only language, keyboard layout, text size and high contrast.
    _request_new_session_locked clears owner_ok, the typed token, the
    authorization and the countdown. tests/test_erase_another.py pins this
    (not owner_ok, new SPLASH, fresh runner/discovery, stale callbacks
    cannot start the new runner).
  - Second disk today: Done → Erase another disk → (save-or-continue if no
    verified report) → Splash → Keyboard → Owner (tick) → Pick → Confirm
    (token) → Method → Review (5 s) → Erase now.
  - owner_ok is enforced twice: Owner screen (continue_owner) and
    safety.assert_ready_to_wipe ("Owner checkbox is required.").
  - The box reads "I own this computer and these disks, or I have written
    permission to erase them." — it covers the disks connected when ticked.
  - No list of earlier erases exists across sessions; each session has its
    own evidence/report (session_store.begin_new_session).
- PROPOSAL (options for the owner):
  - A (recommended): carry the confirmation inside one app run, bound to
    the disks it covered. On tick, record the identities (serial/WWN/size/
    model, not paths) of every listed disk. After Erase another disk the
    next session sets owner_ok only if its fresh discovery shows no
    erasable disk outside that set and every listed disk has a stable
    identity; otherwise the Owner screen appears unticked ("A disk was
    connected since you confirmed. Confirm again."). In memory only: a
    crash, kiosk restart, recovery or reboot drops it; never written to
    the session store or USB. The Owner screen is skipped; Pick shows
    "You confirmed that you own these disks or have written permission to
    erase them. Change" (Change = back to Owner, box cleared). Per-disk
    gates unchanged: fresh rediscovery, selection, exact token, 5-second
    review countdown, separate Erase now, pre-launch rediscovery and
    identity check, one nwipe, boot USB excluded; assert_ready_to_wipe
    unchanged.
  - B: same binding, but the Owner screen still appears with the box
    pre-ticked and the same sentence (saves the tick, keeps the screen).
  - C: no carry-over; only mark earlier erases (no gate change).
  - All options: Pick marks disks erased earlier in this app run ("Erased
    earlier — checked" / "overwritten with zeros, not checked" / "not
    finished"), still selectable (a failed erase may be retried); each
    erase keeps its own evidence and report; parity in Tk, GTK/Orca,
    curses, plain console and the web preview.
- OWNER QUESTIONS: (1) A, B or C? (2) keep the binding to the disks
  present when ticked (recommended) or carry over regardless? (3) any
  expiry (idle minutes or number of disks)? (4) may each evidence/report
  record whether ownership was confirmed on screen or carried over (adds
  one field)? (5) approve the wording above.
- PLAN AFTER APPROVAL: `safety:` commit; tests — carry-over only within
  one app run (fresh process starts unticked), a new or unidentifiable
  disk drops it, Change clears it, token/countdown/Erase now/rediscovery
  still required (assert_ready_to_wipe refuses without each), boot USB
  never listed or marked, one nwipe, evidence per erase separate, erased
  marks correct per outcome; update test_erase_another.py expectations;
  screenshots at 800x600 and 1280x820, every text size; GTK/curses parity.
- NEXT ACTION: superseded — see DECISION and IMPLEMENTED below.
- DECISION (2026-11-06, owner, via the session question): option A; a disk
  connected after the tick asks again (binding kept); each evidence/report
  records whether ownership was confirmed on screen or carried over. No
  expiry asked for (the confirmation lasts for the app run only).
- IMPLEMENTED: commit 0fc885b (`safety:`), on top of 9454c9b (BW-175B).
  - New src/beamo_wipe/owner_carry.py: disk_key (serial, WWN, size,
    model; None without serial and WWN or for the boot disk), capture /
    OwnerCarry.covers (no carry for unidentifiable or duplicate
    identities), erased marks (checked / unchecked / unconfirmed; nothing
    for proven-nothing-erased codes; latest erase of a disk wins).
  - wizard.py: owner_source ("on_screen" / "carried_over"),
    _clear_owner_locked at every reset (recovery, layout change, preview
    reset, Check disks again), continue_owner records what an on-screen
    tick covered, offer_owner_carry (Splash/Keyboard only, never ticks by
    itself), _apply_owner_carry_locked at the first accept_keyboard →
    Owner (skips to Pick only if it covers the fresh discovery; otherwise
    Owner unticked with OWNER_CARRY_NEW_DISK / OWNER_CARRY_UNSURE),
    take_handoff (only after Erase another disk; read once),
    change_ownership, owner_carried, erased_tag, disk_tags (encryption
    tags #154 + erased tag). Evidence inputs pass owner_confirmation.
  - app.py: _run_session carries (confirmation, erased list) in local
    variables only and offers them to the next fresh wizard.
  - evidence.py: optional authorization.owner_confirmation (closed set);
    privacy.py: sharing copy keeps only on_screen / carried_over (a test
    caught that a generic allowlist would pass forged text);
    result_summary.py: "Ownership" line when present.
  - UIs: Tk Pick row + Change link, Owner note, tags via disk_tags; GTK
    focusable line + Change button (accessible name includes the line),
    note, spoken tags; curses line, W key and footer hint, note, tags;
    plain console line + OWNER command, note, tags. Web preview unchanged.
  - Copy (EN + FR/DE/ES/IT drafts): OWNER_CARRY_*, CON_OWNER_CARRY_*,
    TAG_ERASED_* ("Earlier erase not confirmed" instead of the proposal's
    "not finished": it also covers a finished erase whose check failed),
    result_summary H_OWNERSHIP / OWNERSHIP_ON_SCREEN / OWNERSHIP_CARRIED.
  - docs/screens.md row, docs/screen-reader.md paragraph.
  - Tests: tests/test_owner_carry_187.py (new, 31): identity binding,
    one app run only, hand-off only via Erase another disk, new/unmatched
    disk asks again, blocked/empty discovery never ticks, Change, Check
    disks again and layout change drop it, every per-disk gate still
    required (no selection, wrong token, countdown) and
    assert_ready_to_wipe unchanged, erased marks per outcome (boot never
    marked, still selectable), evidence/report/sharing field, the wizard's
    own source reaches evidence, app loop: fresh wizard+runner each
    session and a new app run starts unticked, curses/plain/GTK parity,
    Tk Pick line/Change/tag at 800x600 and 1280x820, Tk Owner note, every
    language. Updated pins: test_encrypted_tag_154 (tags via disk_tags;
    regex excludes the _encryption_tags method name),
    test_high_contrast_179 (app loop text), curses stub in
    test_ui_console_save_prompt_pass9 (owner_carried).
- CHECKS: new 31/31 pass; on 065a8dd the file errors at import (no
  owner_carry). ruff, mypy --platform linux clean. Related comparison,
  202 files one by one, #187 vs #180: after single-file and single-case
  reruns no new failure caused by #187 (remaining differences flip both
  ways or fail identically on #180 alone; Windows tmp PermissionError
  tests identical). 57 further stub-wizard files: no error mentions the
  new attributes. Full dry-run erase (confirm_erase → Working) cannot run
  on this Windows host (known baseline), so the positive erase path is
  covered here only through gate refusals and the _finish evidence path.
- SCREENS: work187-scratch-20261106/before (owner, pick, done) and after
  (pick-carried and owner-new-disk at 800x600 standard, 1280x820 large
  and extra): no clipping.
- NOT VERIFIED: hosted ci.yml, Linux 72 DPI, GTK/Orca runtime, curses on
  a real VT, full dry-run and QEMU erase sequence of two disks, native
  review of the drafts. Do not merge before those pass.

## BW-175B — Tk _draw called the #175/#179 hooks unguarded (REGRESSION FROM #175/#179; FIXED LOCALLY)

- 2026-11-06, Claude (Opus 5.5). Branch `feat/owner-carryover-187`, commit
  9454c9b. Found while checking #187: test_qemu_diagnostic_markers and
  test_tk_review_visible_pass16_ui draw with a partial window; #175 added
  _help_focused_key / _help_footer / _sync_help_menu and #179
  _sync_palette calls in TkWizard._draw without the getattr guard the
  other optional hooks use: 29 failures vs 3 on a39794d (before #175).
  The #175–#180 comparisons missed it because both sides had it.
- FIX: guard the four calls; real windows unchanged. Those two files now
  match a39794d (3 environment failures), and all 12 files that draw
  with a partial window match a39794d exactly (69 = 69 lines).
- REMAINING: the same regression exists on the #175–#180 branches until
  they are rebased onto this fix or merged together with it.

## BW-INT-20261107 — Owner decisions and integration round (IN PROGRESS)

- 2026-11-07, Claude (Opus 5.5). Branch `integrate/ui-review-20261107`
  (from `feat/owner-carryover-187` @ 699825a, which contains every pushed
  task branch #127–#187), worktree
  `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-int-20261107`.
- OWNER DECISIONS (given in chat 2026-11-07, by AskUserQuestion):
  * #158: option B — one SSD limits line between the disk card and the
    method cards, full text under Show more; re-measure on top of #159.
  * #161: chip "Rarely needed" and the Show more text approved as written.
  * #167: keep relative times; never show clock times from the PC clock.
    Question closed; Wizard.wall_clock_trusted stays False.
  * #179: the speech boot entry does not turn high contrast on; it stays
    one choice away in Help & settings. Question closed.
  * #182: stay unsigned for now; revisit later. Nothing purchased or
    created. Not started; kept open in Notion as deferred.
  * #185: empty-state wording approved: heading "This PC's disk may be
    hidden by Intel VMD (RST)."; steps "1. Restart and open the BIOS/UEFI
    setup. 2. Find the storage setting (often called SATA mode, RST or
    VMD). Change it to AHCI, or turn VMD off. 3. Save, then start from the
    Beamo USB again."; warning "Windows may not start until you change
    this setting back. If BitLocker is on, Windows may ask for its
    recovery key." Shown only when detection is certain.
  * Hosted CI: after local and Linux checks are clean, dispatch ONE hosted
    `ci.yml` run on the combined branch and report; do NOT merge to main
    until the owner says so. No release or publish.
- NOTION: on 2026-11-07 the 49 built tasks (#127, #129, #130, #135–#157,
  #159–#180, #187) were set to Done in the Wipe To Do database at the
  owner's request, each with a comment naming its branch, commit and the
  checks still outstanding. The workspace automation "Project To Do
  Cleanup" archives Done tasks. This record stays the source of truth for
  what is still pending on each (hosted gate, merge, native review).
- LINUX: WSL works again (2026-11-07; 2.9 GB RAM, 2 CPUs, shared with a
  peer lab self-test). Full-suite runs of main 58c677f and 699825a started
  at low priority in /home/beamo-qual/bw-linux-20261107 (out/status.txt).
- 2026-11-08, Claude (Opus 5.5), takeover after the original thread wedged
  (its turns died before the provider started; C: had filled to 0.5 GB):
  * LINUX (verified, not assumed): both runs FINISHED. main 58c677f:
    320 failed / 11109 passed / 477 skipped (1:14:28). Combined 699825a:
    588 failed / 14185 passed / 490 skipped / 26 errors (2:23:01). 295
    failure ids are new versus main (AssertionError 292 vs 10; no ENOSPC,
    OOM, segfault or display loss). Largest groups: test_tk_runtime 83,
    test_sound_dialog_state_pass12 48, test_accessible_fit_20261027 32,
    test_accessible_runtime 28, console stop-hold/key-origin errors 22.
    Isolated rerun of those 295 ids started 2026-11-08T21:46:59Z
    (out/rerun.log) to separate regressions from order/load effects.
  * HELPERS: all six helper agents of 2026-11-07 were dead (cancelled at
    the session restart); none had committed. Their uncommitted work was
    intact in beamo-wipe-{158,177g,180f,184,185,186}-20261107. #183 had
    not started. The lead scratchpad with the task texts was deleted in
    the disk cleanup; texts were recovered verbatim from the subagent
    transcripts to C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\
    (with RESUME.md). All six restarted 2026-11-08 ~21:45Z as delegated
    tasks to finish from the existing worktrees.
  * LINUX TRIAGE (2026-11-08): the isolated rerun reproduced 294 of the 295
    new ids (268 failed, 26 errors, 27 passed; 1 was order-dependent), so
    they are deterministic. Likely cause: the task branches were tested
    on native Windows, where test_tk_runtime, test_adaptive_layout, the
    GTK runtime and termios console tests are skipped, so pins drifted
    across the stack. Logs copied to
    C:\Users\USERNAME\dev\BeamoTech\linux-triage-20261108\ (BRIEF.md,
    rerun.log, rerun.ids, main.log, top.log). Three delegated triage
    branches started: fix/linux-tk-20261108, fix/linux-console-20261108,
    fix/linux-gtkweb-20261108 (WSL runs serialised by
    /home/beamo-qual/triage-wsl.lock).
  * MERGED into integrate/ui-review-20261107 locally: #180F
    safety/guard-wording-180f @ 921b39e (merge f641541; not yet pushed).

## BW-180F-GUARD-WORDING — Beamo USB wording in the shown boot-guard messages (DONE LOCALLY, safety: commit; MERGED INTO INTEGRATION; LINUX 72 DPI, NATIVE REVIEW, HOSTED GATE, MAIN MERGE PENDING)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch `safety/guard-wording-180f`
  @ 921b39e (pushed), base 84efc57; merged into
  `integrate/ui-review-20261107` as f641541.
- WHAT CHANGED: safety.BOOT_APPEARED_SELECTABLE/ALIAS (shown as the blocked
  screen body) say "The Beamo USB ..." in EN plus FR/DE/ES/IT drafts.
  Reword only; guards, raise sites and constant comparisons unchanged.
  tests/test_glossary_180.py now lints safety.py and nwipe_runner.py with
  per-text ALLOWED reasons (nwipe's own "not wiping it" output; evidence
  failure_reason "nwipe exited without wiping"; never-shown SafetyError
  texts mapped to PREFLIGHT_BLOCKED / STARTUP_UNCONFIRMED /
  EVIDENCE_INVALID). docs/glossary.md and docs/translations.md updated.
- TESTS: +6. New file on base: 10 failed; on branch: 95 passed.
- CHECKS (Windows native): ruff clean; mypy same as base; 12 focused
  files 965 passed / 1 skipped / 29 failed with identical failure ids on
  base.
- NOT VERIFIED: Linux 72 DPI full suite; PICK_BLOCKED screenshots; native
  review of the 8 locale strings.
- OWNER QUESTION (optional): "nwipe exited without wiping" is kept because
  it is persisted evidence text; renaming it needs its own decision.

## BW-186 — SSD firmware erase decision record (PROPOSAL READY; OWNER DECISION PENDING; MERGED INTO INTEGRATION)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch
  `docs/ssd-erase-decision-186` @ 6d73615 (pushed), base 84efc57; merged
  into `integrate/ui-review-20261107` as 249d1eb.
- WHAT CHANGED: new docs/decisions/ssd-firmware-erase.md (options, risks,
  verification limits, draft outcome copy, exact claims.md lines affected,
  safety gates, test matrix, effort, staged rollout, 8 owner decisions in
  §12); one link line in docs/compatibility-matrix.md §14. No code, claims
  or product copy changed.
- RECOMMENDATION: keep today's nwipe overwrite (Option A). Only with owner
  approval, stage NVMe Sanitize on internal NVMe disks before the normal
  overwrite; never ATA Security Erase; refuse behind USB bridges/RAID/VMD.
  Needs a physical lab (blocked on this remote-only host); estimate 8–12
  engineer-weeks plus the lab.
- CHECKS: 11 focused docs/claims files on a full copy: base 231 passed /
  11 skipped / 0 failed; with the change identical.
- NOT VERIFIED: no hardware; IEEE 2883, ACS-3, NVM Command Set and TCG Opal
  not read; frozen/Sanitize prevalence, QEMU sanitize, VMD behaviour,
  nvme-cli licence and Format timeout unverified; effort is an estimate.
- NEXT ACTION: owner answers §12. Any implementation first needs AGENTS.md
  and docs/claims.md rule changes, a safety: commit and a physical lab.
- CLEANUP: work186-scratch-20261107\base84 (319 MB) can be deleted after
  integration.

## BW-185 — Intel VMD/RST hint on the empty disk list (IMPLEMENTED, safety: commit; MERGED INTO INTEGRATION; GTK RUNTIME, SYSFS-TREE TESTS, LINUX 72 DPI, REAL HARDWARE, NATIVE REVIEW, OWNER WORDING OK PENDING)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch `feat/vmd-rst-empty-185`
  @ 092353d (pushed), base 84efc57; merged into
  `integrate/ui-review-20261107` as 7e781f0 (lead reviewed the wizard/app
  hook: display only, probed only when nothing is selectable, cached per
  discovery, any error keeps the generic text).
- WHAT CHANGED: new src/beamo_wipe/hidden_storage.py (read-only sysfs PCI
  reader + lspci parser + fail-closed classifier; Intel IDs from kernel
  vmd.c vmd_ids[] v6.12+mainline and ahci.c Intel entries in RAID class
  0x0104). Wizard.empty_storage_hint; recovery_for_empty(hint) shows the
  owner-approved text only for vmd/rst. Tk, GTK, curses, plain console,
  web preview (scenario "hidden"), ./preview --scenario hidden. FR/DE/ES/IT
  drafts. Docs: storage-and-controller-limits §6a, screens.md, runbook §4.c.
- WORDING: "This PC's disk" became "This computer's disk" because the
  glossary bans "PC" (enforced by tests/test_glossary_180.py). Owner to
  confirm.
- TESTS: +59 (test_hidden_storage_185.py 52, _tk 3, _gtk 2 needing gi);
  fixtures tests/fixtures/pci_185/. Fail before, pass after on Windows.
- CHECKS (Windows): ruff, mypy pass; 51 focused files: failure ids
  identical to base (88 env failures).
- SCREENS: C:\Users\USERNAME\dev\BeamoTech\work185-scratch-20261107\shots\.
- NOT VERIFIED: GTK runtime, real sysfs-tree tests, Linux 72 DPI, real
  VMD/RST hardware or ISO boot (the live image has no lspci; sysfs only).
- OWNER QUESTIONS: approve "computer's"; show the hint when vmd is bound
  but no NVMe controller is visible (it shows now, worded "may be hidden")?

## BW-LINUX-GTKWEB-20261108 — GTK/web-preview share of the Linux 72 DPI regressions (PARTIAL; MERGED INTO INTEGRATION; FOLLOW-UP NEEDED)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch fix/linux-gtkweb-20261108
  @ fb4851c (pushed), from f641541; merged into integrate as the merge after
  7e781f0 (lead reviewed the product fix and the safety: test rewrite).
- ENV ROOT CAUSE: the WSL route kept XDG_RUNTIME_DIR=/mnt/wslg/runtime-dir,
  so GDK used WSLg Wayland (852x689). A private XDG_RUNTIME_DIR (as
  scripts/ci-hosted.sh) gives X11 / Sans 10 / 800x600; main's
  test_accessible_runtime goes from 165 failures to 1.
- FIXED: #175 regression (GTK Help & settings label did not wrap; window
  941 px at Extra large DE) + test over 5 languages × 3 screens; stale tests
  for #147/#154/#187 spoken names, #144/#175 fakes, #149/#155/#163/#175/#179
  web harnesses; safety: #165 GTK Enter test rewritten (it failed at its own
  commit 1603a08; the new one is stricter, test-only).
- CHECKS: 4 GTK files 71/71 in WSL with the CI env; 8 web files 62/62 on
  native Windows only (not WSL); ruff clean; mypy not run.
- OPEN: 9 test_accessible_runtime failures newly exposed by the correct env
  (canonical_announcement[verified]/[unverified] — outcome text, check
  carefully; report_help_intent_refresh_and_scroll ×2; evidence_failure_retry;
  progress_has_shared_text…; stale_progress…;
  done_announcement_is_first_heading; confirm_names[ABCD12-3]). Web files
  not yet run in WSL. test_ui_fit confirm-preview ×5 handed to the Tk agent.
- INCIDENT 2026-11-08: ~10 full-tree extractions (~322 MB each) grew the
  WSL vhdx and filled C: to 21 MB; WSL ext4 went read-only. WSL was NOT
  stopped. Lead freed space: removed 43 clean, pushed old task worktrees
  (#137–#180 except #143 dirty and #158-20261105 unpushed) and 2.4 GB of
  re-creatable base/fb source copies + a Go cache in work134–147/180
  scratch (screenshots and logs kept); deleted the 2.9 GB gtkweb WSL dir
  and old main/top trees inside WSL. C: back to 3.6 GB; WSL alive again.
  The vhdx itself was not compacted (needs wsl --shutdown — not done).

## BW-158-LIMITSLINE-B — One-line limits under the selected disk (IMPLEMENTED @ f72aec0; OWNER CHOSE FIX (b) 2026-11-08; REWORK IN PROGRESS; NOT MERGED)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch feat/limits-line-158b
  @ f72aec0 (pushed), base 84efc57, worktree beamo-wipe-158-20261107.
- Built option B in Tk, GTK, curses/plain console and web preview: one line
  per disk type (SSD/NVMe "On SSDs, overwriting may not reach every hidden
  area."; HDD/unknown reuse their notice's opening), full notice under Show
  more, Storage limits (L) unchanged. +37 tests (36 fail on base).
- CONFLICT: at 800x600 Extra the line wraps and pushes the #161 "Rarely
  needed" chip 21 px below the fold (test_rarely_needed_161 fails). Quick
  zero at 800x600 standard was 46–51 px short; now 93–98 px (title hidden).
- OWNER DECISION 2026-11-08 (AskUserQuestion): option (b) — show the
  Storage limits (L) button only after Show more is opened; L key works in
  every state; keep the #161 test unchanged. Sent back to the #158 helper.
- NEXT ACTION: helper reports; lead reviews and merges into integration.

## BW-LINUX-CONSOLE-20261108 — console/curses share of the Linux 72 DPI regressions (DONE; MERGED INTO INTEGRATION as a9c684e)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch fix/linux-console-20261108
  @ cd6554c (pushed), base f641541.
- REGRESSION fixed (29e103c): the curses Done page at 80x24 had lost the
  support link for failed results and, after a report save, "You can remove
  the report USB now." from page 1 (rows added by #134/#135/#171/#175). New
  tests/test_console_done_first_page_20261108.py (12).
- STALE tests updated (cd6554c): stop-hold/key-origin fixtures (the #133
  sound check reached the forbidden read_cmdline on Linux; stop/consent
  assertions were already passing), console_pick monotonic (#132),
  export_stages console (#135 panel), journey 80x24 header (#144 badge),
  German Working wrap (#132).
- "Not confirmed — the result is unknown" on the USB fixtures is CORRECT
  (exit-1 failed erase, indeterminate on main too; all 11 result codes equal).
- CHECKS: WSL 72 DPI: 8 area files + new test 179 passed; neighbours pass.
- OWNER NOTES: at 80 columns the power badge wins over the step name in the
  header (per #144); saved panel repeats the removal line on purpose; dead
  code copy.EXPORT_STAGES / export_stage_lines / report_aftercare.

## BW-LINUX-GTK2-20261108 — GTK runtime tests follow #132–#177 (DONE; MERGED as 4b8a6e9)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch fix/linux-gtk2-20261108
  @ cbb50ce (pushed), base 623d4f5. Test-only.
- GTK announces the CORRECT outcome: canonical_announcement verified /
  unverified failed only because #134 (owner-approved) made the plain
  headline the heading; the no-evidence fixture is correctly unconfirmed.
  Other 7 failures stale for #135/#145/#167/#175/#177/#132.
- CHECKS: WSL 72 DPI, private XDG_RUNTIME_DIR: 13 GTK + web files 330
  passed / 0 failed / 0 skipped.
- WATCH: slow_sound_discovery (60 ms limit, also fails on main) and
  test_orca_announces_every_result are timing-sensitive under load.

## BW-184 — Detect the PC brand and show the right boot key (IMPLEMENTED; MERGED as 6955082; GO SUITE RE-RUN BY LEAD, LINUX 72 DPI, NATIVE REVIEW PENDING)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch feat/boot-key-brand-184
  @ 949218d (pushed), base 84efc57.
- desktop/bootkeys.json is the single key table (sources in
  docs/boot-keys.md); scripts/gen_boot_keys.py generates the helper (5
  languages), launcher and boot-card lists, with a drift test. Brand read
  without elevation (WMI / sysfs DMI), injected bounded reader. "Most
  <brand> computers: press <key> at power-on." + table under Show more.
  Reconciled HP "Esc, then F9", ASUS "Esc or F8".
- TESTS: Go bootkeys_test.go (11), tests/test_boot_keys_184.py (13).
- OWNER QUESTIONS: approve HP/ASUS wording; docs/runbook.md and
  docs/compatibility-matrix.md still say "HP F9/Esc" — update?
  FR/DE/ES/IT drafts need native review. Lenovo/MSI source pages 403.

## BW-183 — Restart to boot options in the Windows launcher (IMPLEMENTED; MERGED as 7926c45; VM ACCEPTANCE BLOCKED / NOT TESTED)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch
  feat/restart-boot-options-183 @ 6b2b119 (pushed), stacked on 949218d.
- Optional, confirmed restart on Win10+ UEFI x64 after the Beamo USB is
  identified: %WINDIR%\System32\shutdown.exe /r /o /t 0 (no /f, no
  elevation, no BootNext). Explains Choose an option > Use a device > USB.
  Saved-work tick; failure falls back to the #184 key. Lead verified: the
  real runner's first statement is advancedStartupGuard() (refuses under
  testing.Testing()); wired only in run(); AST test mutation-checked.
- TESTS: Go advanced_startup_test.go (9), tests/test_restart_boot_options_183.py (7).
- NOT TESTED: Windows 10/11 VM acceptance (real restart, WinRE screens, EFI
  USB Device naming, BitLocker, standard/admin, policy-denied shutdown
  right, cancelled restart) — needs an owner-authorized isolated guest; this
  host must never restart. Playwright not run locally.

## BW-177G-TRACKING — Tk letter spacing for serials (IMPLEMENTED, safety: commit; MERGED as b5ba1ee; LINUX 72 DPI PENDING)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch feat/serial-tracking-177g
  @ 0df1f27 (pushed), base 84efc57. Closes the BW-177-SERIAL gap.
- Each serial/hardware-ID character is its own canvas item (1 px gap
  Standard, 2 px Large/Extra); #129 token and #152 marks drawn on the same
  cells. Characters are read back after every draw and must equal the
  identifier, else the plain label shows with no marks. GTK/web/console
  unchanged. Spoken/console/evidence text unchanged.
- TESTS: tests/test_serial_tracking_177g.py (51; 49 fail on base).
- OWNER NOTE: a 55-character serial wraps one row sooner at Large/Extra.

- 2026-11-08 lead: 27ecb6a adds `# noqa: S105` to the nine #156 TOKEN_*
  UI strings in copy.py (ci-hosted.sh's S105 gate would fail otherwise).
  CI lint block re-run on Windows: ruff (src, tests, developer_tests,
  security sets), ruff format --check, mypy --platform linux (61 files),
  compileall: all pass.

## BW-LINUX-TK-20261108 — Tk share of the Linux 72 DPI regressions (DONE; MERGED as a5eb605)

- 2026-11-08, Claude (Opus 5.5, delegated). Branch fix/linux-tk-20261108
  @ 6da4fe9 (pushed), base f641541.
- STALE tests updated with the same safety meaning: #134 heading/What
  happened, #135 panel/QEMU marker, #136 guarded refresh (a second F5 or the
  F8 reader switch never accepts the dialog), #142, #144, #152, #157 reveal,
  #163, #164, #171, #174, #175. No owner-facing outcome was wrong; the
  "indeterminate" Done fixtures carry minimal evidence and fail closed.
- FAKES given later fields (power_badge, screen, high_contrast,
  take_handoff); pass6 fixture answers the #133 sound check (read_cmdline
  stays forbidden).
- REGRESSIONS fixed (6da4fe9, display only): footer tools drop "(F5)/(F8)"
  only when the line would wrap (#174 made 3 rows at 800x600 Extra on
  Linux); Working left actions use full width; Confirm always uses the
  scrolling body (#155 Change was squeezed to 16 px on large windows).
- ENVIRONMENT: sound_dialog_state_pass12 (48) = WSLg XDG_RUNTIME_DIR leak;
  120 pass with the fix.
- CHECKS (WSL 72 DPI): all Tk-area files pass; 14 neighbouring suites
  350 passed / 2 skipped.
- FLAKY: test_held_space_from_save_cannot_repeat_onto_shutdown (redraw
  racing focus_set; failed 1 of 3 runs and in the first combined run).
- OWNER QUESTIONS: (1) at 800x600 Extra the footer shows "Check disks
  again" / "Screen-reader view" without "(F5)/(F8)" (keys still on the
  Keyboard shortcuts page) — acceptable? (2) DE/FR/ES/IT footers at
  Large/Extra still need 3 rows (852–989 px vs 768) — accept, or move tools?

- 2026-11-08 lead: full Go suite on integration 27ecb6a (Windows): go vet
  clean, `go test ./...` ok (39.7 s); see below for linux/darwin vet.
  Linux/darwin amd64: go vet and test build ok.

- 2026-11-08 lead: #158 option (b) done — branch feat/limits-line-158b @
  6bc3322 (pushed), merged into integration (clean auto-merge). Storage
  limits (L) shows only when the line is opened (Tk + web); L works in both
  states; new shortcut line "L opens the storage limits." (Tk/GTK/web, 4
  locale drafts). test_rarely_needed_161 unchanged and passing. Quick zero
  at 800x600 standard: 46–51 px short before #158, 83–88 px now (title
  below the fold; cards not redesigned). Windows on the merged tree: ruff,
  S-set, mypy (61 files) clean; 7 new-feature test files pass. Linux 72 DPI
  on the merged tree still to run. Owner: native review of the new locale
  strings; sign-off on prominence vs docs/claims.md / Ref #18.

## BW-INT-20261107 — 2026-11-09 integration verification round (lead)

- Full Linux 72 DPI run on 7267153 (all merges except #158; private
  XDG_RUNTIME_DIR): 72 failed / 14878 passed / 478 skipped (1:18:22); 62
  of the 72 also fail on main (no-.git copy, receipts). 10 new, all
  integration interactions between separately merged branches:
  * console 80x24 Done (de/it verification_failed lost the Save a report
    heading; report-error step off page 1) after 29e103c put the help
    destination on page 1 -> 4a99b82 drops the duplicate footer read hint
    ("Up/Down, PgUp/PgDn: read aftercare.") only when the result pages
    (the pager's "More below. Use Up and Down." stays). 10 console files
    pass in WSL.
  * test_canvas_layout negative control and test_tk_runtime serial markers
    read #152 overlay labels that #177g replaced -> 0c33c90 updates both
    (checker still reports the forced clip; serial cannot clip now; bold
    cells read from _SerialFace).
  * test_laptop_power_ui Working: not a power redraw — the #133 Working
    finish-sound check bumps sound_revision once when it resolves (timing
    dependent) -> test waits for it before the no-redraw baseline. Passed
    twice in WSL.
  * test_orca_announces_every_result: intermittent Orca/AT-SPI timing,
    already flagged by both GTK passes; watched, not changed.
- 80088cb (with #158) run stopped by the lead at 44% (my own PID, rc=143)
  as superseded; up to 44% its failure count matched 7267153 exactly (63),
  i.e. #158 added none there. Final full run on 0c33c90 started 03:06Z.
- SATA release-ack risk (BW-129 run 41528619370): evidence shows the
  release was never emitted after DONE; QEMU's repeated key-ups did not
  help, so the guest kernel most likely saw the first release. Lead probe
  on 0c33c90: every result case at 800x600/1024x768/1280x800/1280x1024
  reaches Tk idle (12/12 idle callbacks, 0 redraws in 3 s), so the
  idle-starvation explanation does not reproduce on the current tree.
  Root cause UNPROVEN; the hosted run is the test.
- HOSTED PLAN (owner-approved single run): when the final Linux run is
  clean, fast-forward PR 94's branch fix/release-readiness-20261026 from
  9c16e13 to the verified integration HEAD; that pull_request event is the
  one ci.yml run (plus free CodeQL). No dispatch, no merge, no release.
- 2026-11-09 lead: full Linux 72 DPI run on 0c33c90 (with #158 and the
  integration fixes): 72 failed / 14929 passed / 478 skipped (1:51:15).
  All 10 earlier integration failures fixed (Orca timing test passed). 62
  failures also on main (environment). 10 new, all #158 on Linux 72 DPI:
  test_storage_limits_visible_and_keyboard_reachable ×6 (stale: full notice
  now under Show more); test_rarely_needed_161 [size1-extra-en] (chip 5 px
  under the footer on Linux; passed on Windows); GTK
  test_every_method_choice_is_above_the_footer_at_800x600 es nvme/sda, fr
  sda (last radio 17 px over the footer). Sent back to the #158 helper as
  branch fix/limits-line-158c (from 25e6d1d) with WSL access via the flock.
- #181 reading level (never assigned by the 2026-11-07 round) started
  2026-11-09 as feat/reading-level-181 from 25e6d1d (task text recovered
  to agent-tasks-20261108\181.txt; Notion body was truncated).
- NOTION batch update NOT done: the old Notion automation script was in
  the deleted Temp scratchpad; rebuilding desktop UI automation risks the
  wrong-field pastes seen on 2026-11-07. Pending: mark #158, #183, #184,
  #185, #186 Done + note (owner's "Done + note" rule), #181 when merged;
  #182 stays deferred; #116 blocked (physical).

## BW-181 — Bring long sentences down to an 8th-grade reading level (IMPLEMENTED; MERGED INTO INTEGRATION as 645d041; LINUX 72 DPI FULL RUN, NATIVE REVIEW PENDING)

- 2026-11-09, Claude (Opus 5.5, delegated). Branch feat/reading-level-181
  @ f289657 (pushed), base 25e6d1d.
- tests/test_reading_level_181.py: every sentence of lang.surface() +
  copy.py <=20 words, FK grade <9 from 10 words (dependency-free syllable
  counter; glossary/product/file names count as one word); ALLOWED with
  reasons (#128 erase warning, two persisted engine-check details,
  REPORT_OVERWRITE_LIMITS). 19 tests; 7 fail on base (33 sentences).
- Rewrites: report help, Advanced note, storage-limits notice and page,
  disk help, Check disks again dialogs, empty list, Diagnostic PREPARE,
  media/sound/power copy. Meanings, warnings and limits kept; no claims
  added. FR/DE/ES/IT drafts (two Italian words changed to pass the
  English-stopword check).
- Saved reports keep their wording (storage_limits.report_notice() /
  REPORT_OVERWRITE_LIMITS; goldens unchanged); screens use notice().
  Choice per Jack's 2026-11-09 rule "pick the Recommended option": keep the
  persisted report text unchanged (evidence/golden contract) — revisit only
  if the owner asks.
- CHECKS: ruff + CI security sets, mypy clean; WSL 72 DPI 39 files: only
  failures also on base 25e6d1d (the #158 items being fixed in
  fix/limits-line-158c, sound timing, Orca flake).
- NOT VERIFIED: native review; helper pages / screen-reader.md still
  paraphrase some old sentences.

## BW-LINUX-158C-20261109 — #158 fixes for Linux 72 DPI (DONE; MERGED INTO INTEGRATION)

- 2026-11-09, Claude (Opus 5.5, delegated). Branch fix/limits-line-158c
  @ 87ef77d (pushed), base 25e6d1d.
- GTK Storage limits (L) moved from the footer into the "Show more:
  Limits" expander (option (b) parity with Tk/web; the FR/ES footer label
  wrapped into a second footer row). Tk Method trims its own gaps by 6 px
  (_title_block(bottom=) used only by Method); cards unchanged; the #161
  test is unchanged and passes. test_storage_limits_visible_and_keyboard_
  reachable rewritten to the one-line design with equal strength. New GTK
  tests: 5 languages × SSD/HDD/unknown fit; L and the button open limits.
- CHECKS (WSL 72 DPI): before 10 failed / 19 passed; after 232 + 6 passed;
  accessible_runtime + ui_fit 458 passed / 1 failed (slow_sound_discovery,
  also on main).
- Placement treated as covered by the owner's option (b). FOLLOW-UP
  (pre-existing, not changed): collapsed GTK expander content stays
  Tab-reachable at 1 px height (all expanders #141/#146/#160/#161/#158).

## BW-INT-20261107 — final local gate before the hosted run (2026-11-09, lead)

- Full Linux 72 DPI run on e1f9634 (all merges incl. #181 and #158c;
  private XDG_RUNTIME_DIR; /home/beamo-qual/bw-linux-20261107/out/
  int-e1f9634.log): 64 failed / 14973 passed / 478 skipped (0:54:59).
  62 failures identical to main 58c677f (CI-evidence/receipt/release-
  manifest tests that need .git and CI files in an archive copy;
  slow_sound_discovery). 2 not on main, both intermittent test races:
  test_laptop_power_ui[size3-working] (settle loop watched the wrong
  attribute) and test_held_space_from_save_cannot_repeat_onto_shutdown
  (late Done redraw). ff0e33d stabilises both (test-only); in WSL: 3
  consecutive passes, then all of test_tk_runtime.py +
  test_laptop_power_ui.py pass in one run.
- Windows: ruff (src, tests, developer_tests, CI security sets), ruff
  format check, mypy --platform linux (61 files), compileall: clean. Go:
  vet + `go test ./...` ok on Windows; linux/darwin vet + test build ok.
- NEXT: push integrate/ui-review-20261107; fast-forward PR 94's branch
  fix/release-readiness-20261026 from 9c16e13 to this head (the single
  owner-approved hosted ci.yml run via pull_request); update the PR body;
  read every review comment and fix valid points.

## BW-INT-20261107 — hosted run 1 on 23e9ef5 failed; fixes (2026-11-09, lead)

- Hosted ci.yml run 42577287668 (PR 94 head 23e9ef5): Windows launcher
  tests PASS; Linux image gate FAIL, 44 failed / 15793 passed / 16 skipped
  / 2 errors; CI gate FAIL; ISO/QEMU not reached. CodeQL: no new alerts.
  Old PR head 9c16e13 passed hosted on 2026-11-01.
- Cause: every failure is in a test that skips locally without Chrome,
  Go or BEAMO_ISOLATED_X11_TEST=1, so the local gate never ran them.
- Local route now matches hosted (WSL BeamoComboQualification-20261001):
  Playwright Chromium 1243 in ~/.cache/ms-playwright (658 MB), NSS from
  libnss3_3.98-1ubuntu0.3 + libnspr4 unpacked to
  /home/beamo-qual/bw-userlibs-20261109 (LD_LIBRARY_PATH), pinned Go 1.26.8
  in /home/beamo-qual/bw-go-20261109, chromium symlink in
  /home/beamo-qual/bw-bin-20261109; runner bw-linux-20261107/hrun.sh sets
  BEAMO_ISOLATED_X11_TEST=1, PYTHONPATH=<tree>/src (the venv's editable
  install points at an old audit checkout) and xvfb-run -n 200 (tests
  refuse :99).
- Real product fixes (43bf711): TkWizard._comparison_opener (#149) kept the
  Pick comparison row and BooleanVar alive after redraw/teardown; cleared
  now. Wizard.cancel_audio now also cancels the #133 Working availability
  probe at interface teardown.
- Stale tests updated to the intentional UI changes (f22493b): #180, #136,
  #144, #132, #151, #149/#152, #131/#139, Owner overflow for wheel probes,
  Done redraw settle for the space-release test.
- Targeted rerun of the 12 files: all pass except two fixed afterwards
  (decorator placement, bold marks); full hosted-like local run in progress
  (out/full1.log).
- NEXT: full run clean -> push f22493b+ to fix/release-readiness-20261026
  and integrate/ui-review-20261107 (triggers the PR ci.yml run), watch,
  read comments, repeat. No merge, no release.

## BW-INT-20261107 — PR 94 hosted CI GREEN on f00e55c (2026-11-09, lead)

- STATUS: readiness pass complete for everything that can run here. PR 94
  head f00e55c (fix/release-readiness-20261026). NOT merged, NOT released
  (owner decision 2026-11-07 stands).
- Hosted ci.yml run 42602052511 on f00e55c: Linux image gate success
  (lint, tests 15838 passed / 16 skipped, preview, desktop-launchers,
  negative, iso 344s, qemu 711s; Orca separate run 1 passed); QEMU cases
  incl. bios-sata-usb report export pass (closes the SATA release-ack
  risk from 41528619370); Windows launcher tests success; CI gate success.
  CodeQL actions/go/js/python pass; 0 open code-scanning alerts; no
  unresolved review threads. PR body updated to f00e55c.
- Fixes since 23e9ef5: 43bf711 (Tk #149 comparison opener leak; #133
  probe cancelled at teardown), f22493b (tests follow intentional
  changes), f00e55c (GTK Done not rebuilt by #133 sound updates).
- Local note: test_orca_announces_every_result is intermittent only under
  WSL's Orca 46 (heading reported [DEAD] after the dense result screen);
  9c16e13 passes 3/3 there. Hosted/ISO Orca 43.1 passes. Watch it on
  future hosted runs.
- This record entry is committed on integrate/ui-review-20261107 only
  (one docs commit ahead of the PR head) so the verified PR SHA and its
  hosted evidence stay exact; fold it into the PR with the next real push.
- Notion: DEFERRED. No Notion connector/API in this session; old UI
  automation is gone and mis-pasted on 2026-11-07. Ready-to-paste notes:
  C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\notion-notes-20261109.md
  (#158, #181, #183, #184, #185, #186 -> Done; #182 stays deferred, owner
  chose unsigned; #116 stays blocked).
- STILL BLOCKED / OPEN: #183 Windows 10/11 VM acceptance (no VM
  authorized; host must never restart); #116 physical hardware (no
  physical access); FR/DE/ES/IT native-speaker review of all new strings;
  owner questions (#184 HP/ASUS keys + runbook/matrix "HP F9/Esc"; #185
  "computer's" wording and VMD-bound/no-NVMe case; #186 §12 decisions;
  Tk footer keys at Extra and 3-row translated footers; console power
  badge vs step name at 80 cols; #180f evidence text; #177g extra wrap
  row; #158 Quick zero below the fold at 800x600 and GTK button in the
  expander); merge approval.

### BW-PR94-RECHECK-20261109 (Claude, 2026-11-09) — re-verified from the PR

- `gh pr view 94`: head f00e55ca526c400b4a4a1c75bbd780d79aa9efae, OPEN,
  MERGEABLE, not draft. `gh pr checks 94`: Linux image gate (56m56s),
  Windows launcher tests, CI gate, CodeQL and Analyze
  (actions/go/javascript-typescript/python) all pass.
- Review threads (GraphQL): 14 total, 0 unresolved.
- CORRECTION to the entry above: "0 open code-scanning alerts" holds for
  refs/pull/94/merge only. refs/pull/94/head shows 9 open alerts (#1-#6
  py/clear-text-storage-sensitive-data in docs/evidence/usb-lab-20260907
  seed recipes; #10, #11 py/incomplete-url-substring-sanitization in
  tests/test_live_image.py:134/158; #36 same rule in
  docs/evidence/release-tk-pool-review-20261017/codeql/trace-findings.py).
  All 9 are also open on main (main has 30 open) and date from
  2026-09-23/2026-10-18; PR 94 adds none. The test_live_image hits are
  false positives (asserting on script text); the evidence files are
  preserved historical records. Not fixed in PR 94 (out of scope; a push
  would rerun the full hosted gate). Triage on main separately:
  BW-CODEQL-MAIN-BACKLOG, owner decision whether to dismiss or fix.
- Notion: still DEFERRED. ToolSearch finds no Notion connector (only a
  Claude Docs "notion" export format). The T3 preview browser's default
  profile redirects https://www.notion.so to /login (not signed in);
  signing in needs Jack. Notes stay ready to paste in
  C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\notion-notes-20261109.md.

### BW-NOTION-20261109 (Claude, 2026-11-09) — Notion updates applied

- Posted by the supervising agent through its own signed-in Notion
  connector from agent-tasks-20261108/notion-notes-20261109.md (reported
  back here; this session did not read Notion itself).
- Wipe To Do refs 158, 181, 183, 184, 185, 186: "Claude, 2026-11-09"
  comment added first, then Status = Done; re-read verified. 158, 181 and
  186 already archived by "Project To Do Cleanup". Comments on 184 and 185
  render the quoted phrases without quotation marks; wording otherwise
  exact.
- 182 (unsigned, deferred) and 116 (physical, BLOCKED) left In progress.
- Remaining open items are only those in BW-PR94-RECHECK-20261109 and the
  STILL BLOCKED list above; PR 94 merge stays Jack's decision.

## BW-116-PACKET — Physical acceptance packet (DOCS WRITTEN LOCALLY, UNCOMMITTED; EVERY PHYSICAL ROW NOT TESTED / BLOCKED ON HARDWARE)

- 2026-11-10, Claude (Opus 5.5, delegated implementation sub-agent).
  Worktree beamo-wipe-dec-20261110 (next to the main checkout), branch
  fix/owner-decisions-20261110, base HEAD fef92745 (sparse, no docs/evidence).
  Owner direction 2026-11-10: build the complete packet for a human run;
  virtual evidence must never fill a physical row.
- DONE (local, not staged): docs/acceptance/physical/{README.md, matrix.md,
  matrix.csv, procedures.md, forms/machine-intake.md,
  forms/test-run-record.md, forms/cold-readback.md, forms/sign-off.md};
  tests/test_physical_acceptance_116.py (17 tests: md/csv match, statuses,
  Pass needs run ID + non-virtual evidence file, #184 keys match
  desktop/bootkeys.json, links/anchors, embedded cold-readback scanner run in
  --rehearsal mode on tmp files, seeder refusal only). One-line links added
  to 12 docs (desktop-hardware-acceptance, evidence-tiers, manufacturing,
  secure-boot-acceptance, restart-boot-options, boot-keys,
  storage-and-controller-limits, live-session-power, kiosk-recovery,
  screen-reader, qemu-verify, remote-development). compatibility-matrix.md
  and runbook.md NOT linked (another agent was editing them): add one line
  each later.
- 121 matrix rows, all NOT TESTED; #111 sheets keep their own rows.
- CHECKS (Windows-native venv + scratch fcntl shim, judged by baseline
  diff): sparse tree 280 pass / 19 skip / 32 fail vs baseline 263/18/33;
  full-tree copy 303/19/9 vs 286/18/10; no new failures (all failures are
  sparse docs/evidence or Windows environment). ruff pass. Linux not run.
- BLOCKED (needs a human with hardware; owner authorization): every PHY row
  in docs/acceptance/physical/matrix.md and the #111 sheets; a release image
  containing the PR #94 UI work (#127-#187) is needed for the #133, #135,
  #179, #183, #184, #185, #187 rows (tag v0.2.14 predates them); a Secure
  Boot component inspection for any image after 0.2.14 (else SB-INSPECTION).
- NEXT: lead reviews and commits explicit paths; owner names the lab, the
  image and the private evidence store; Notion #116 stays In progress.

## BW-OWNER-20261110 — Owner directive: merge, decide, prepare (lead entry)

- 2026-11-10, Claude (Opus 5.5), lead. Owner directive (Nov 9/10): merge
  PR 94; merge PR 95 the same way if its checks pass; apply the recommended
  option on every wording/decision item and record it; fix or rebut the 9
  older CodeQL alerts; prepare #182 to purchase-only; build the #116
  physical packet. Branch `fix/owner-decisions-20261110` from main d1c8508,
  worktree `C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-dec-20261110`. The two
  sub-agent entries above (BW-182 dated note, BW-116-PACKET) say
  "uncommitted": their files are now committed on this branch (fef92745,
  c7adb3ee, 586367a7); the compatibility-matrix and runbook links were added.
- PR 94: MERGED 2026-11-10T02:28:47Z as d1c85087 (merge commit, pinned
  to verified head f00e55c). Post-merge ci.yml run on main: 42743060857.
- PR 95 (backlog only, jallieson): branch updated from main to 7c6090a to
  satisfy strict "CI gate"; its ci.yml run 42743109639. Merge only when
  every check passes.
- DECISIONS (owner: apply recommended) recorded in
  docs/decisions/ui-review-owner-answers-2026-11-10.md and §12 of
  docs/decisions/ssd-firmware-erase.md (Option A). Runbook and
  compatibility matrix FW-06 now say HP "Esc then F9", ASUS "Esc or F8".
- CODEQL (9 older alerts, also open on main): #10, #11 FIXED by parsing
  Debian mirror URLs in tests/test_live_image.py (4248c371). #1-#6
  (random per-run lab VM passwords written 0600 by preserved evidence
  recipes) and #36 (hostname check in a preserved evidence trace script):
  to be dismissed with rebuttals posted on this branch's PR; evidence
  files are historical and not edited.
- CHECKS (WSL hosted-matching route, tree bw-linux-20261107/dec = this
  branch + docs/evidence from f00e55c): the 25 test files that read any
  changed file 477 passed / 2 skipped / 0 failed; #116 guard 17 passed
  after ruff format. ruff (src+tests, tests S-set, new script) clean;
  git diff --check clean. Hosted gate: this branch's PR run.
- STILL BLOCKED / OWNER: #182 purchase and the entity facts listed in
  docs/code-signing.md, then the post-purchase build hook and the
  `id-token: write` trust decision; #116 every physical row (lab, release
  image with the PR 94 UI work, Secure Boot inspection, private evidence
  store); #183 Windows VM acceptance; FR/DE/ES/IT native review; merge of
  this branch's PR (not covered by the owner's PR 94/95 merge instruction).
- UPDATE 2026-11-10 06:50Z, Claude (Opus 5.5): PR 95 MERGED 2026-11-10T03:56:44Z
  as 33442561; post-merge main ci.yml 42752675238 SUCCESS (Linux image
  gate, Windows launcher tests, CI gate) and CodeQL 42752674664 SUCCESS.
  CodeQL #1-#6 dismissed "used in tests", #36 dismissed "false positive";
  rebuttal posted on PR 96 (issuecomment-6757823472).
- PR 96 (`fix/owner-decisions-20261110`): main merged in via
  update-branch, head 7ede2971. Hosted ci.yml 42764265308 SUCCESS on
  7ede2971 (Linux image gate incl. ISO + QEMU 58m27s, Windows launcher
  tests, CI gate); CodeQL 42764260902 SUCCESS (actions, go,
  javascript-typescript, python); 0 open alerts, 0 reviews, 0 unresolved
  threads. MERGED by the owner on GitHub as 66082da4 (2026-11-10, about
  14:44Z). Post-merge main runs: ci.yml 42837098193 and CodeQL
  42837096613 (in progress when this entry was written; see the PR that
  carries this entry for the outcome).
- This entry was first committed locally (08887bdc) to avoid restarting
  PR 96's CI, then carried to main on branch
  `docs/record-pr96-merge-20261110`; main requires the "CI gate" check,
  enforced for admins, so it goes through a PR.
- #116 rehearsal scratch folder (sub-agent scratchpad `seeddir`, ~1.9 GB):
  already deleted by that agent on 2026-11-10 02:41Z; nothing left to
  reclaim (348 KB of notes remain). C: measured 22.43 GiB free at 06:00Z.
- POST-MERGE 2026-11-11, Claude (Opus 5.5): PRs 94-97 merged; main at
  f2b2dea6 (PR 97). main ci.yml 42885593888 SUCCESS (Windows launcher
  tests 19:31:29Z, Linux image gate 20:58:57Z, CI gate 20:59:14Z, all on
  2026-11-10); CodeQL "Push on main" 42885592138 SUCCESS (19:31:12Z).
  Code scanning on main: 0 open (11 dismissed, 25 fixed).

## BW-USB-FIRST-ANSWER-20261112 — GTK result screen when the first report-USB answer arrives (DONE; PR 102 MERGED AS 7a8f7327 2026-11-12)

- 2026-11-12, Claude (Opus 5.5). Branch
  `test/gtk-report-usb-first-answer-20261112` from main 7681c53d, worktree
  beamo-wipe-dec-20261110. Test-only. Placed above BW-GTK-FOLD so it does
  not touch the lines PR 100 changes. Follows the OPEN QUESTION in
  BW-LOCAL-GTK-FAILS-20261112 (on PR 100's branch).
- QUESTION: on a real (non-dry-run) result screen the read-only report-USB
  check starts once evidence is written; its first answer bumps
  report_revision and AccessibleWizard.tick() rebuilds the Done screen.
  Does Orca lose its place? GTK had no test (Tk has
  test_tk_live_status_change_redraws_and_keeps_focus).
- ANSWER (current behaviour, now pinned): exactly one rebuild; focus kept
  on the same words when they still exist (result headline, a footer
  button, the Save a report title); moved to the new USB status when the
  panel line focus was on changed; no second rebuild while the answer stays
  the same (wizard.py only bumps on a changed answer). Orca re-reads the
  focused item once on that rebuild (new widget, same words); not changed.
- TEST: tests/test_gtk_report_usb_first_answer.py, 4 cases (headline,
  footer, panel-title, panel-status). Fake probe held off the GTK thread
  until released, fake exporter; nothing scans, mounts, saves or erases.
- CHECKS (WSL route, Xvfb 72 DPI, tree = main 7681c53d src + this file,
  sha256 e3ac7eed matched): 4/4 passed 3 times on the final bytes (and 3
  earlier repeats). Mutants: rebuild forgets focus (Done refocus disabled)
  3/4 fail (headline still passes: it is the default target); every scan
  counts as news (wizard.py change check removed) 4/4 fail; both restored,
  sha256 checked. With test_report_panel_135, test_usb_report_workflow and
  test_accessible_runtime: 359 passed / 0 failed. Gate ruff sets and ruff
  format on the new file: clean.
- PR 102 first push (head 59d091de): ci.yml 43232007438 SUCCESS
  (15:04:27Z), CodeQL 43232001997 SUCCESS (13:57:18Z). Then BEHIND main
  (PR 100 and Jack's PR 101 merged).
- SECOND-PASS REVIEW 2026-11-12 (Jack's queued request), one batched push
  with the main merge PR 102 needed anyway:
  - Real gap: no GTK test for a focused "Save report to USB" whose stick
    is pulled, swapped or cannot be checked. Added
    test_focused_save_follows_a_later_usb_change[pulled|other|error]:
    pulled/error -> Save greyed, focus moves to the USB status that says
    why; other stick -> Save still enabled, focus stays on Save; one
    rebuild each; the same stick answering again rebuilds nothing.
  - Added test_closing_while_the_check_is_out_ignores_its_late_answer:
    close while the check is out, release it; tick returns False and
    nothing rebuilds.
  - Tightened the first test: footer focus is the Erase another disk
    button itself; panel-title focus is inside the panel (words alone
    could match another control).
  - Product: correct in every case; no product change.
  - CHECKS (WSL route; tree = main aecf8456 src/tests + this file, sha256
    matched): 8/8 passed 4 times. New mutants, each restored (sha256
    checked): no panel-status fallback -> 3 fail (panel-status, pulled,
    error); refocus onto a disabled control -> 2 fail (pulled, error);
    tick works after close -> 1 fail (close test). With
    test_report_panel_135, test_usb_report_workflow,
    test_accessible_runtime and test_gtk_collapsed_expander_focus: 373
    passed / 0 failed (Orca test included). Gate ruff sets, ruff format on
    the file, git diff --check: clean.
- Hosted on 8a11ac3c (2026-11-12, Claude): CodeQL run 43247063863 PASS
  (4 analyses). ci.yml run 43247068297 attempt 1: Windows launcher tests
  PASS 15:24:45Z; Linux image gate FAIL 16:47:33Z. Its step 7 (lint, types,
  pytest, preview, launchers, negatives) PASSED in 64 min (usual 30-48);
  ISO build PASSED; step 9 QEMU failed in bios-speech-usb only: "never
  selected the speech boot entry". The default entry booted (32 Returns hit
  the owner screen) - a menu-timing race in scripts/qemu-verify.sh
  drive_speech_boot (S+Return loop on BIOS). Product/ISO source equals main,
  which passed this check. Re-ran failed jobs only (attempt 2).
  Follow-up candidate (not started, owner's call): harden the BIOS speech
  entry selection in drive_speech_boot if this race recurs. Local review
  (report-only): drive_speech_boot and drive_troubleshoot_boot both send
  hotkey + Return blind from QEMU start; vesamenu has no MENU IMMEDIATE, so a
  Return reaching the menu before its hotkey boots the default entry. After
  that the loop keeps typing S/Return into the running Tk guide until
  BOOT_WAIT_SECONDS. First occurrence in the last 60 ci.yml runs (the other
  recent QEMU aborts were bios-sata-usb, bios-quick_zero and
  uefi-troubleshoot-usb marker waits). Options: send Return only after the
  QMP screendump shows vesamenu's graphics mode; fail fast once the default
  UI starts; or (product, Jack's call) MENU IMMEDIATE so BIOS matches GRUB's
  one-key S. Not reproducible here: local guests are not authorized.
  This note is local in the worktree, not pushed (a push would rerun CI).
- Attempt 2 (failed jobs only): Linux image gate PASS 18:05:57Z, CI gate
  PASS 18:06:11Z; mergeStateStatus CLEAN on main aecf8456. Jack approved
  the merge conditionally (Nov 12, 11:24 AM CST); merged with a merge commit
  pinned to 8a11ac3c: 7a8f7327 at 2026-11-12T18:07:29Z.
- Post-merge main 7a8f7327 (attempt 1, no re-runs): CodeQL 43276551623
  SUCCESS 18:10:25Z (4 analyses); ci.yml 43276552410 SUCCESS: Windows
  launcher tests 18:10:10Z, Linux image gate 19:40:14Z (speech probes
  passed), CI gate 19:40:27Z. Open code-scanning alerts: 0.
- STATUS: DONE (merged and verified green on main).
- Re-confirmed 2026-11-13 07:53Z via gh: PR 102 state MERGED, head
  8a11ac3c, merge commit 7a8f7327 at 2026-11-12T18:07:29Z; all 8 PR checks
  SUCCESS (Linux image gate, Windows launcher tests, CI gate, CodeQL + 4
  Analyze); all 7 check runs on 7a8f7327 completed success; 0 open alerts.
- Remaining: this note and the speech-race review above are local to the
  worktree (not in the merge); carry them to main with the next work item.
  BIOS speech/troubleshoot entry race fix: candidate only, Jack's call.

## BW-DONE-REBUILD-FOCUS-20261112 — GTK Done rebuild loses place in an expander or the open Help menu (DONE; PR #103 MERGED AS ec648899 2026-11-14, ALL PR AND POST-MERGE CHECKS GREEN)

- 2026-11-14 ~04:00Z: Jack approved opening the PR only (Nov 13, 9:55 PM
  CST); no merge approval. Opened
  https://github.com/BeamoTech/beamo-wipe/pull/103 (base main, head
  3d04f6a7, not draft, MERGEABLE) with the test evidence in the body.
  It started ci.yml pull_request run 43554228658 (queued at open).
  NEXT: record the hosted gate result for 3d04f6a7; merge is Jack's call.
- 2026-11-14 ~04:10Z: Jack approved merging PR 103 on its current head
  3d04f6a7 once hosted checks pass (Nov 13, 10:06 PM CST). If a check
  fails: one failed-jobs-only rerun; a second failure -> no merge, fix
  locally, report. State at approval: CodeQL + 4 Analyze PASS, Windows
  launcher tests PASS, Linux image gate in progress since 03:57:40Z (run
  43554228658 attempt 1); 0 comments/reviews. Watching the PR.
- PR 103 hosted, head 3d04f6a7, attempt 1, no reruns: ci.yml 43554228658
  SUCCESS (Windows launcher tests 03:58:54Z; Linux image gate 03:57:40Z ->
  04:59:18Z, 1h01m; CI gate 04:59:30Z); CodeQL 43554227136 + 4 Analyze
  PASS. mergeStateStatus CLEAN, 0 comments/reviews.
- MERGED 2026-11-14T05:01:36Z (Claude via gh as jallieson, merge commit,
  --match-head-commit 3d04f6a7): main = ec648899 (parents 7a8f7327,
  3d04f6a7; tree identical to 3d04f6a7). Post-merge main at merge+~1 min:
  CodeQL 43559493561 in progress, ci.yml push 43559494162 queued.
  NEXT: record those two results. WSL staging dir done-focus-20261113
  removed; bw-linux-20261107/dec holds main 7a8f7327 bytes.
- Post-merge main ec648899, checked 2026-11-14 ~05:23Z (11:22 PM CST
  pass): CodeQL 43559493561 attempt 1 COMPLETED SUCCESS 05:05:30Z (Analyze
  actions, go, javascript-typescript, python all success). ci.yml push
  43559494162 attempt 1 IN PROGRESS: Windows launcher tests SUCCESS
  05:03:05Z; Linux image gate still running (started ~05:02Z, usually
  ~1 h); CI gate not yet reported. NOT A PASS YET. Open code-scanning
  alerts on main: 0. NEXT: record the final 43559494162 conclusion (Linux
  image gate + CI gate); if it fails, failed-jobs-only rerun per the
  standing rule.
- FINAL (checked 2026-11-14 ~06:03Z, 12:03 AM CST pass): ci.yml push
  43559494162 on ec648899, attempt 1, no reruns: COMPLETED SUCCESS
  06:00:07Z - Windows launcher tests SUCCESS (05:01:59-05:03:05Z), Linux
  image gate SUCCESS (05:01:45-05:59:54Z), CI gate SUCCESS
  (06:00:01-06:00:06Z). With CodeQL 43559493561 SUCCESS, both post-merge
  runs on main ec648899 are green; main still ec648899. PR 103
  POST-MERGE RECORD CLOSED. Item BW-DONE-REBUILD-FOCUS-20261112: DONE.
- SECOND-PASS DEEP REVIEW STATUS: DONE, nothing queued. Static half
  2026-11-13 (PRs 99/100/102 + cf9c6c27, no defect); WSL runtime half
  2026-11-14 02:20-02:38Z (repeats + 3 mutants on main 7a8f7327, no
  defect); its one finding (per-render expander walk) was fixed in
  3d04f6a7 and shipped in ec648899. Remaining items are owned elsewhere:
  QEMU speech boot-entry race hardening (Jack), Notion posting
  (supervising agent), direct read of 0.2.14 desktop-build.json (Mac /
  host with space; DONE on WIN 2026-11-14 ~14:46Z by range read, see
  BW-GO-2026-6859), docs push of this record to main (Jack's call).
  LATER (2026-11-14 ~15:30Z): a further second-pass review of PRs 99-103
  found D3 (open Keyboard shortcuts section in the Help menu collapsed by
  the rebuild), a gap in this item's fix; fixed by PR #104 (5dcfa3f9). See
  BW-REVIEW-PR99-103-20261114.
- 2026-11-14 ~14:46Z live check: origin main still ec648899 (latest
  commit 05:01:36Z, PR 103 merge); nothing new landed. C: 14 GB free.
- Found 2026-11-12 (Claude) in the second-pass review of main 7a8f7327,
  src/beamo_wipe/ui/accessible_wizard.py render() refocus (~565, ~1320).
  Static reading only; runtime confirmation blocked (below).
- D1: Done shows a "Technical details" expander (technical(), checklist
  outcomes). _widget_text() returns "" for a Gtk.Expander, so focus on the
  expander goes to the headline after a report-USB rebuild. If it was
  expanded with focus on its text, the rebuild recreates it collapsed and
  _find_by_text() (no visibility check) can return the now-hidden label.
- D2: Help & settings is a modal popover on the footer MenuButton. A Done
  rebuild destroys it; its items are not in the window child tree, so focus
  falls to the headline (or a same-named button). render() already reopens
  the menu via _help_reopen, but only after an item activation.
- Candidate fix (not written): Expander text in _widget_text, is_visible()
  in _find_by_text, carry expanded labels and an open menu (focused item
  key) across a Done->Done rebuild; tests in
  tests/test_gtk_report_usb_first_answer.py style.
- Blocker: WSL stopped responding 2026-11-12 ~20:02Z (wsl -e true and wsl
  --list time out; not restarted per host rules). GTK is not installed in
  the Windows venv. Throwaway probe:
  scratchpad probe/tests/test_zz_probe_expander_refocus.py (also copied
  into the WSL dec tree only if the first transfer landed; delete it there
  when WSL is back). One capped rerun 20:29:07Z-20:39:08Z: timeout exit 124,
  no output; no wsl.exe left behind. Still unresponsive at 23:21:41Z
  (wsl -e true, 30 s cap).
- Windows-native precondition check (2026-11-12 ~23:25Z, main-equal src at
  8a11ac3c, venv + scratch shim, evidence write/readback stubbed in the
  scratch script only): the _done_wizard screen is a FAILED result (code
  indeterminate), report save eligible (so the USB probe runs and
  rebuilds), recovery technical "Result code: indeterminate" -> the
  Technical details expander is on that screen. A success result has no
  checklist and no recovery sections, so D1 needs a failed/interrupted
  result: the outcome where a support report matters most. Help menu on
  Done has enabled items text_size, sounds, high_contrast, shortcuts (D2
  precondition). GTK focus behaviour itself not checkable natively.
- BLOCKER: a WSL restart (owner/host action; agents must not restart it).
  Rechecked 2026-11-13 00:09:02Z: wsl -e true still times out (30 s cap).
  Two wsl.exe (PIDs 25744/17464, 00:09:30Z) are another agent's Codex
  app-server launch into the same distro, also waiting; not ours, left alone.
  Rechecked 2026-11-13 01:24:21Z: still times out (30 s cap); the other
  agent's Codex launch retried at 01:24:35Z (PIDs 23336/23748), also stuck.
  Jack reported WIN back online 2026-11-12 20:29 CST; rechecked 2026-11-13
  02:35:19Z: wsl -e true still times out (30 s cap).
- WSL recovery attempt 2026-11-13 (Jack's full permission for cleanup and
  WSL/service restarts): C: 7.90 GB free at 03:05:47Z; RAM 15.78 GB, 4.99
  GB free, commit 17.5/23.5 GB. Cleanup (temp/cache only): Recycle Bin
  already empty; %TEMP% items >24 h old + speech-dispatcher WSL crash
  dumps 1.11 GB; npm + go-build caches 1.38 GB. wsl --shutdown hung >120 s
  (03:35:45Z). Restart-Service WSLService: access denied (not elevated;
  service ACL gives users query/start only). One RunAs attempt: UAC prompt
  unanswered in 90 s (03:38:18Z), step stopped. No other Linux env on WIN
  (Git for Windows only; no MSYS2/Cygwin/conda/Docker/QEMU/VirtualBox;
  one WSL distro). GTK3 via micromamba/conda-forge in
  C:\Users\USERNAME\gtk-probe-20261113: downloads stalled/corrupt twice
  (network degraded), folder removed. Probe script kept at scratchpad
  native/gtk_probe.py (drives AccessibleWizard.render() directly).
  04:12:01Z: C: 12.26 GB free; wsl -e true still times out.
  Rechecked 04:23:46Z, 05:23:47Z, 05:51:33Z, 06:21:46Z, 07:28:01Z, 07:53:28Z, 08:22:01Z, 08:53:22Z, 09:22:31Z, 09:54:43Z, 10:21:48Z, 11:20:59Z, 12:23:35Z, 13:51:40Z, 14:26:18Z, 17:24:11Z, 18:24:39Z and 18:54:29Z: wsl -e true still
  times out (30 s cap); no restart/reconfiguration attempted. C: free
  10.16 GB (17:24:42Z), 10.86 GB (18:25:10Z), 10.95 GB (18:55:01Z).
  2026-11-13 19:55:06Z standing by (no probe this pass; the Sync thread's
  1:53 PM CST probe on this host timed out). Verified: branch
  fix/gtk-done-rebuild-focus-20261113 at cf9c6c27, worktree clean, no
  remote branch, no PR. D1/D2 runtime checks + 8 GTK tests still wait on
  the admin WSLService restart; then run them, push the branch once, no
  PR (Jack's call), report.
  2026-11-13 20:28:37Z standing by again (no probe from this thread; the
  Sync thread probes WSL this pass). Re-verified: cf9c6c27, worktree
  clean, no remote branch, no PR. Same blocker and next step.
  2026-11-13 21:27:39Z (3:28 PM CST pass, no probe from this thread):
  re-verified cf9c6c27, clean, no remote branch, no PR; origin/main still
  7a8f7327. Static second pass, report-only, nothing pushed:
  - PR 99 (7681c53d, test-only): slow-sound test now proves cause:
    discovery is held until the finally, so a blocking click/tick would
    wait 30 s and fail on returned.is_set(); off-thread and ticket/status
    asserted; finally releases and joins the worker. No defect.
  - PR 100 (54303400, test-only): Orca nudge only after 1.5 s of log
    quiet, max 2, reset after each nudge; the loop never ticks the app, so
    the log settles. No defect.
  - PR 102 (7a8f7327, test-only): re-read; no defect.
  - cf9c6c27 re-read: no defect found. Residual edge for the runtime pass:
    if a report-USB rebuild lands during the Help menu's closing
    transition (popdown animation, popover still visible), the menu
    reopens. CI's test_gtk_runtime_menu sees get_visible() False right
    after Esc, so CI has no such transition; the live image may differ.
    Add a "popdown then rebuild -> stays closed" GTK test in the WSL pass;
    fix only if it fails.
- 2026-11-13 23:34-23:50Z WIN recovery pass (Claude; Jack's standing
  permission covers disk cleanup and WSL/service restarts). Start C: free
  9.01 GB (23:34:29Z); end 11.24 GB (23:50:20Z), still below 12 GB.
  Freed by cleanup: Recycle Bin already empty (0); stale pytest-of-Jack
  basetemp + BIT916F.tmp ~0.77 GB; this session's own old scratchpad Go
  cache 0.31 GB; TEMP items idle >24h only 0.04 GB (kept; one holds WSL
  swap.vhdx). Top consumers: WSL distro ext4.vhdx 198.5 GB
  (beamo-release-work\20261001-resume-01\wsl-qualification, not sparse,
  last write 11/12 21:32 - not growing), .t3 39 GB (worktrees 30 GB, peer
  worktrees from Oct/Nov), iCloud package 11.3 GB (iCloudDrive.db-wal
  7.7-8.3 GB, rewritten every few minutes), .codex 8.2 GB, pagefile 7.75,
  hiberfil 6.3. Active writers: iCloudDrive.exe WAL and T3 statev2.sqlite
  (6.1-6.55 GB) swing by ~0.5 GB each; TEMP\claude session dirs grow;
  SearchIndexer has written 326 GB since boot. C: swings +-0.4 GB/min.
  WSL: `wsl --shutdown` timed out at 60 s (23:40:58Z, owned PID killed);
  non-elevated Restart-Service WSLService refused ("Cannot open
  WSLService"); no LxssManager service on this build; elevated request via
  UAC auto-cancelled at 23:42Z with no one at the desktop; `wsl -l -v`
  timed out at 25 s (23:42:37Z). GTK tests / D1-D2 not run; nothing pushed.
- 2026-11-14 00:37Z verification pass (no WSL command, no elevation, no
  cleanup): cf9c6c27 on fix/gtk-done-rebuild-focus-20261113, worktree clean,
  no remote branch (ls-remote empty), no PR (gh: []); origin/main 7a8f7327.
  C: free 11.06 GB at 00:37:34Z. Nothing pushed. Blocker unchanged.
- 2026-11-14 00:43-00:46Z: Jack approved the Sync thread's UAC prompt;
  WSLService restarted (PID 60788); Sync's probe answered. WSL BLOCKER
  CLEARED. Step 5 started 00:48Z (C: 10.75 GB free; Step 5 writes only a
  few MB into the existing WSL tree, pytest /tmp is tmpfs - not blocked by
  space, nothing deleted to make room). Added uncommitted test
  test_help_menu_closed_just_before_rebuild_stays_closed (rebuild(before=)
  hook: popdown with no tick before the answer lands). WSL tree
  bw-linux-20261107/dec reloaded from git archive 7a8f7327 (excl.
  docs/evidence, md5 of accessible_wizard.py matches); branch files staged
  in bw-linux-20261107/done-focus-20261113 (step5.sh). Runs via hrun.sh:
  s5-main-related, s5-main-d1d2 (new tests vs main src), s5-fix-all.
  Logs: bw-linux-20261107/out/s5-*.log.
  Results (00:51-01:02Z): s5-main-related 465 passed / 0 failed.
  s5-main-d1d2 (new tests vs main src): 7 failed, 3 passed - D1 CONFIRMED
  AT RUNTIME (focus -> arrival; open details collapse), D2 CONFIRMED (open
  Help popover gone after rebuild, text_size and shortcuts); the menu-
  closing and closed-menu tests pass on main as expected. s5-fix-all:
  474 passed, 1 FAILED - test_accessible_review_visible_pass16_ui::
  test_accessible_first_review_frame_restarts_full_countdown: fake-Gtk
  subprocess, `_expanders` isinstance(widget, Gtk.Expander) TypeError
  (Expander is a factory there) because the restore loop walked on EVERY
  render. FIX (uncommitted): guard the restore walk with
  `if reopen_expanders:` (Done->Done with an open section only). ruff ok,
  mypy at baseline 6. Rerun widened to all 76 tests/*.py using
  accessible_wizard + 3 report-USB files: s5b-main-wide vs s5b-fix-wide.
  Wide results (01:04-01:49Z, md5-verified trees): main 2148 passed,
  1 failed; fix 2158 passed, 1 failed (= main + the 10 new tests). The
  only failure, test_compat_story::test_iso_builder_copies_then_injects_
  helper, fails identically on main (pre-existing, not this change);
  non-pass diff main vs fix empty. All 10 new tests pass on the fix,
  including test_help_menu_closed_just_before_rebuild_stays_closed (the
  popdown-transition edge does not reopen the menu under Xvfb).
  Committed 3d04f6a7 "fix: restore Done expanders only on a rebuild that
  had one open" (explicit paths) on cf9c6c27. Workflows checked: ci.yml
  runs only on main push/PR, agent-pr/release are dispatch-only. PUSHED
  ONCE 2026-11-14 ~01:52Z: origin/fix/gtk-done-rebuild-focus-20261113 =
  3d04f6a7 (upstream now that branch, not main); gh: no PR, no runs.
- 2026-11-14 02:20-02:38Z SECOND-PASS DEEP REVIEW, WSL RUNTIME HALF
  (Claude; Jack's 8:23 PM CST request; local only, nothing pushed). Tree
  bw-linux-20261107/dec = main 7a8f7327 (all 781 src/tests .py sha256
  identical to git archive). Repeats on main: Orca
  test_orca_announces_every_result 5/5 passed (93-97 s each); slow-sound
  test 5/5 (about 2 s); test_gtk_report_usb_first_answer.py 3x 8/8.
  Mutants, each restored with sha256 check (RESTORED-OK): M1 PR 99
  discovery inside the click -> slow-sound test FAILS (32 s, the held
  discovery blocks); M2 PR 102 every scan counts as news -> 7/8 fail
  (closing test passes, independent); M3 PR 102 rebuild forgets focus ->
  3/8 fail (footer, panel-title, other stick; headline/panel-status/
  pulled/error land on the same target via defaults). Static re-read of
  the full 7a8f7327..3d04f6a7 src diff: no new defect. RESULT: no defect
  in PRs 99/100/102 or the pushed fix; nothing to change.
- NEXT: Jack decides whether to open a PR (would trigger the hosted
  ci.yml gate on the PR). WSL scratch left at
  bw-linux-20261107/done-focus-20261113 and dec tree now holds the fix
  files (small; not deleted). Hosted GTK/Orca gate still unrun.
- BLOCKER now: an elevated WSLService restart (approve the UAC prompt or
  run `Restart-Service WSLService -Force` as admin on WIN).
  SUPERSEDED (records pass 2026-11-15 01:05Z): Jack had the PR opened
  (PR #103, merged as ec648899 with all PR and post-merge checks green);
  that 2026-11-13 WSL blocker cleared when WSL answered again on
  2026-11-14. The current WSL outage (since 2026-11-14 17:53Z) is
  tracked in BW-REVIEW-PR99-103-20261114.
- 2026-11-13 ~14:30Z static second pass (Claude, no WSL; Jack: stop
  probing, the Sync thread probes WSL). Confirmed from code on main
  7a8f7327: Done polls the report USB every 1.5 s (wizard.py
  REPORT_USB_POLL_S) and rebuilds whenever the answer changes (first
  answer, stick plugged/pulled/swapped), so both paths are reachable.
  D1 certain: Gtk.Expander is not a Gtk.Button/Label, refocus_text "" ->
  arrival. D2 certain: old shell destroy() takes the MenuButton and its
  popover; popover children are not in window.get_children(), so focus ->
  arrival and the menu closes. D1-inside (refocus onto the hidden details
  label) likely; depends on GTK grab_focus on a hidden widget. Orca fix
  (34c3ab30 _fold) re-read: no defect (help SHORTCUTS expander is folded
  before box.show_all; no_show_all holds across window.show_all).
- Fix written: branch fix/gtk-done-rebuild-focus-20261113, worktree
  C:/Users/USERNAME/dev/BeamoTech/beamo-wipe-done-focus-20261113, commit
  cf9c6c27 on 7a8f7327 (local only, NOT pushed). accessible_wizard.py:
  _widget_text reads Expander labels; _find_by_text skips hidden
  subtrees; new _expanders() + Done->Done reopen of expanded expanders
  (label + ordinal); _open_help_key() reopens an open menu on the same
  item (skips the headline grab); _help_activate sets _help_leaving so an
  activated item keeps its own _help_reopen rule.
  tests/test_gtk_done_rebuild_place.py: 1 source test (no GTK) + 8 GTK
  runtime tests (expander focus; open details with focus inside and
  elsewhere; closed stays closed; menu on text_size/shortcuts stays open
  and popdown returns to the menu button; closed menu stays closed;
  _find_by_text skips hidden content).
- Local checks (Windows venv + scratch shim, no GTK, no Tk display): ruff
  check src tests PASS; mypy --platform linux accessible_wizard.py 6
  errors = main baseline; new file 1 passed, 8 skipped (no gi). Related
  files (help_menu_175, gtk_collapsed_expander_focus,
  gtk_report_usb_first_answer, report_panel_135): only Tk tests fail, on
  both the fix and the main baseline (Tk cannot load init.tcl here); the
  two differing FAILED lines are Tk-init flakes. GTK runtime tests NOT RUN.
- NOT PUSHED on purpose: the 8 GTK tests have never run, and pushing now
  risks a second push. ci.yml triggers are PR to main / push to main only,
  so a branch push alone would start no hosted job.
- NEXT: when WSL answers, run tests/test_gtk_done_rebuild_place.py plus
  test_gtk_report_usb_first_answer.py, test_help_menu_175.py,
  test_gtk_collapsed_expander_focus.py, test_report_panel_135.py and
  test_accessible_runtime.py under Xvfb 72 DPI (wsl-linux-test-route),
  amend locally if needed, then one push of the branch; PR/merge is
  Jack's call. Delete the WSL-side probe copy then.
  SUPERSEDED (records pass 2026-11-15 01:05Z): done - the GTK tests ran
  under WSL Xvfb 72 DPI (fix 10/10), the branch was pushed once as
  3d04f6a7, became PR #103 and merged as ec648899; the WSL staging dir
  done-focus-20261113 was removed.

## BW-GTK-FOLD-20261110 — GTK: Tab and Orca reached content inside a collapsed Show more (DONE; MERGED AS 34c3ab30 2026-11-12)

- 2026-11-11, Claude (Opus 5.5). Branch `fix/gtk-collapsed-focus-20261110`
  from main f2b2dea6, worktree beamo-wipe-dec-20261110. Source: the
  pre-existing FOLLOW-UP in BW-158 ("collapsed GTK expander content stays
  Tab-reachable at 1 px height", all expanders #141/#146/#160/#161/#158).
- CAUSE: GTK 3.24.41 keeps a collapsed GtkExpander's child visible and
  mapped (1 px). On Method, Tab went into the storage notice, Storage
  limits (L), the Everyday caveat and the Three overwrites note before
  they were opened; same on Keyboard, Owner, Pick (compare), result
  Technical details and Help & settings > Keyboard shortcuts.
- FIX: `_fold(expander)` in src/beamo_wipe/ui/accessible_wizard.py hides
  the child while collapsed (no_show_all so window.show_all cannot reveal
  it) and shows it on notify::expanded; called for all 7 expanders. No
  wording, layout design, disk selection or nwipe change.
- TESTS: new tests/test_gtk_collapsed_expander_focus.py (10): all 10 fail
  on main f2b2dea6, pass with the fix. tests/test_accessible_runtime.py
  ::test_accessible_method_choices_visible_above_grouped_actions now
  checks every action is a Tab stop except the one in the collapsed notice
  (Storage limits, #158 option b), which must not be until Show more is
  opened, then all are.
- CHECKS (WSL hosted-matching route, tree bw-linux-20261107/dec = main
  src+tests + this change): the 75 test files that import the GTK view:
  main 2 failed / 1965 passed; fix (before the 2 updates above) 4 failed /
  1973 passed, the 2 extra being the test above and a GTK stub without a
  child (fixed by a None guard). Rerun of the affected 3 files: 206 passed,
  2 failed = slow_sound_discovery (also fails on main) and
  test_orca_announces_every_result, which is flaky on both: 3 runs each,
  fix 2/3 passed, main 2/3 passed. test_compat_story iso_builder also fails
  on main (archive copy). ruff (src, tests, S-set), mypy --platform linux
  (61 files): clean.
- PR 98 (head 4e27df61): hosted ci.yml 42974761411 SUCCESS (Linux image
  gate 1h18m, Windows launcher tests, CI gate; finished 2026-11-11
  08:04:41Z), CodeQL 42974758546 SUCCESS (06:47:55Z). Re-check before
  merge (2026-11-12, tree bytes = 4e27df61 by sha256): the 3 affected files
  252 passed / 2 failed (slow_sound_discovery and the Orca flake, both also
  on main); gate ruff clean. Owner approved the merge; merged by Claude
  2026-11-12T01:24:57Z as 34c3ab30 (merge commit, pinned to 4e27df61).
  Post-merge main: CodeQL 43134358581 SUCCESS (01:28:32Z); ci.yml
  43134359902 SUCCESS (Windows launcher tests 01:28:02Z, Linux image gate
  02:29:52Z, CI gate 02:30:05Z, 2026-11-12). Code scanning: 0 open.

## BW-LOCAL-GTK-FAILS-20261112 — The three GTK test failures the WSL route shows on main (SLOW-SOUND MERGED 7681c53d; ONE ROUTE ARTIFACT; ORCA FLAKE FIX MERGED 54303400)

- 2026-11-12, Claude (Opus 5.5). Branch `test/slow-sound-causal-20261112`
  from main 34c3ab30, worktree beamo-wipe-dec-20261110. Test-only change.
- test_slow_sound_discovery_does_not_block_gtk_or_update_closed_dialog
  failed on every WSL run (alone too: 71 ms vs a 60 ms bound). The click
  builds and shows the GTK dialog synchronously (sound_dialog.py) and
  hands discovery to the worker; 71 ms is dialog drawing, not discovery
  (held 2 s). FIX: the test now proves the cause instead of machine speed:
  discovery runs off the GTK thread, and the click and tick return while
  discovery is still held. Same route: 3/3 passed; a mutant that runs
  discovery inside the click fails (`assert not returned.is_set()`), then
  sound_dialog.py restored (sha256 checked). Whole
  tests/test_accessible_runtime.py: 196 passed / 1 failed (Orca flake;
  main had 2 failed). Gate ruff sets (src/tests, S lists, ci-hosted.sh
  121-128): clean.
- test_compat_story::test_iso_builder_copies_then_injects_helper: NOT A
  PRODUCT BUG. It runs `git check-ignore`, which exits 128 because the WSL
  tree is a tar copy, not a git checkout. Hosted runs use a checkout.
- test_orca_announces_every_result: FLAKY (about 1 in 3 on the WSL route,
  same on main). Seen 2026-11-11: the result heading's focus event reached
  Orca 43 after the widget was gone ("Ignoring defunct object: [DEAD]");
  the test's two nudges were spent and Orca went idle until the 40 s wait
  ended. Hosted runs it on its own Xvfb (BEAMO_HOSTED_ORCA_SEPARATE) and it
  has passed there. NOT CHANGED: more nudges risk the 300 s parent limit
  (see the test's comments).
- PR 99 (slow-sound test + this entry, head 98753cfc): ci.yml 43142155673
  SUCCESS (03:21:26Z), CodeQL 43142151742 SUCCESS. Owner approved; merged
  by Claude 2026-11-12T04:55:16Z as 7681c53d (pinned to 98753cfc).
  Post-merge main: CodeQL 43157910342 SUCCESS (04:58:49Z); ci.yml
  43157910972 SUCCESS (Windows launcher tests 04:56:56Z, Linux image gate
  05:52:57Z, CI gate 05:53:08Z). Code scanning: 0 open.
- ORCA DIAGNOSIS 2026-11-12, Claude (Opus 5.5). Branch
  `test/orca-nudge-when-idle-20261112` from main 7681c53d.
  - NOT a product re-render: showing each result case as the test does and
    ticking 2-4 s (no Orca) rendered each screen exactly once. The test's
    demo wizard is dry_run, so the report-USB probe never runs there.
  - NOT one screen: 14 failed WSL logs missed at least 6 different
    result/warning phrases. Cause is timing: Orca 43 was slow (0.37 s for
    one event); the test sent both nudges on a fixed 2 s clock while Orca
    was still draining the previous screen, the nudge reached a gone widget
    ("[DEAD]"), and Orca then stayed idle ~20 s with no nudge left.
  - FIX (test-only): nudge only after Orca's log has been quiet 1.5 s;
    still at most 2 nudges, same 40 s wait, so no extra risk to the 300 s
    parent limit.
  - EVIDENCE (WSL route, interleaved, same tree but this one file): main
    4/8 passed (missed 4 different phrases, 85-103 s); fix 8/8 (65-91 s),
    then 6 more 6/6 = 14/14. Whole tests/test_accessible_runtime.py with
    the fix: 197 passed / 0 failed. Gate ruff sets: clean. dec tree
    restored to main bytes (sha256 checked).
- OPEN QUESTION (not tested, product): on a real (non-dry-run) result
  screen the report-USB probe starts once evidence is written; its first
  answer bumps report_revision and AccessibleWizard.tick() rebuilds the
  whole Done screen (accessible_wizard.py tick; wizard.py
  _run_report_usb_probe), moving focus back to the heading. Tk has a test
  that a live status change keeps focus (test_report_panel_135
  test_tk_live_status_change_redraws_and_keeps_focus); GTK has none. Could
  make Orca re-read or lose the headline on slow hardware. NEXT: a GTK test
  with an injected probe and written evidence; update in place if it
  rebuilds.
  RESOLVED (re-check 2026-11-14 17:55Z): the GTK test was added by PR
  #102 (tests/test_gtk_report_usb_first_answer.py, merged 7a8f7327; focus
  kept on the same words); expanders and the open Help menu by PR #103
  (ec648899); the open Keyboard shortcuts section by PR #104 (merged 93a7c9e9 2026-11-14, post-merge green).
- PR 100 (Orca nudge + this entry, head 41553633): ci.yml 43164946125
  SUCCESS (06:59:42Z), CodeQL 43164943556 SUCCESS (06:00:23Z). Jack
  approved; merged by Claude 2026-11-12T14:02:17Z as 54303400 (merge
  commit, pinned to 41553633). Post-merge main: CodeQL 43233083625 SUCCESS
  (14:06:38Z); ci.yml 43233086778 SUCCESS (Windows launcher tests
  14:04:04Z, Linux image gate 15:11:19Z, CI gate 15:11:30Z). Code
  scanning: 0 open. DONE.
- SECOND-PASS REVIEW 2026-11-12 (Jack's queued request; code reading, no
  change): log never quiet -> no nudge, still the same 40 s failure, never
  a false pass (not seen in 14 local runs or hosted); log file missing ->
  size 0, quiet timer starts normally; first wait has no app -> no nudge
  as before; at most 2 nudges, quiet timer restarts after each; same
  number of waits, so the 40 s / 300 s limits are unchanged. No defect.

## BW-VERIFY-SWEEP-20261114 — Notion verify sweep for PRs 94-102 and the Done fix branch (VERIFIED FROM HOST EVIDENCE; NOTION WRITE NOT DONE - NO CONNECTOR HERE)

- 2026-11-14 ~03:30Z (9:22 PM CST Nov 13 request), Claude (Opus 5.5).
  Evidence: gh (pr view, run list per head/merge SHA, api), git ls-remote,
  v0.2.14 release assets. Nothing pushed, no PR opened, no run started.
- PRs (all MERGED, base main, merged by jallieson; PR ci.yml / CodeQL on
  head, then main push ci.yml / CodeQL on the merge commit, all
  completed/success, attempt 1 unless noted):
  - #94 f00e55ca -> d1c85087 2026-11-10T02:28:47Z; PR 42602052511 /
    42602047015; main 42743060857 / 42743047731.
  - #95 7c6090a9 -> 33442561 03:56:44Z; PR 42743109639 / 42743106755;
    main 42752675238 / 42752674664.
  - #96 7ede2971 -> 66082da4 14:44:07Z; PR 42764265308 / 42764260902;
    main 42837098193 / 42837096613.
  - #97 d9e8a43f -> f2b2dea6 19:28:19Z; PR 42837426086 / 42837414434;
    main 42885593888 / 42885592138 (+ CodeQL 42983657096).
  - #98 4e27df61 -> 34c3ab30 2026-11-12T01:24:57Z; PR 42974761411 /
    42974758546; main 43134359902 / 43134358581. Also release.yml
    43157568393 on 34c3ab30 CANCELLED (go1.26.8, recorded at top).
  - #99 98753cfc -> 7681c53d 04:55:16Z; PR 43142155673 / 43142151742;
    main 43157910972 / 43157910342.
  - #100 41553633 -> 54303400 14:02:17Z; PR 43164946125 / 43164943556;
    main 43233086778 / 43233083625.
  - #101 3cd70a0c -> aecf8456 14:59:20Z; PR 43233742236 / 43233730684;
    main 43242919979 / 43242918626; release.yml 43259400038 SUCCESS ->
    v0.2.14 published (see BW-GO-2026-6859 at top).
  - #102 8a11ac3c -> 7a8f7327 18:07:29Z; PR 43247068297 (attempt 2 after
    the QEMU speech-entry race) / 43247063863; main 43276552410 /
    43276551623.
- Open code-scanning alerts on refs/heads/main: 0 (api, 2026-11-14).
- Fix branch fix/gtk-done-rebuild-focus-20261113: origin = 3d04f6a7, local
  clean and tracking it, 0 PRs, 0 runs. Counts already recorded in
  BW-DONE-REBUILD-FOCUS-20261112 (D1/D2 runtime 7 failed/3 passed on main
  src; fix 10/10; wide 79 files main 2148/1 vs fix 2158/1, same failure).
  SUPERSEDED (re-check 2026-11-14 17:55Z): that branch became PR #103,
  merged as ec648899 with all PR and post-merge checks green (see
  BW-DONE-REBUILD-FOCUS-20261112).
- GAP FOUND AND FIXED IN THIS RECORD: BW-GO-2026-6859 heading said "PR
  OPEN" (also on origin/main's copy) though #101 merged and 0.2.14 is
  published; heading and a verify bullet updated here (local, not pushed).
  origin/main's copy stays stale until the next docs push (Jack's call /
  next work item).
- STILL UNVERIFIED:
  - Notion itself: no Notion connector in this session (ToolSearch: only
    a Claude Docs "notion" export format). Ready-to-paste notes:
    C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\notion-notes-20261114.md
    OWNER: the supervising agent with its signed-in Notion connector (as
    on 2026-11-09), or Jack.
  - The built desktop-build.json inside the 0.2.14 image (go1.26.11):
    indirect only; a direct read needs the ~0.9 GB ISO/IMG download (C:
    ~11 GB free; not done) - OWNER: Mac / any host with space.
    RESOLVED 2026-11-14 ~14:46Z: read directly from the published ISO by
    HTTP range requests (no download to disk), ISO stream hash matched the
    published sidecar; says go1.26.11. See BW-GO-2026-6859 at top.
  - Hosted CI for 3d04f6a7: none (branch push starts no run); needs a PR
    - JACK'S DECISION, untouched.
    SUPERSEDED: PR #103 run 43554228658 and post-merge 43559494162 /
    CodeQL 43559493561 all SUCCESS.
- JACK DECISIONS, OPEN AND UNTOUCHED: (1) open a PR for
  fix/gtk-done-rebuild-focus-20261113 at 3d04f6a7; (2) harden the hosted
  QEMU BIOS speech/troubleshoot boot-entry race. Also seen, not in scope:
  open PR #93 (fix/security-audit-handoff-20261027), untouched.
  RE-CHECK 2026-11-14 17:55Z: (1) DONE (PR #103 opened and merged on
  Jack's approval). (2) still open, Jack's call. PR #93 still open,
  untouched. NEW open decision: merge PR #104 (see
  BW-REVIEW-PR99-103-20261114). DONE 18:25Z: merged as 93a7c9e9 on
  Jack's approval; post-merge ci.yml 43626527611 + CodeQL 43626527284 green.
- Notion sweep status (17:55Z): still not posted (no Notion connector in
  this session); paste-ready updates refreshed in
  C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\notion-notes-20261114.md
  section "READY TO POST (2026-11-14 17:55Z)".

## BW-REVIEW-PR99-103-20261114 — DONE; D3 FIX PR #104 MERGED AS 93a7c9e9 2026-11-14, ALL PR AND POST-MERGE CHECKS GREEN

- Date/author: 2026-11-14 ~15:00-16:00Z / Claude (WIN), 9:22 AM CST pass.
  Scope: merged PRs 99-103 reviewed against main ec648899 (origin main
  unchanged). Report-only except D3. No PR, no push, no hosted CI, no
  full suite.
- WSL probe: `wsl.exe -d BeamoComboQualification-20261001 -u beamo-qual`
  answered in 0.29 s (kernel 6.6.87.2, / 746 GB free inside the distro).
- PR 99 (7681c53d, test-only): slow sound discovery proved by cause
  (worker thread id, held Event, ticket still pending after tick). Clean.
- PR 100 (54303400, test-only): Orca nudges only after 1.5 s of quiet
  log, max 2. Clean.
- PR 101 (aecf8456): every non-doc Go pin is 1.26.11 (ci.yml setup-go +
  GOVERSION check, desktop/go.mod, build_desktop.py GO_VERSION,
  fetch-ci-go.sh); dev.py doctor reads desktop/go.mod; fetch-ci-go.sh
  checksum 9849f4e0...c710ec equals go.dev's published sha256 for
  go1.26.11.linux-amd64.tar.gz. Old 1.26.8 only in historical docs. Clean.
- PR 102 (7a8f7327, test-only): still consistent with ec648899's render
  (instance-level render wrap). Clean.
- PR 103 (ec648899): independent subagent review (unanchored; I wrote
  PR 103) + my verification:
  - D3 CONFIRMED (runtime, WSL Xvfb 72 DPI, ec648899 src sha
    7ba28b61...): on Done, Help & settings open, Keyboard shortcuts
    section expanded, focus on its text; a report-USB rebuild reopens the
    menu but the section comes back COLLAPSED and focus goes to its header
    (probe: before (menu, expanded, focus_on_text)=(True,True,True); after
    menu_visible True, shortcuts_expanded False, focus_is_header True,
    text_visible False). Cause: _expanders(self.window) walks
    get_children(); GTK3 popovers are not window children.
  - P-A (menu just closed with Esc/F10/Close could reopen if GTK keeps it
    visible during the close animation): NOT REPRODUCED. Probe with
    gtk-enable-animations=True: popover.get_visible() is False right after
    popdown(); rebuild at 0/20/60/120/250 ms never reopened it. May differ
    under a compositor; not shown on the kiosk. No change made.
  - Test-gap notes (no action): test_help_menu_closed_just_before_rebuild
    and the closed-stays-closed tests pass with the fix reverted (guards
    only); no test pins _help_leaving; source-order test is textual.
- D3 FIX (LOCAL ONLY): worktree
  C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-done-focus-20261113, branch
  fix/gtk-help-shortcuts-rebuild-20261114 from ec648899 (no upstream).
  render() also records open menu sections and whether focus was inside
  one when keep_menu is set; new _reopen_help_sections() reopens them and
  returns focus to the text after _show_help_menu(keep_menu). Tests:
  test_open_shortcuts_section_stays_open[True/False] + closed shortcuts
  stays closed assertion. accessible_wizard.py sha 6176077b...bdd43.
  - New tests on ec648899 src: 2 failed / 10 passed (both new fail).
  - On fix: test_gtk_done_rebuild_place + probes 18/18 passed; probe P1
    after = expanded True, focus on text, text visible.
  - ruff clean; mypy file errors identical to main (2, gi stubs).
  - Wide 80-file UI run: see result bullet below.
- [SUPERSEDED 15:53Z: pushed and opened as PR #104, see below]
  NEXT ACTION / BLOCKER: Jack's decision whether to open a PR for
  fix/gtk-help-shortcuts-rebuild-20261114 (push + PR start hosted CI).
  Not pushed. Probe file tests/test_zz_review_probe_20261114.py exists
  only in the WSL scratch tree (not in git).
- Wide 80-file UI run on the fix (15:32-15:43Z, tag
  shortcuts-fix-wide-20261114, src 6176077b..., test 447ce870...): 2160
  passed, 1 failed vs baseline s5b-fix-wide (ec648899-identical src) 2158
  passed, 1 failed. Only difference: the 2 new tests. Same single failure
  test_compat_story::test_iso_builder_copies_then_injects_helper (git
  check-ignore in a non-git tar copy; pre-existing).
- Committed LOCALLY as 5dcfa3f9 on fix/gtk-help-shortcuts-rebuild-20261114
  (parent ec648899). NOT pushed, no PR, no hosted CI. [SUPERSEDED 15:53Z:
  pushed once, PR #104; remaining Jack item is now the MERGE of #104.]
- Verification backlog: no agent-actionable item remains. Remaining items
  belong to others: Jack (PR for 5dcfa3f9; QEMU speech boot-entry race
  hardening; docs push of this record), supervising agent (Notion posting
  from agent-tasks-20261108\notion-notes-20261114.md).
- 2026-11-14 ~15:53Z (9:52 AM CST pass, Jack approved one push + open
  PR, NOT merge): pushed 5dcfa3f9 once to
  origin/fix/gtk-help-shortcuts-rebuild-20261114 (local branch now tracks
  it) and opened PR #104
  https://github.com/BeamoTech/beamo-wipe/pull/104 (base main ec648899,
  MERGEABLE). Hosted runs on head 5dcfa3f9: ci.yml "Beamo Wipe CI"
  pull_request 43612558330 (Windows launcher tests + Linux image gate +
  CI gate) and CodeQL 43612554836, both in progress at 15:53Z.
  NEXT: collect both results (Linux gate ~1 h); if all green, merging
  needs a SEPARATE Jack approval. If a job fails: failed-job-only rerun
  once at most, per standing rule.
- 2026-11-14 16:26Z (10:25 AM CST pass): PR #104 head still 5dcfa3f9,
  OPEN, not merged. CodeQL 43612554836 COMPLETED SUCCESS (actions, go,
  javascript-typescript, python; 15:53:06-15:54:24Z). ci.yml 43612558330
  attempt 1 IN PROGRESS: Windows launcher tests SUCCESS
  (15:53:41-15:54:47Z); Linux image gate in progress since 15:53:10Z (~33
  min in; usually ~1 h); CI gate waits on it. No failed job, so no rerun.
  WSL: answered in 0.6 s as beamo-qual; only distro listed, Running. The
  kernel load average read 1907/1897/1871 on 2 vCPUs, but inside the
  distro only ~8 processes exist (init etime 00:48, so the distro instance
  had just started), 4.7 GB RAM available, nothing of mine running. The
  load is not visible from the distro namespace; source unknown, not
  investigated, nothing changed.
  NEXT: collect ci.yml 43612558330 final result; merge needs separate
  Jack approval.
- 2026-11-14 16:55Z (10:54 AM CST pass) FINAL PR CHECKS, from live run
  data (gh run view), matching the PR panel: ci.yml 43612558330 attempt 1
  COMPLETED SUCCESS on 5dcfa3f9 - Windows launcher tests SUCCESS
  (15:53:41-15:54:47Z), Linux image gate SUCCESS (15:53:10-16:47:55Z),
  CI gate SUCCESS (16:48:02-16:48:07Z). CodeQL 43612554836 SUCCESS (all
  4 analyses). No reruns. PR #104 OPEN, head 5dcfa3f9, MERGEABLE/CLEAN;
  main still ec648899. NOT MERGED - merge needs Jack's separate approval.
  WSL: answered in 2.6 s as beamo-qual; kernel loadavg 1984/1974/1946,
  5575 tasks kernel-wide (cause outside the distro, still not
  investigated).
- 2026-11-14 17:53-17:58Z (11:53 AM CST pass), live re-verify: PR #104
  OPEN, head 5dcfa3f985dc... (= origin branch), MERGEABLE/CLEAN, review
  decision none; statusCheckRollup 8/8 COMPLETED/SUCCESS; ci.yml
  43612558330 and CodeQL 43612554836 still completed/success attempt 1;
  no new runs on the head. main still ec648899. Open PRs: #104, #93.
  NOT MERGED (needs Jack's separate approval).
- WSL BLOCKER (NEW, 17:53Z): `wsl.exe -d BeamoComboQualification-20261001
  -u beamo-qual -e sh -c ...` hit a 60 s timeout; retry at 17:54:31Z
  failed after 38 s with "Wsl/Service/CreateInstance/HCS_E_CONNECTION_TIMEOUT"
  ("a response was not received from the virtual machine or container");
  `wsl -l -v` now shows the distro STOPPED. Host side (read-only):
  vmmemWSL pid 22472 alive, 3142 MB working set; vmcompute, vmwp,
  wslservice running; C: 13.74 GB free; host RAM 4.4 of 15.8 GB free;
  no Hyper-V-Compute-Admin events in the last 2 h. Preceded by the kernel
  load average climbing 1871 -> 1984 (5575 tasks) from 16:26Z. Same
  class as the 2026-11-13 outage. NOT restarted: wsl --shutdown /
  service restart need elevation (UAC) - OWNER: Jack / Sync runbook. No
  WSL command was run beyond the 3 probes above.
- Second-pass re-read of the PR #104 diff (5dcfa3f9): no new defect.
  menu_inside is False when focus is on an item itself or the menu's
  Close button (keep_menu ""); an expanded shortcuts section with focus on
  another item reopens expanded with focus on that item. Observation, no
  change: when a STAYS_OPEN item (text size, sounds) is activated, the
  _help_reopen path rebuilds the menu and an expanded shortcuts section
  collapses; pre-existing #175 behaviour (also before #103), focus stays
  on the activated item.
- WSL scratch tree state (for the next run): bw-linux-20261107/dec =
  ec648899 + 5dcfa3f9's accessible_wizard.py and
  test_gtk_done_rebuild_place.py + probe tests/test_zz_review_probe_20261114.py
  (not in git). Restore main bytes before using it as a main baseline.
- 2026-11-14 18:22Z (12:21 PM CST pass):
  - PR #102 outcome (live gh): MERGED 2026-11-12T18:07:29Z by jallieson;
    head 8a11ac3c0aa0... (test/gtk-report-usb-first-answer-20261112);
    merge commit 7a8f732791f6... (matches BW-USB-FIRST-ANSWER-20261112).
  - PR #104 before merge: OPEN, head 5dcfa3f9, MERGEABLE/CLEAN, 8/8
    checks SUCCESS, ci.yml 43612558330 and CodeQL 43612554836 attempt 1;
    main ec648899.
  - WSL still DOWN: probe at 18:22:20Z failed after 42 s with
    HCS_E_CONNECTION_TIMEOUT; distro Stopped. Not restarted (UAC; Jack /
    Sync runbook). So the PR #104 second-pass review had no runtime half.
  - PR #104 SECOND-PASS REVIEW (5dcfa3f9), report-only:
    - ruff (CI command `ruff check src/beamo_wipe tests` + the S-rule
      pass) clean, ruff 0.9.2 in the Windows venv
      C:\Users\USERNAME\dev\BeamoTech\.venv-qr127-20261101; mypy 2.1.0
      `--platform linux --ignore-missing-imports src/beamo_wipe`: "no issues
      found in 61 source files" on 5dcfa3f9 and on ec648899 (same).
    - Independent subagent review (I wrote #104): NO CONFIRMED DEFECT.
      Checked every focus case (item, shortcuts text, Close/no focus ->
      first item, another item with shortcuts expanded, disabled label),
      _help_activate/_help_leaving path (new branch never runs there),
      generation/closed handler, Done->other screen, stand-in Gtk (new
      isinstance only reachable after _expanders' existing one). Both
      new tests fail without the fix.
    - Unconfirmed (not fixed): Orca may hear "Keyboard shortcuts,
      collapsed" then "expanded" before the text, because
      _show_help_menu focuses the collapsed header before
      _reopen_help_sections expands it (Technical details expands before
      focusing). Needs a real Orca run to judge; candidate polish only.
    - Test gaps (no action): no test for shortcuts expanded + focus on
      another item / Close / disabled label; source-order test does not
      cover _reopen_help_sections.
    - VERDICT: no genuine defect remains; nothing changed locally.
  - MERGE (Jack approved 2026-11-14 ~12:24 PM CST, "merge it now"): `gh
    pr merge 104 --merge --match-head-commit 5dcfa3f9...` -> MERGED
    2026-11-14T18:25:30Z (merged-by shows jallieson, the gh account),
    merge commit 93a7c9e9a7fe7887705d55b72f1e84b9695edfa8; origin main =
    93a7c9e9. Post-merge runs: ci.yml push 43626527611 and CodeQL
    43626527284, both in progress at 18:26Z.
    NEXT: collect both results (Linux gate ~55 min); if a job fails,
    failed-job-only rerun once. Then item BW-REVIEW-PR99-103-20261114 and
    D3 are DONE.
- 2026-11-14 18:52Z (12:48 PM CST pass), live: main = 93a7c9e9.
  CodeQL 43626527284 COMPLETED SUCCESS attempt 1 - actions
  (18:25:37-18:26:26Z), javascript-typescript (-18:26:53Z), go
  (18:25:36-18:26:48Z), python (-18:29:04Z). ci.yml 43626527611 attempt
  1 IN PROGRESS: Windows launcher tests SUCCESS (18:25:51-18:26:54Z);
  Linux image gate in progress since 18:25:38Z (~27 min; ~55 min usual);
  CI gate waits on it. No failed job, no rerun. Background `gh run watch`
  (task brwxkgk4g) still waiting on 43626527611.
  WSL: still DOWN - distro Stopped; probe 18:52:34Z failed with the same
  Wsl/Service/CreateInstance/HCS_E_CONNECTION_TIMEOUT (60 s here). Not
  restarted (UAC; Jack / Sync runbook).
- 2026-11-14 19:21Z FINAL (post-merge, live gh): ci.yml push 43626527611
  on 93a7c9e9 attempt 1 COMPLETED SUCCESS - Windows launcher tests
  (18:25:51-18:26:54Z), Linux image gate (18:25:38-19:20:05Z), CI gate
  (19:20:11-19:20:16Z). CodeQL 43626527284 COMPLETED SUCCESS (4/4
  analyses, 18:25:36-18:29:04Z). No reruns. Open code-scanning alerts on
  main: 0. main = 93a7c9e9. PR #104 POST-MERGE RECORD CLOSED; D3 DONE;
  item BW-REVIEW-PR99-103-20261114 DONE.
- Open after this item (owners elsewhere): unconfirmed Orca
  "collapsed/expanded" chatter when the shortcuts section is restored
  (candidate polish, needs a real Orca run - Jack decides if wanted);
  WSL outage since 17:53Z (elevated restart: Jack / Sync runbook); QEMU
  speech boot-entry race hardening (Jack); docs push of this record to
  main (Jack); Notion posting (supervising agent / Jack); PR #93
  (untouched, out of scope). Local branches fix/gtk-done-rebuild-focus-
  20261113 and fix/gtk-help-shortcuts-rebuild-20261114 are merged; left
  in place (no cleanup requested).
- 2026-11-14 19:22:56Z (1:22 PM CST pass) WSL re-check: distro Stopped;
  probe failed at 19:23:56Z (60 s) with
  Wsl/Service/CreateInstance/HCS_E_CONNECTION_TIMEOUT, exit 127.
  BLOCKED ON WIN WSL - owner Jack / host-side elevated WSL restart. The
  queued second-pass deep review of the settled release code waits on
  it. PRs 102 and 104 are settled (merged, green); no new merges.
- 2026-11-14 20:22:38Z (2:21 PM CST pass) WSL re-probe, no restart
  attempted: `wsl -l -v` printed nothing within 30 s; the beamo-qual
  probe printed nothing and hit the 90 s bound at 20:24:09Z (exit 124).
  Worse than earlier (no HCS error returned). Still BLOCKED ON WIN WSL -
  owner Jack / host restart. main still 93a7c9e9.
  WSL-independent backlog: two stale sections of
  agent-tasks-20261108\notion-notes-20261114.md ("In progress", and the
  15:45Z "Second-pass review" saying PRs 103/104 await a PR) relabelled
  "SUPERSEDED - DO NOT POST"; the READY TO POST block is current. No
  other WSL-independent verification item remains; the queued deep
  review of the settled release code needs WSL.
- 2026-11-14 21:35:25Z (3:35 PM CST pass) WSL re-probe, no restart
  attempted: `wsl -l -v` printed nothing and hit the 30 s bound at
  21:35:56Z (exit 124); the beamo-qual probe printed nothing and hit the
  90 s bound at 21:37:26Z (exit 124). Same hang as 20:22Z. Still BLOCKED
  ON WIN WSL - owner Jack / host-side elevated WSL restart. main still
  93a7c9e9 (ls-remote). Notion notes row 7 (WSL) updated with the latest
  probe time. No other WSL-independent verification item remains; the
  queued deep review of the settled release code needs WSL.
- 2026-11-14 22:27:27Z (4:27 PM CST pass) WSL re-probe, no restart
  attempted: `wsl -l -v` printed nothing and hit the 30 s bound at
  22:27:58Z (exit 124); the beamo-qual probe printed nothing and hit the
  90 s bound at 22:29:28Z (exit 124). Same hang as 20:22Z and 21:35Z.
  Still BLOCKED ON WIN WSL - owner Jack / host-side elevated WSL restart.
  main still 93a7c9e9 (ls-remote). No WSL-independent verification item
  remains; the queued deep review of the settled release code needs WSL.
- 2026-11-14 23:23:50Z (5:23 PM CST pass) WSL re-probe, no restart
  attempted: `wsl -l -v` printed nothing and hit the 30 s bound at
  23:24:20Z (exit 124); the beamo-qual probe printed nothing and hit the
  90 s bound at 23:25:51Z (exit 124). Same hang since 20:22Z. Still
  BLOCKED ON WIN WSL - owner Jack / host-side elevated WSL restart. main
  still 93a7c9e9 (ls-remote). No WSL-independent verification item
  remains; the queued deep review of the settled release code needs WSL.
- 2026-11-14 23:54Z (5:54 PM CST pass) post-merge verify only, WSL not
  probed (as instructed): main = 93a7c9e9. PRs #102 (7a8f7327), #103
  (ec648899), #104 (93a7c9e9) MERGED, every check SUCCESS. Latest merge
  still #104 at 18:25:30Z (no new merges). Main runs on 93a7c9e9: ci.yml
  43626527611 and CodeQL 43626527284 success; 0 open code-scanning
  alerts. Open PRs: 1, not 0 - #93 (opened 2026-10-27, "safety: harden
  audit boundaries and preserve resumable verification"), long-standing,
  untouched, out of scope. Second-pass review stays parked on WIN WSL
  (owner Jack / host restart). No WSL-independent item remains.
- 2026-11-15 00:32Z (6:32 PM CST pass) post-merge verify only, WSL not
  probed: unchanged since 23:54Z. main = 93a7c9e9; #102/#103/#104 MERGED,
  8/8 checks SUCCESS each; latest merge still #104 (18:25:30Z); open PRs:
  #93 only (last updated 2026-10-27, head bf2b4909, untouched); main
  ci.yml 43626527611 and CodeQL 43626527284 success; 0 open alerts.
  Second-pass review parked on WIN WSL (Jack / host). No WSL-independent
  item remains.
- 2026-11-15 01:05Z (7:04 PM CST pass) post-merge verify + records step,
  WSL not probed: unchanged since 00:32Z. main = 93a7c9e9; #102 (7a8f7327),
  #103 (ec648899), #104 (93a7c9e9) MERGED, 8/8 checks SUCCESS each;
  latest merge still #104 (18:25:30Z); open PRs: #93 only (updated
  2026-10-27, head bf2b4909, untouched); main ci.yml 43626527611 and
  CodeQL 43626527284 success; 0 open alerts.
  Records: notion-notes row 2 (PR #104) already read Status Done with
  both post-merge runs; READY TO POST header now notes this re-check.
  Flipped two stale NEXT lines in BW-DONE-REBUILD-FOCUS-20261112 (open
  a PR; run GTK tests then push) to SUPERSEDED - both conditions met by
  PR #103. No other record has a met-but-unflipped condition; still open
  by design: Notion posting (no connector), QEMU race hardening and the
  docs push (Jack), second-pass review (parked on WIN WSL, Jack/host).

## BW-DEEP-REVIEW-PREP-93a7c9e9-20261115 — Prep pack for the second-pass deep review of main 93a7c9e9 (DONE 2026-11-15 05:39Z; RUNTIME HALF RUN AFTER WSL RESTORED; NO DEFECT; NO PUSH)

- 2026-11-15 ~02:00Z (7:57 PM CST pass), Claude (Opus 5.5). WSL not
  probed, no UAC, no merge, no push, no Notion post. Source read from
  worktree beamo-wipe-done-focus-20261113 (HEAD 5dcfa3f9); tree of
  93a7c9e9 == tree of 5dcfa3f9 (cf8247a4), so its bytes are main's.
- SCOPE (merged PRs; diffs are merge^1..merge):
  - #102 7a8f7327: tests/test_gtk_report_usb_first_answer.py (+237, new)
    and this record. No src change.
  - #103 ec648899: src/beamo_wipe/ui/accessible_wizard.py (+70/-4:
    _widget_text takes Gtk.Expander; _find_by_text skips hidden subtrees
    (l.122); new _expanders (l.144); render() captures open expanders and
    the open Help item (l.590-610) and restores them (l.1362-1392);
    _open_help_key (l.1511); _help_activate sets _help_leaving (l.1550));
    tests/test_gtk_done_rebuild_place.py (+269, new).
  - #104 93a7c9e9: accessible_wizard.py +27 (menu_sections/menu_inside
    capture l.592-610; call l.1392; _reopen_help_sections l.1496);
    tests/test_gtk_done_rebuild_place.py +34.
- WINDOWS-SIDE CHECKS RUN NOW (venv .venv-qr127-20261101, ruff 0.9.2,
  mypy 2.1.0 = CI pins; scripts/ci-hosted.sh l.125-129 commands):
  `ruff check src/beamo_wipe tests` PASS; S-rule pass on src PASS and on
  tests PASS; `mypy --ignore-missing-imports --platform linux
  src/beamo_wipe` "no issues found in 61 source files" (2 informational
  annotation-unchecked notes, l.592 and l.612 in untyped render()). Worktree
  still clean after the runs.
- READ-ONLY RE-READ OF THE PR 104 DIFF: NO DEFECT.
  - menu_inside (l.610) is True only when focus sits under the item but
    not on it, i.e. on the shortcuts text; on the header it is False, so
    the header keeps focus. keep_menu "" (focus on title / Close) gives
    False, so sections reopen without moving focus.
  - Order is safe: _show_help_menu focuses the header, then set_expanded
    fires _fold's notify::expanded handler (l.211-213) synchronously, so
    the child is visible before child.grab_focus(). The text label is
    can_focus (l.1440).
  - Keys come from the old _help_items and are looked up in the new dict
    built by _help_menu_button (l.1432-1461), so no destroyed widget is
    touched after the rebuild.
  - SHORTCUTS is in help_menu.STAYS_OPEN (help_menu.py l.32), but in GTK
    the shortcuts item is an Expander with no clicked handler, so
    _help_activate never runs for it; no _help_reopen path for it.
  - Known, not new: if text size / sounds / high contrast is activated
    while the shortcuts section is open, the #175 _help_reopen branch
    (l.1387-1389) reopens the menu on that item with the section
    collapsed (pre-existing #175 behaviour, recorded 2026-11-14, Jack's
    call). Unconfirmed Orca "collapsed/expanded" chatter on restore needs
    a real Orca run (not available in WSL; stays NOT TESTED).
- RUNTIME HALF - RUN WHEN WSL ANSWERS (one pytest session at a time):
  1. Preflight (Git Bash, MSYS_NO_PATHCONV=1): C: free >= 12 GB (do not
     delete to make room); `timeout 30 wsl.exe -d
     BeamoComboQualification-20261001 -u beamo-qual -e sh -c 'cat
     /proc/loadavg; df -h /home; free -g'`. If loadavg is in the
     hundreds or more, stop early (outage warning sign).
  2. Tree check: dec tree (bw-linux-20261107/dec) holds ec648899 + the
     two 5dcfa3f9 files = main's bytes, plus the untracked probe
     tests/test_zz_review_probe_20261114.py. Make a sha256 manifest of
     `git archive 93a7c9e9 src tests pyproject.toml` extracted into the
     scratchpad, pipe it in and run `sha256sum -c --quiet` in dec; expect
     no mismatch. Pass `--ignore=tests/test_zz_review_probe_20261114.py`
     to every run (rm inside WSL was refused by the safety check earlier).
  3. Focused (tag deep-focused-93a7c9e9): `BW_TREE=$R/dec sh $R/hrun.sh
     deep-focused-93a7c9e9 --ignore=tests/test_zz_review_probe_20261114.py
     tests/test_gtk_done_rebuild_place.py
     tests/test_gtk_report_usb_first_answer.py tests/test_help_menu_175.py
     tests/test_gtk_collapsed_expander_focus.py
     tests/test_report_panel_135.py` (R=/home/beamo-qual/bw-linux-20261107).
     Expect all pass (rebuild_place 12/12).
  4. Wide (tag deep-wide-93a7c9e9): the 80-file list in scratchpad
     stage/wide-shortcuts.sh, same --ignore. Baseline: 2160 passed / 1
     failed, the one failure
     test_compat_story::test_iso_builder_copies_then_injects_helper
     (git check-ignore in a non-git copy). Any other FAILED line is a
     finding; re-run it once alone before calling it a defect.
  5. Reverse mutants (swap one file into dec, run rebuild_place, restore
     main's file by tar, re-check sha): (a) drop the l.1392 call -> both
     test_open_shortcuts_section_stays_open cases fail; (b) force
     menu_inside False -> the inside=True case fails; (c) drop
     _find_by_text's visibility skip (l.131) -> a PR 103 collapsed-
     expander test fails. A mutant that still passes = test gap.
  6. Runtime probes (Xvfb 72 DPI, private XDG): rebuild with the
     shortcuts section open and focus on text / header / Close; rebuild
     during the menu's close animation (0-250 ms); text size activated
     with shortcuts open (confirm the known #175 collapse only).
- EVIDENCE TO COLLECT: preflight output with UTC times; manifest check
  result; out/status.txt START/END lines and exit per tag; per-tag
  `^PASSED` / `^FAILED` counts from out/<tag>.log (-rA, not -q); full
  FAILED lines; mutant results; probe outputs; dec sha256 restored to
  main after mutants. Report-only; a genuine defect gets a local fix and
  one batched push only, PR/merge Jack's call.
- NEXT: when WSL answers (Jack / host restart), run steps 1-6 and record
  results here. Until then: PARKED ON WIN WSL.
- 2026-11-15 02:09-02:20Z WSL elevated restart (Jack un-parked it, at
  WIN): prompt 1 fired 02:09:02Z, UAC timed out unanswered 02:11:09Z.
  Prompt 2 fired 02:14:52Z, Jack approved (elevated=True 02:15:00Z);
  `Restart-Service WSLService -Force` did not finish in 180 s; service
  WSLService stuck StopPending (pid 60788) through 02:20:14Z; vmwp 24152 /
  vmmemWSL 22472 still up. Two wsl.exe (35424, 64044) started 02:18:19Z,
  not mine. Log: scratchpad wsl-restart\restart-wslservice.log. NEXT
  (needs Jack's OK - ends a non-owned system process by PID): elevated
  scratchpad wsl-restart\finish-stuck-wslservice.ps1 -ExpectedPid 60788
  (ends only that PID if still StopPending, then Start-Service). Host not
  restarted.
- 2026-11-15 03:00Z (8:59 PM CST pass), no UAC fired, Jack not asked,
  nothing marked in Notion. WSL read-only: WSLService still Stop Pending,
  pid 60788 (wslservice) alive; vmwp 24152 / vmmemWSL 22472 up; wsl.exe
  53920 + 60792 started 03:00:02Z (not mine; same hh:00 pattern as
  02:18Z). Bounded probe 03:00:42Z hit 20 s, exit 124. Third-prompt
  proposal (finish-stuck-wslservice.ps1 -ExpectedPid 60788) PARKED.
  Fallback done: merge records for #102/#103/#104 reconciled live (merge
  commits, parents, first-parent ancestry, PR and post-merge ci.yml +
  CodeQL run IDs, every job success, PR #102 CI attempt 2 only) - all
  match this record and notion-notes; no correction needed. PR #104
  Notion verify-and-mark evidence pack written (NOT MARKED):
  C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\notion-pr104-evidence-20261115.md
- 2026-11-15 04:23Z (10:23 PM CST pass), no UAC, no WSL restart or
  probe, Jack not asked. Live: main 93a7c9e9; #102/#103/#104 MERGED 8/8
  SUCCESS each; latest merge #104; open PRs #93 only; no new workflow
  runs since 03:00Z; 0 open alerts; notion-pr104-evidence-20261115.md
  unchanged since 03:02Z, NOT MARKED. Unchanged since the 9:02 PM pass.
  Notion sweep prep: notion-notes row 7 (WSL) updated with the 02:14Z
  restart attempt and Stop Pending state (as last read 03:00Z); row 2
  now points to the evidence pack. Nothing posted.
- 2026-11-15 05:06:58Z third UAC prompt (Jack approved firing it, at WIN,
  ~11:05 PM CST): Jack's Yes REGISTERED - finish-stuck-wslservice.log:
  23:07:05.14-06:00 "before pid=60788 state=Stop Pending expected=60788";
  23:07:05.20 "stopped pid 60788"; 23:07:07.29 "after kill status=Stopped";
  23:07:07.61 "start requested"; 23:07:08.10 "final pid=44696
  state=Running". 05:07:16Z: WSLService Running pid 44696, pid 60788
  gone; old vmwp 24152 / vmmemWSL 22472 gone. Probe 05:07:23Z answered
  "ok" at 05:07:41Z (exit 0); loadavg 0.53, 7 GB RAM free, /home 746 GB
  free. C: 11.7 GB free (runs use tmpfs /tmp; only small logs written).
  WSL OUTAGE (17:53Z Nov 14 - 05:07Z Nov 15) RESOLVED. Host not restarted.
- 05:08Z PR #104 Notion re-check commands (evidence pack): main
  93a7c9e9; #104 MERGED merge 93a7c9e9 head 5dcfa3f9; 43626527611
  success [3/3 success]; 43626527284 success [4/4 success]; alerts 0.
  All match. Notion still NOT MARKED (no connector here).
- 05:08Z deep review step 2: manifest of `git archive 93a7c9e9 src tests
  pyproject.toml` (845 files) `sha256sum -c` in dec: exit 0, all match.
  Extras: tests/test_zz_review_probe_20261114.py (--ignore'd) + 58
  __pycache__ files (neutralised with PYTHONPYCACHEPREFIX=/tmp/pyc).
  Step 3 focused run started (tag deep-focused-93a7c9e9).
- 05:11Z step 3 focused (deep-focused-93a7c9e9, 05:09:12-05:11:23Z,
  rc=0): 177 passed / 0 failed / 0 error / 0 skipped.
- 05:25Z (11:24 PM CST check): WSLService Running pid 44696; pid 60788
  gone; WSL probe 05:25:06Z answered ok (loadavg 0.96). Step 4 wide
  (deep-wide-93a7c9e9) started 05:11:35Z, at 49% at 05:25Z; one F so far
  at ~23% (expected position of the known test_compat_story failure;
  confirm at END). Mutant script ready: scratchpad
  stage\run-mutants.sh (a: drop l.1392 call; b: menu_inside=False;
  c: drop _find_by_text visibility skip l.131-132), runs after wide ends,
  restores main's file and re-checks the 845-file manifest.
- 05:37Z step 4 wide (deep-wide-93a7c9e9, 05:11:35-05:37:09Z, rc=1):
  2160 passed / 1 failed / 0 error / 0 skipped. Only failure:
  test_compat_story::test_iso_builder_copies_then_injects_helper (known
  non-git-copy failure). Identical to the PR 104 fix run (2160/1).
- 05:37-05:38Z step 5 reverse mutants (tests/test_gtk_done_rebuild_place.py;
  c also test_gtk_collapsed_expander_focus.py), each restored to main and
  sha-checked after:
  (a) drop l.1392 _reopen_help_sections call: 10 passed / 2 FAILED -
      test_open_shortcuts_section_stays_open[True] and [False]. CAUGHT.
  (b) menu_inside = False: 11 passed / 1 FAILED - [True]. CAUGHT.
  (c) drop _find_by_text visibility skip l.131-132: 21 passed / 1 FAILED -
      test_find_by_text_skips_hidden_content. CAUGHT.
  Final 845-file manifest sha256 -c on dec: exit 0 (main bytes restored).
- 05:39Z step 6 runtime probes (deep-probe-93a7c9e9, 7 passed; the probe
  file tests/test_zz_review_probe_20261114.py was overwritten in place
  with the 2026-11-15 probe; still untracked, still --ignore'd):
  P3 focus on Close with shortcuts open -> after rebuild menu open,
     section stays expanded and visible, focus goes to the FIRST menu item
     (Button), not Close. By design (_open_help_key returns "" for focus
     outside items -> first item; PR #103 docstring). Candidate polish
     only (an Orca user on Close moves to the first item) - Jack decides.
  P4 text size activated with shortcuts open -> menu reopens on text size,
     section COLLAPSED. Confirms the known pre-existing #175 behaviour.
  P5 rebuild 0/20/60/120/250 ms into the menu's close -> popover hidden
     at popdown, never reopened, focus on the MenuButton. No reopen bug.
  Focus-on-text and focus-on-header cases are covered by the merged
  tests (focused run 177/0).
- RESULT: runtime half of the second-pass review of main 93a7c9e9: NO
  GENUINE DEFECT. No fix, no commit, no push, no PR. Still open, owned
  elsewhere: P3 / P4 / Orca chatter polish (Jack decides; Orca chatter
  needs a real Orca run, NOT TESTED); QEMU race hardening (Jack); Notion
  posting (no connector here; evidence pack re-checked 05:08Z); docs push
  of this record (Jack).
- 2026-11-15 06:22Z (12:22 AM CST pass), no UAC, no WSL restart, no
  Notion marking. Live: main 93a7c9e9 (did not move; no main runs since
  the 93a7c9e9 pair). #102 MERGED 2026-11-12T18:07:29Z as 7a8f7327
  (head 8a11ac3c); #104 MERGED 2026-11-14T18:25:30Z as 93a7c9e9 (head
  5dcfa3f9). Post-merge: 7a8f7327 ci.yml 43276552410 attempt 1 success
  3/3, CodeQL 43276551623 success 4/4; 93a7c9e9 ci.yml 43626527611
  attempt 1 success 3/3, CodeQL 43626527284 success 4/4. Open PRs #93
  only; 0 alerts. WSL probe 06:22:48Z ok (exit 0) BUT loadavg
  120.09/108.59/81.32 (444 tasks) and rising - same warning pattern
  that preceded the Nov 14 outage; nothing of mine running.
  Notion sweep for #102/#104: evidence ready (notion-notes READY TO POST
  rows 2 and 5 + Merged PRs #102 line; notion-pr104-evidence-20261115.md
  re-checked 05:08Z and again now - all match). NOT runnable here: no
  Notion connector in this session; posting needs the supervising
  agent's signed-in Notion session or Jack, and a go-ahead to mark.
- 2026-11-15 06:51Z (12:52 AM CST pass), non-WSL only (no probe, no UAC,
  no Notion marking): unchanged since 06:22Z. main 93a7c9e9; #102
  7a8f7327 / #104 93a7c9e9 MERGED; post-merge 43276552410, 43276551623,
  43626527611, 43626527284 all attempt 1 success, every job; 0 new main
  runs; open PRs #93 only; 0 alerts. Notion evidence files unchanged
  since 05:40Z and every live merge SHA / run ID appears in them - still
  match. Not marked.

## BW-PR93-REVIEW-20261115 — Read-only review of open PR #93 (REPORT-ONLY; NO REBASE, NO RERUN, NO CHANGE; RUNTIME PARTS NEED WSL; NEXT STEP JACK'S CALL)

- 2026-11-15 ~09:56-10:30Z (3:55 AM CST pass), Claude (Opus 5.5) + two
  independent read-only reviewer subagents. Read-only git object commands
  on worktree beamo-wipe-done-focus-20261113 (no worktree created, no
  checkout/fetch of PR refs, no file changed); gh API reads. Other agent's
  uncommitted work in C:\Users\USERNAME\dev\BeamoTech\beamo-wipe
  (fix/windows-development-setup-20261022) not touched.
- Live at 09:56Z: main 93a7c9e9; #102/#104 MERGED; #93 only open PR.
- PR #93 "safety: harden audit boundaries and preserve resumable
  verification" (jallieson, opened 2026-10-27, not draft, no review),
  branch fix/security-audit-handoff-20261027, base 58c677f7, head bf2b4909
  (commits 7f2f2a48, bf2b4909). 168 files +30564/-1156, no binaries: 63
  docs/evidence, 61 tests, 20 src, 11 developer_tests, 5 scripts, 2
  packaging/live, 2 desktop. 295 behind / 2 ahead of main.
- Checks (2026-10-27, never rerun): ci.yml 40433850969 Linux image gate +
  CI gate FAILED; Windows launcher tests + CodeQL 40433846351 (4/4) passed.
  CAUSE (gate log): main pytest session SEGFAULTED at 01:43:10Z during
  garbage collection in discover.py:1201 (_content_evidence), under
  tests/test_accessible_runtime.py:277
  (test_last_chance_enter_without_erase_focus_never_erases); tests.xml was
  never written, so check-gtk-test-results.py then raised
  FileNotFoundError '/proc/self/fd/3/tests.xml' (consequence only). The
  PR did NOT change ci_evidence.py's pinned-junit fd handling (earlier
  guess withdrawn). Segfault root cause needs a Linux/WSL reproduction.
- SAFETY-CRITICAL FILES: no defect.
  - safety.py l.785-854 (+ call l.873) _assert_local_nvme_subsystem:
    fallback when /sys/class/nvme/<ctrl>/transport is unreadable; checks
    every subsystem controller is PCIe, double scan, refuses on any
    error/change; fails closed; test tests/test_nvme_surviving_transport.py.
  - discover.py l.2165-2186, 2283-2343: raw whole disk with unexpected
    parent/PKNAME never listed; if boot itself -> no selectable disks,
    IDENTIFY_ERROR, boot_identified False; fails closed; test
    tests/test_raw_disk_ancestry_refusal.py. Minor: a skipped non-boot disk
    vanishes with no diagnostic.
  - nwipe_runner.py: argv/flags/--autonuke/--exclude/--force/boot and log
    guards untouched. Low, fails safe (CONFIRMED by reviewer): l.1734-1830
    / 1840-1905 a close() error after a good read returns "" so a real
    success reads as unverifiable, never a false pass. Pre-existing
    PLAUSIBLE: l.1569-1587 engine-fd close error after Popen raises from
    start() while nwipe runs (lock still held).
  - ci_evidence.py: no defect; minor PLAUSIBLE l.126-197 optional image
    unlinked mid-read reported as never present (inventory only).
- OTHER 16 FILES:
  - DECISION FOR JACK: wizard.py:1330 shutdown_still_safe now uses
    _session_store_busy() (l.1144, no longer checks store.invalid) instead
    of _new_session_store_blocked(); an INVALID evidence store no longer
    blocks poweroff (condition change verified by Claude). Reviewer: with
    no report requested, poweroff can proceed without the discard prompt
    the PR comment promises -> /tmp evidence lost (consequence not
    independently verified). Disks stay protected.
  - Low: wizard.py:2469/2478 brief "evidence failed" status on a save
    racing wipe end (cosmetic); session_recovery.py:193 leaked
    .recovery-<hex> temp (pre-existing); evidence.py:1021 a close error
    after successful fsync reports a good export as failed (fails safe);
    evidence.py:816 leftover hidden .tmp copy on the report USB may hold
    disk identity data (pre-existing).
  - Removed helpers (_require_nonempty, _int_text, _maybe_withhold,
    _kind_chip, _CheckRow._wraplength) have no callers; sound.
- REBASE CONFLICT MAP (base-line hunk overlap, 26 shared files):
  likely textual conflicts in tests/test_accessible_runtime.py (22),
  nwipe_runner.py (6), ui/accessible_wizard.py, tests/
  test_helper_boot_guidance.py, app.py, .ai/memory/unfinished-work.md;
  reviewer also rates ui/tk_wizard.py high. SAFETY-RELEVANT: main added
  self._target_fd to the "A wipe is already running" / cleanup guards and
  _reserve_target_under_lock / _release_wipe_lock handling (main l.~1486);
  PR rewrote the same blocks - a rebase MUST keep main's _target_fd checks.
  Main's completion-scan PRNG patterns vs PR re-indent: certain conflict
  (retained_bytes += len(raw) -> line_bytes). wizard.py: no hunk overlap
  but ~1,300 main lines changed - re-test after rebase. Other 20 shared
  files likely clean textually.
- SECRETS / PERSONAL DATA (added lines): no keys, tokens, passwords or
  service-account JSON; 2 emails are test fixtures (.invalid / example).
  REPO IS PUBLIC: PR adds the owner's Windows user path (C:/Users/<owner>)
  172 times (141 docs/evidence, 31 .ai/memory; main has 11) and the WIN
  machine hostname 6 times in docs/evidence/bug-audit-20261025-pass5/ and
  -pass7/verification.json (main has 0). PR branch already public;
  scrubbing before any merge is Jack's call.
- NEEDS WSL: segfault reproduction; runtime check of the wizard.py
  shutdown change; Linux tests before any push.
- NEXT (Jack decides): whether to rebase/scrub/rerun PR #93 or close it.
  No rebase, rerun, push or comment made.

## BW-PR93-PREP-20261115 — PR #93 scrubbed, rebased and fake-fixed LOCALLY (NOT PUSHED; PUSH/MERGE JACK'S CALL; LINUX SUITE NOT RUN)

- 2026-11-15 ~15:51-17:00Z, Claude (Opus 5.5), on Jack's drive-to-completion
  instruction ("prepare PR 93 for merge, do not merge"). Main re-confirmed
  live as 93a7c9e9 at 16:06Z before rebasing.
- Worktree C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-pr93-prep-20261115 (of the
  readiness clone; full checkout, sparse off for this worktree only), branch
  prep/pr93-scrub-rebase-20261115, head 4c44ce48:
  053a8583 (PR commit 1) / bf73b6bf (PR commit 2) / b344e9d7 (redaction
  record) / 4c44ce48 (test fakes). Base 93a7c9e9. GitHub branch
  fix/security-audit-handoff-20261027 is unchanged at bf2b4909.
- Scrub: 54 files, 308 mentions (172 C:/Users/<owner>, 130 JSON-escaped,
  6 hostname) -> C:/Users/USERNAME, JSON-escaped USERNAME, HOSTNAME, folded
  into both PR commits (authors/dates/messages kept). The 2026-11-15 review
  counted only the 172 forward-slash forms. Checks: 0 mentions in lines the
  PR adds; 281/281 edited lines are byte-identical apart from the
  substitution; 35/35 changed JSON files still parse. 18 canonical_hashes
  entries describe pre-redaction bytes, left unchanged, listed in
  docs/evidence/security-main-handoff-20261027/redaction-20261115.md.
- Rebase conflict choices: nwipe_runner.py keeps main's _target_fd busy
  guards (all 7 _target_fd lines identical to main) and adds the PR's
  close-with-error; PR's _scan_completion_log plus main's display-only
  generator-records clause; app.py keeps both sides' locals; helper test
  keeps the PR's strict host allowlist (drops now-unused urllib.parse import);
  slow-sound GTK test = main's version; record file keeps both sides.
- 4c44ce48: 49 PR tests failed after the rebase only because their fakes
  lacked attributes main added (_target_fd/_reserve_target_under_lock,
  high_contrast/take_handoff, owner_source, wall_clock_trusted); added with
  main's defaults. No product code or assertion changed.
- Local checks on 4c44ce48 (Windows; venv .venv-qr127-20261101, ruff 0.9.2,
  mypy 2.1.0): compileall, ruff check/format (CI paths), both S-rule sets,
  ruff check src tests, mypy --platform linux: all pass. shellcheck not
  installed. Native pytest: the PR's 11 developer test files 439/0. The PR's
  60 tests/ files, original head: 868 passed / 359 failed / 95 errors (POSIX
  and GTK only on Windows). Rebased head: 49 extra failures before the fake
  fix, 0 after (those 5 files 129/129 on both trees).
- NOT RUN: Linux suite / discover.py:1201 GC segfault check. WSL load was
  ~1738 (4728 tasks) at ~16:05Z, the pattern that preceded the 11-14
  outage; recovery would need UAC, which is not allowed without Jack.
- NEXT (agent): when WSL load is normal, run the full Linux suite on
  4c44ce48 (wsl-linux-test-route) and record whether the segfault recurs.
- JACK: (1) force-push 4c44ce48 to fix/security-audit-handoff-20261027
  (starts ci.yml on Blacksmith + CodeQL); (2) wizard.py shutdown_still_safe
  behaviour change; (3) ask GitHub Support to purge the old unscrubbed
  commits 7f2f2a48/bf2b4909 (still reachable by SHA after a force-push)?;
  (4) merge; (5) scrub main's own 142 mentions in 5 files (separate PR)?
- Completion ledger for every open item (130 rows: this thread's 18 + 112
  older sections): C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\
  wipe-completion-ledger-20261115.md. Nothing marked in Notion.

## BW-PASS16-INCIDENT-REVIEW-20261115 — PASS16 loop-probe incident review WRITTEN (LOCAL COMMIT 86b39f76; NOT PUSHED; PUSH JACK'S CALL) — UPDATE 2026-11-17: MERGED via PR #108 (merge 804caa28)

- 2026-11-15 17:10:53Z-17:14:06Z, Claude (Opus 5.5), paused-item fallback
  (non-WSL; no WSL probe, UAC, push, merge or Notion). Read-only from
  evidence on main 93a7c9e9; nothing re-run, no losetup/loop/host command.
- File: docs/evidence/bug-audit-20261017-pass16/incident-review-loop-probes-20261115.md
  (158 lines; addendum, not added to artifacts-sha256.txt; no original
  evidence file changed). Commit 86b39f76 on local branch
  docs/pass16-incident-review-20261115 (parent 93a7c9e9), sparse worktree
  C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-pass16-incident-20261115 (only that
  evidence dir checked out).
- Findings: root cause = fake losetup shebang `#!{sys.executable}` with the
  space-bearing interpreter `/root/dev/Beamo Wipe/.venv-linux/bin/python3`
  -> ENOENT -> PATH fallback to /usr/sbin/losetup as root in the failed run
  (pytest phase 03:00:28-03:12:46Z 2026-10-17, 23 failed). Three real probe
  runs (scripts/check-ci-kvm.sh block, identical at 35107a8d and 93a7c9e9):
  at most 24 read-only attachments of private 1 MiB regular files, all
  BACK-FILE-checked and detached (rc 0 in all three); read-only follow-up
  03:27:32Z found nothing left. No block device/physical disk/wipe engine.
  Loop numbers unrecoverable. 12 cited evidence files re-hashed: all match
  artifacts-sha256.txt.
- Residual (main 93a7c9e9): tests/test_blacksmith_ci.py l.103-149 still
  writes the fake with #!{sys.executable} and appends the inherited PATH, so
  the same fallback recurs when the interpreter path is not a valid shebang
  and pytest runs as root with loop devices. Hosted CI exposure judged low
  (unprivileged container, /usr/bin/python3), not verified.
  test_qemu_bus_journeys_20261028.py and test_runbook.py use the same fake
  pattern (fallback targets not reviewed).
- NEXT: (agent, needs Jack to push) a fail-closed fix for fake-tool tests
  (fake-only PATH or rejecting stubs, or skip when sys.executable is not a
  valid shebang). JACK: push/PR the review commit (starts hosted CI on a
  PR); pass8 SIGTERM / pass9 trace closure (unchanged).
- Still parked, unchanged: PR 93 Linux suite + discover.py:1201 segfault
  check (needs WSL at normal load; prep head 4c44ce48 not pushed); QEMU
  speech boot-entry race hardening (Jack); BW-168 QEMU screen-awake probe
  and BW-187 QEMU/Linux erase-another run (QEMU/Linux, not this pass).
- UPDATE 2026-11-15 17:16:19Z-17:19:10Z (Claude): fail-closed follow-up
  WRITTEN, local commit f663b8a4 on docs/pass16-incident-review-20261115
  (parent 86b39f76; not pushed; sparse worktree now also checks out /tests/).
  - New tests/fake_tool_shebang.py: python_shebang() returns "#!<python>\n"
    only for an absolute interpreter with no blank and <= 127 bytes incl.
    "#!"; otherwise pytest.fail (never skip).
  - All six `#!{sys.executable}` fakes on main now use it:
    test_blacksmith_ci.py (docker, sudo, losetup, dbus-run-session),
    test_qemu_iso_inspection.py (xorriso), test_usb_download_verification.py
    (curl). Loop-probe test now runs the shipped probe with PATH = fake dir
    only (cannot reach /usr/sbin/losetup).
  - New tests/test_fake_tool_shebang.py: 9 portable cases.
  - Checked as asked: test_qemu_bus_journeys_20261028.py (runs
    `#!/usr/bin/env bash` scripts via explicit bash; asserts losetup absent)
    and test_runbook.py (reads docs/runbook.md only) do NOT use the fake
    pattern. 86b39f76's review wrongly said they did; corrected in f663b8a4.
  - Checks (Windows, venv ruff 0.9.2): ruff check + S-rule set on the 5
    test files pass; compileall OK; test_fake_tool_shebang.py 9/9 passed
    (--noconftest; sparse tree has no src); the loop test on Windows now
    fails at python_shebang ("refusing to write a fake tool") before any
    fake is written. NOT RUN: the changed Linux tests (no WSL/Linux this
    pass) - run tests/test_blacksmith_ci.py, test_qemu_iso_inspection.py,
    test_usb_download_verification.py, test_fake_tool_shebang.py on Linux
    before any push.
  - JACK: push/PR of 86b39f76 + f663b8a4 (starts hosted CI); pass8 SIGTERM /
    pass9 trace closure. Unchanged parked items as listed above.

## BW-Q12-PR94-BW168-20261115 — Q12 receipt for v0.2.14 + independent PR #94 review RECORDED (LOCAL COMMITS 3d4a7227, a66b22a5; NOT PUSHED); BW-168 probe PLAN written — UPDATE 2026-11-17: receipt and review MERGED via PR #109 (merge 212921e0); BW-168 probe implemented locally (see BW-168-PROBE-IMPL-20261117)

- 2026-11-15 17:26:59Z-17:50:02Z, Claude (Opus 5.5). Local-only fallback; no
  push, merge, WSL, UAC, QEMU or Notion. Worktree
  C:\Users\USERNAME\dev\BeamoTech\beamo-wipe-pass16-incident-20261115 (sparse),
  new local branch docs/q12-v0.2.14-20261115 from main 93a7c9e9 (no upstream;
  `git ls-remote` shows no such remote branch). The PASS16 branch
  docs/pass16-incident-review-20261115 (f663b8a4) is unchanged.
- Q12 (BW-FIN-SB-Q12) - commit 3d4a7227: docs/evidence/secure-boot-q12-0.2.14/
  (README, components.json, raw inspector outputs, UEFI grub.cfg, inspector
  code) + docs/secure-boot-acceptance.md correction.
  - Identities: ISO 846200832 B sha256 b3851439...2c2564 = published
    SHA256SUMS (full stream; every ranged extent = streamed bytes); USB gz
    956902680 B 5ccad10c...0911 and img 2147483648 B 10ce123e...7d02 =
    published .sha256 files (one active FAT32 partition at 2048).
  - Chain: shim 0fc347af... (shim 16.1; 2 WIN_CERTIFICATEs: MS Windows UEFI
    Driver Publisher <- MS Corporation UEFI CA 2011, and MS UEFI CA 2023
    signer <- MS UEFI CA 2023); GRUB f0cf6c34... (2.06-13+deb12u2, Debian
    Secure Boot Signer 2022 - grub2); kernel 6.12.115+deb12-amd64 02f73dc8...
    (Debian Secure Boot Signer 2022 - linux). All 4 signatures: PE digest =
    signed digest, messageDigest ok, RSA signature ok; each signer directly
    issued by MS CA 2011/2023 (fetched from Microsoft PKI; 2011 DER sha256 =
    0.2.12 receipt) or by the Debian CA in shim .vendor_cert (079646...).
    Files byte-identical in ISO tree, El Torito/ESP efi.img and USB FAT32.
    All 3 UEFI GRUB entries boot the inspected kernel.
  - SBAT: shim,4 / shim.debian,1; shim .sbatlevel automatic 2025021800
    (shim,4 grub,5), latest 2025051000 (+grub.proxmox,2); grub,5 /
    grub.debian,5 / grub.debian12,1. Vendor dbx 45e89b4a... (= 0.2.12).
  - CORRECTION: shim bytes are identical to 0.2.12's but carry both 2011 and
    2023 signatures; the 0.2.12 receipt (osslsigncode, "Signature Index: 0")
    said not 2023-signed. Doc corrected; 0.2.12 evidence left untouched.
  - Q12 table NOT switched to 0.2.14 (pinned by tests; choosing the physical
    test image is the owner's call). Physical cases stay NOT TESTED.
    Publisher Ed25519 signatures not re-verified this pass.
  - Checks (native Windows, sparse tree, --noconftest):
    test_secure_boot_expectations 21 passed / 1 failed / 10 skipped both
    with and without the edit (the failure is a cp1252 decode artifact,
    identical on main); test_physical_acceptance_116 +
    test_qemu_secure_boot_signers_20261028 7 failed / 16 passed both before
    and after (no new failures). Committed tools reproduce raw output
    byte-for-byte.
- PR #94 independent review - commit a66b22a5:
  docs/evidence/pr94-review-20261115/README.md. Fresh reviewer agent,
  read-only: CRITICAL 0, HIGH 0, MEDIUM 0, LOW 4 (Confirm "why more
  characters" wording; synchronous xset up to 5 s under the wizard lock;
  codeload nwipe source tarball bound only by its pax comment; "Ready to
  pass on" shown for SSD/NVMe, owner-approved wording). Claude spot-checked
  LOW-2 and LOW-3 against main: both confirmed. Not reviewed: tests/,
  docs/, helper pages, translations beyond spot checks, gallery/demo, most
  drawing code. Nothing fixed.
- BW-168 plan (steps only, nothing run):
  C:\Users\USERNAME\dev\BeamoTech\agent-tasks-20261108\bw168-screen-awake-probe-plan-20261115.md
  (opt-in QEMU journey QEMU_SCREEN_AWAKE=1; target sized for >=11 min erase;
  no input after Working; screendumps at +30 s / +9:30 / +10:45; blanking back
  10:45 after DONE; shift_l wake; optional negative control on f3e6b72;
  ~25 min per run; needs a Linux KVM worker = hosted QEMU gate dispatch,
  Jack's call). NEEDS LINUX/KVM to run - not attempted.
- NEXT: (agent) implement the BW-168 probe in scripts/qemu-verify.sh locally
  (no run). JACK: push/PR of docs/q12-v0.2.14-20261115 and
  docs/pass16-incident-review-20261115; choose the physical Q12 image; decide
  whether to fix PR #94 LOW-1..4; dispatch the BW-168 probe.

## BW-PR93-PUSH-20261115 — PR #93 force-pushed to 4c44ce48 on Jack's approval; HOSTED GATE FAILED (9 tests); NOT MERGED

- 2026-11-15 18:51:31Z-19:35Z, Claude (Opus 5.5), Jack approved push +
  merge-if-green. Verified live first: #93 only open PR, branch
  fix/security-audit-handoff-20261027 at bf2b4909, main 93a7c9e9, prep
  4c44ce48 (base 93a7c9e9). Required check on main: "CI gate" (strict).
- 18:51:42Z `git push --force-with-lease=...:bf2b4909 origin
  4c44ce48:refs/heads/fix/security-audit-handoff-20261027` -> forced update
  bf2b4909...4c44ce48, rc 0. PR head = 4c44ce48 (API + refs/pull/93/head).
- Runs on 4c44ce48: ci.yml 43749135479 FAILURE (Windows launcher tests
  success; Linux image gate failure 18:51:57-19:33:46Z; CI gate failure);
  CodeQL 43749131282 success (4/4). NOT MERGED (rule: any required failure
  -> stop). main unchanged 93a7c9e9.
- Linux pytest: 9 failed, 17239 passed, 16 skipped (40:48). No segfault
  (0 "Segmentation fault"/"Fatal Python error" in the log) - the
  discover.py:1201 crash did not recur.
  - tests/test_runner_inhibitor_identity_order.py x4 ([boot_serial],
    [mounted], [target_serial], unchanged_inventory): "Unexpected native
    device/inventory access: /dev/sda" - likely main's
    _reserve_target_under_lock opening the target inside the PR's fake.
  - tests/test_storage_io_recovery.py::test_report_bundle_close_error_still_closes_all_directories[write|verify]:
    5 closes vs expected 3.
  - tests/test_report_panel_135.py::test_saving_disables_both_footer_actions_with_a_reason:
    gets "Erase another disk is not available because this erase may still
    be running." where '' expected.
  - tests/test_progress_timing.py::test_method_gates_estimate_on_final_operation[extra-verifying-True]:
    remaining None ("Estimate unavailable until the last step.").
  - tests/test_ui_system.py::test_gallery_and_tk_share_plain_titles_and_more_detail:
    'kind_label' not in tk_wizard source (PR removed _kind_chip).
  - The Blacksmith comment's 10th item
    (test_boot_guard_rejects_false_identity_with_otherwise_selectable_target)
    is the designed negative gate (runs against a broken safety copy; log:
    "negative test PASS: safety gate blocks bypass") - not a real failure.
- These are post-rebase semantic conflicts (PR #93 code/tests vs main's
  #135/#167/#179/#187 and _target_fd work) that the Windows-native checks
  could not reach. Log saved: scratchpad pr93prep/ci-43749135479-failed.log.
- NEXT: (agent, local) reproduce and fix the 9 on the PR branch (Linux run
  needed to verify - WSL or hosted); JACK: approve any further push/rerun.
  Old commits 7f2f2a48/bf2b4909 stay reachable by SHA (purge = Jack).

## BW-SCRUB-MAIN-20261115 — PR #105 opened (docs-only owner-path scrub of main); CHECKS RUNNING; MERGE = JACK [now: MERGED 2026-11-15 as d72403d5; branch deleted 2026-11-16, see BW-MERGED-BRANCH-CLEANUP-20261116]

- 2026-11-15 19:36:52Z-19:40:20Z, Claude (Opus 5.5), on Jack's approval.
  Live first: main 93a7c9e9; 142 mentions in 5 files (unfinished-work.md 80,
  windows-local-checks.json 54, windows-test-results.json 6,
  windows-20261001.md 1, sole-maintainer-policy-20261001.md 1; forms 71
  backslash / 60 JSON-escaped / 11 forward-slash; no hostname).
- Branch docs/scrub-owner-path-main-20261115 (from 93a7c9e9), ONE commit
  2113ac51 (docs-only: 5 files 142/142 lines + new
  docs/evidence/redaction-main-20261115.md). Every changed line = original
  with only the placeholder (0 mismatches); JSONs parse; tree at 2113ac51
  has 0 mentions. windows-20261001.md's recorded sha256 (in
  windows-test-results.json and windows-reference-inventory.tsv) left as
  pre-redaction values, documented. Pushed (new branch, no force).
- PR https://github.com/BeamoTech/beamo-wipe/pull/105, MERGEABLE, BLOCKED
  pending checks: ci.yml 43753716601 + CodeQL 43753713461 queued/running at
  19:40:20Z. NOT merged (needs green + Jack). Note: PR #93 also edits
  .ai/memory/unfinished-work.md - whichever merges second needs a rebase.
- UPDATE 2026-11-15 20:27:46Z (Claude): PR #105 ALL CHECKS GREEN on 2113ac51 -
  ci.yml 43753716601 a1 success (Linux image gate 19:40:23-20:27:02Z,
  Windows launcher tests, CI gate 20:27:08-20:27:13Z); CodeQL 43753713461
  success 4/4. MERGEABLE/CLEAN, NOT merged (merge = Jack). PR #93 still
  4c44ce48, CI gate failed, unmerged. main 93a7c9e9.

## BW-MERGE-EVERYTHING-20261115 — PR #105 MERGED; PR #93 rebased + 9 fixes pushed (1e04d3cf), CI running [now: PR #93 MERGED 2026-11-16 00:13:58Z as 1f826129, see BW-PR93-MERGED-20261116]

- 2026-11-15 21:37Z Claude (Opus 5.5) on Jack's "merge everything" order.
- PR #105 merged 21:37:16Z by jallieson as d72403d5 (parents 93a7c9e9 +
  2113ac51). main = d72403d5. Post-merge: CodeQL 43764697231 success;
  ci.yml 43764697720 in progress at 21:44Z [later: success, completed 2026-11-15 22:31:35Z, rechecked live 2026-11-16].
- PR #93: rebased 4c44ce48 -> onto d72403d5 cleanly (unfinished-work.md: PR
  only adds, 0 deletions; tree 0 owner-path mentions). Fix commit 1e04d3cf
  (tests only; ruff/format/mypy pass; portable tests pass natively; the
  inhibitor and storage tests need Linux). Choices (keep PR 93 behaviour):
  inhibitor fake reserves a private regular file for main's target hold;
  storage test isolates PR 93's cleanup diagnostic and requires it; report
  panel fixture stubs "no engine running" (PR 93 probes on every live
  session); progress test uses real "pass N of N" counters + new
  contradicting-counters case (PR 93 never guesses); ui_system asserts
  identity.kind_chip path (dead _kind_chip removed).
- 21:44:29Z one batched push: force-with-lease 4c44ce48...1e04d3cf. PR #93
  head 1e04d3cf. Runs: CodeQL 43765369096 (in progress); ci.yml pending.
- Rule: if the Linux gate fails, re-run only that job once; merge only on
  all-green; else stop and report.
- QUEUED after PR #93 merges: (A) Notion mark-off of verified-done rows
  (needs a Notion connection; else record evidence text per item);
  (B) translation review pass + automatable probes + residue list.
- UPDATE 2026-11-15 22:29Z (Claude): PR #93 run 43765377861 on 1e04d3cf:
  ALL TESTS PASS (17249 passed, 16 skipped, 179 subtests; lint, preview,
  negative, launchers PASS; CodeQL 43765369096 4/4 success) but the Linux
  image gate failed at the evidence step: "CI evidence failed: junit report
  has inconsistent testsuite counts" -> CI gate failed. Cause (reproduced
  locally with pytest 9.0.3): PR #93 adds 35 unittest subTest() calls (7
  files; main has 0); pytest 9 counts each subtest in the junit tests=
  attribute without a <testcase> (developer_tests/test_session_entry_cleanup.py:
  tests=21 vs 4 testcases) and verification_evidence.parse_junit_xml rejects
  that. DETERMINISTIC: not re-run (a re-run would fail identically), NOT
  merged. Fix needs a push: convert the subTest loops to
  pytest.mark.parametrize (preferred) or teach the validator subtest counts.
- UPDATE 2026-11-15 23:05:46Z (Claude): LOCAL FIX READY, NOT PUSHED. Commit
  1366866d on prep/pr93-scrub-rebase-20261115 (parent 1e04d3cf = PR #93's
  current GitHub head; worktree beamo-wipe-pr93-prep-20261115, clean).
  Converted all 35 unittest subTest() calls in 7 files to
  pytest.mark.parametrize: developer_tests/test_build_identity_cleanup.py,
  test_optional_helper_cleanup.py, test_session_entry_cleanup.py,
  test_session_recovery_cleanup.py; tests/test_kiosk_identity_guard.py,
  test_progress_plan_estimate.py, test_sound_partial_state.py. TestCase
  classes -> plain pytest classes with a unittest-assertion mixin
  (setUp/setUpClass via setup_method/setup_class); small files -> plain
  asserts. Case accounting exact per file (old junit tests= minus loop
  containers plus split-out tests): 26/37/19/58/11/41/14 = 206 cases;
  JUnit tests == testcases in every file; parse_junit_xml accepts the
  combined report (it raised before). Gates on Windows: compileall, ruff
  check/format (developer_tests formatted), both S-rule sets, ruff
  src+tests, mypy --platform linux (61 files) all pass; 206/206 pass.
  NOT RUN: full Linux suite. NEXT (Jack): one push of 1366866d to
  fix/security-audit-handoff-20261027 (force-with-lease 1e04d3cf), hosted
  CI, merge on green. Queued A (Notion) and B (review automation) held
  until PR #93 merges.
- UPDATE 2026-11-15 23:07:07Z (Claude): Jack ordered finish. Pushed
  1e04d3cf..1366866d (fast-forward) to fix/security-audit-handoff-20261027;
  PR #93 hosted CI + CodeQL running; merge only on all-green.
- Queued A (Notion) started 23:08Z: NO Notion connector in this session
  (ToolSearch finds none) - nothing read or marked; Notion state UNKNOWN.
  Evidence pack written: agent-tasks-20261108/notion-wipe-markoff-evidence-20261115.md
  (59 mark-Done rows: 9 thread + 50 older, plus new PR #105 row; HOLD: the
  2 PR #93 local-only rows until PR #93 merges; duplicates noted).

## BW-CLEANUP-PHASE-QUEUED-20261115 — Jack's final-phase directive: behavior-preserving codebase cleanup (QUEUED; DO NOT START YET)

- Recorded 2026-11-15 ~23:10Z by Claude (Opus 5.5) on Jack's directive.
- START CONDITION: only when this project's Claude-doable queue is fully
  done (all merges landed, review/approval backlog cleared, Notion marking
  in order). Jack-only residue (hardware tests, purchases, publishing) does
  not block. One phase at a time on the same checkout. Order ahead of it:
  (1) PR #93 merge on green, (2) item A Notion, (3) item B translation
  review / probes BW-168, BW-187, PASS16, BW-FIN-SB-Q12 / residue list.
- GOAL: beamo-wipe works EXACTLY the same, but is much more readable and
  easier to work with. No behavior, API, claims-copy or feature changes.
- METHOD: parallel subagent workstreams per module/area (naming,
  structure, dead code, comments/docs, duplication, complexity hotspots);
  this thread coordinates and reviews every subagent diff; small batched
  PRs, one area per PR, never mixing areas.
- SAFETY: full local suite + project gate green BEFORE the first change
  (baseline recorded) and after EVERY batch; a batch that changes any test
  outcome does not push. Hosted CI light (local-first, batched pushes,
  failed-job-only reruns). Merge each cleanup PR on green under Jack's
  merge-everything order. Anything not cleanable without behavior risk is
  left and noted with the reason.
- MODEL: Opus 5.5 High on this thread and every subagent (srv safeguard
  unchanged: drop to Medium only if a srv thread fails at provider start /
  MCP registration).
- END STATE: all cleanup PRs merged; full suite green on final main; short
  summary for Jack (areas cleaned, lines/files touched, zero behavior
  changes); Notion/records updated to match.

## BW-PR93-MERGED-20261116 — PR #93 MERGED as 1f826129 on all-green (Jack's merge-everything order)

- 2026-11-16 00:13:58Z merged by jallieson with --match-head-commit
  1366866d; merge commit 1f8261295286dbeccdea8fe07ea20f71a768b2f1
  (parents d72403d5 + 1366866d). main = 1f826129. No open PRs.
- Head 1366866d checks: ci.yml 43773065886 success (Linux image gate
  23:07:32Z-00:11:33Z, Windows launcher tests, CI gate 00:11:39-00:11:43Z);
  CodeQL 43773057127 success 4/4. Merge state CLEAN.
- Post-merge on 1f826129: ci.yml 43779139862 queued, CodeQL 43779139237 in
  progress at 00:14:03Z - result to collect.
- Still Jack's: GitHub Support purge of old unscrubbed commits
  7f2f2a48/bf2b4909 (and main history before 2113ac51); wizard.py
  shutdown_still_safe change shipped as PR #93 intended (invalid evidence
  store no longer blocks poweroff) - recorded as merged on Jack's order.
- NEXT in order: collect post-merge CI; item A Notion (no connector here;
  pack ready, PR #93 rows now mark-ready); item B (translation review,
  probes, residue list); then the queued cleanup phase.
- UPDATE 2026-11-16 01:02Z (Claude): main post-merge GREEN on 1f826129 -
  ci.yml 43779139862 success (Linux image gate 00:14:07-01:02:10Z, Windows
  launcher tests, CI gate 01:02:17-01:02:22Z); CodeQL 43779139237 success.
  PR #93 rows are now mark-ready in the Notion evidence pack.

## BW-L10N-REVIEW-20261116 — Item B translation review: PR #106 opened (228 fixes), CI running; merge on green (Jack's order) [now: MERGED 2026-11-16 03:59:11Z as ea02106d on all-green; main post-merge ci.yml 43801325379 + CodeQL 43801324763 success]

- 2026-11-16 ~00:20-02:46Z, Claude (Opus 5.5) + 4 independent per-language
  reviewer agents (read-only). Reports + edit lists:
  scratchpad l10n/review-{fr,de,es,it}.md, edits-*.json.
- Findings: FR 4H/11M/40L, DE 1H/17M/38L, ES 1H/5M/38L, IT 2H/4M/40L.
  Applied 228 DEFECT edits (FR 46, DE 87, ES 45, IT 50) on branch
  l10n/native-review-fixes-20261116 commit 5277dd06 (base main 1f826129):
  8 files, locales/{fr,de,es,it}.py + helper/{fr,de,es,it}.html. Each "old"
  verified unique; tables parse/load; ruff/compileall pass.
- Native check: 114 locale-related test files before/after: no new
  failures (one FR helper heading edit reverted because
  test_export_stages checks step order in that card; canvas size4 fails
  identically on main natively).
- PR https://github.com/BeamoTech/beamo-wipe/pull/106 opened 02:46Z.
- ESCALATED to Jack (product wording, not applied): DE GLANCE_STARTED_AGO
  (test pins ungrammatical "Vor {text} gestartet" vs guide "Laufzeit:");
  FR/DE save-code label; DE Standard vs Normal; DE offenlegen; IT
  TITLE_BLOCKED; helper language note quoting "Check your keyboard";
  code-side key-token regex for localized "1, 2 oder 3"/"any key".
- Probes: Q12 covered (release QEMU secureboot_usb=pass + local receipt
  3d4a7227); BW-168 needs hosted QEMU dispatch; BW-187 needs Linux (no WSL
  this pass); PASS16 native loop probes = residue (isolated worker only).
- UPDATE 2026-11-16 03:05Z (Claude): independent second pass of PR #106
  (all 229 lines): 0 HIGH, 2 MEDIUM, 10 LOW, no safety meaning changed.
  Applied 9 lines (both MEDIUM + 6 LOW) as eb97b0d5; skipped DE ESTIMATE_*
  (test pin), DE BADGE_BATTERY/REFRESH_UTILITY_NOTE (UI fit), DE receipt
  leads (separate change). Native affected tests: no new failures vs
  baseline (keyboard fineprint Tk flakes identical on pure main). Pushed
  5277dd06..eb97b0d5 to PR #106 (CI restarts); merge on green.
- UPDATE 2026-11-16 03:59:11Z (Claude): PR #106 MERGED on all-green as
  ea02106d (parents 1f826129 + eb97b0d5): ci.yml 43796064400 + CodeQL
  43796059535 success on eb97b0d5. main = ea02106d; post-merge ci.yml
  43801325379 / CodeQL 43801324763 queued. No open PRs.
- Ledger refreshed: 30 native-review-only rows -> VERIFIED DONE (evidence
  PR #106; noted it was a Claude review, not a human native speaker);
  BW-153/167/180 stay Jack-gated on their escalations; BW-181 -> STILL
  OPEN (helper/screen-reader paraphrase follow-up); 9 hardware rows keep
  only their physical gates. PR #93/#105 rows -> VERIFIED DONE. Totals:
  131 rows = 96 VERIFIED DONE, 30 JACK-GATED, 3 STILL OPEN, 2 SUPERSEDED.
  Notion pack regenerated (still no connector; nothing marked).
- UPDATE 2026-11-16 ~04:50Z (Claude): main post-merge after PR #106 on
  ea02106d: CodeQL 43801324763 success (4/4); ci.yml 43801325379 success
  (Linux image gate 03:59:19-04:58:29Z, Windows launcher tests, CI gate
  04:58:36-04:58:41Z). main green after PR #106.

## BW-181-HELPER-PR107-20261116 (Claude Opus 5.5, 2026-11-16)

- Status: DONE. PR #107 MERGED 2026-11-16 07:30:12Z as 9b9102e6; main post-merge green; branch deleted 2026-11-16 (see BW-MERGED-BRANCH-CLEANUP-20261116). Was: PR OPEN, hosted CI pending.
- Repo/branch: BeamoTech/beamo-wipe `docs/reading-level-paraphrase-181-20261116`, commit d3e86654 on main ea02106d. Worktree beamo-wipe-pr93-prep-20261115. PR https://github.com/BeamoTech/beamo-wipe/pull/107
- Change: helper/{index,fr,de,es,it}.html, ten lines. The USB-removal "unsure" step now matches copy.MEDIA_STEP_UNSURE, and the power-cut tail is split like copy.POWER_EVENTS. docs/screen-reader.md needed no change.
- Local evidence, native Windows (no WSL): 23 test files run one at a time, fix vs unchanged ea02106d.
  - Fix: 629 passed / 40 failed. Main: 628 / 42.
  - No new failures. Every failure on both sides is a known Windows gap (Tk geometry, Linux mounts and build tools).
  - tests/test_accessible_boot_option.py was excluded except test_docs_teach_the_speech_entry, which passed. Its bash tests hang natively. Two earlier full runs hung there, and their own PIDs were stopped.
  - Not run locally: the Linux suite. The hosted CI gate covers it.
- Next action: wait for ci.yml (CI gate) and CodeQL on d3e86654. Merge with a merge commit and --match-head-commit only if all required checks pass. Then check post-merge main CI, and set the ledger BW-181 row (l.6253) to VERIFIED DONE.
- Unchanged: the two docs branches stay unpushed (Jack's call). Notion, BW-187, PASS16 and the escalated wording choices are untouched.

## BW-WSL-PROBE-20261116 (Claude Opus 5.5, 2026-11-16 ~06:57Z)

- Status: BLOCKED. WSL is unresponsive to non-elevated status and list commands.
- Probe: `wsl.exe --status` and `wsl.exe --list --verbose`, each capped at 20 s, run from PowerShell. Both TIMED OUT. Their own PIDs 30548 and 60584 were stopped and are confirmed gone. No elevation, no UAC, no restart, no distro start, no `wsl --shutdown`.
- Finding: native test runs can call WSL by mistake. `tests/test_accessible_boot_option.py` runs `bash`, and on Windows that finds `C:\Windows\System32\bash.exe`, the WSL launcher. That is why both BW-181 full comparison runs hung there.
  - Stopped (positively mine): bash 31776 / wsl 13232. They started 2026-11-15 22:36:30 local; parent 28916 was my recorded pytest.
  - Left running, ownership not proven:
    - bash 4932 / wsl 30300: started 2026-11-16 00:15:44 local, one second before my fix-pass timeout, so probably mine, but the parent 50004 was never recorded.
    - bash 47780 + 72580 / wsl 69356 + 33940: started 2026-11-15 19:39 local; parents 4084 and 60812 are gone and unrecorded.
  - Not mine, untouched: Codex/ChatGPT-owned `wsl -d BeamoComboQualification-20261001` (36572/54764), and wslservice 44696.
- Next action: if the owner confirms 4932/30300 and 47780/72580 are leftovers from this session's runs, stop them by PID. Otherwise leave them. A WSL recovery needs the owner (restart/elevation is forbidden here).
- Parked while WSL is unresponsive:
  - BW-187 (needs Linux).
  - The local Linux/Xvfb/GTK/Orca suites and `test_accessible_boot_option.py` bash tests; the hosted CI gate covers these.
  - PASS16 loop probes (authorized isolated worker only).
  - BW-168 (hosted QEMU dispatch).
  - The lab `doctor`/`fixtures` WSL-backed runs.
- UPDATE 2026-11-16 07:31Z (Claude) to BW-181-HELPER-PR107-20261116: PR #107 MERGED at 07:30:12Z as 9b9102e6 (parents ea02106d + d3e86654), by `gh pr merge --merge --match-head-commit d3e86654`.
  - PR checks on d3e86654, all pass: ci.yml 43816928529 (Linux image gate, Windows launcher tests, CI gate) and CodeQL 43816924578.
  - Main post-merge on 9b9102e6: ci.yml 43824321691 and CodeQL 43824321681 in progress.
  - Ledger BW-181 is now VERIFIED DONE.
  - Next: confirm post-merge success.

## BW-SECOND-PASS-PREP-20261116 (Claude Opus 5.5, 2026-11-16 ~07:55Z)

- Status: PREP DONE, nothing pushed. Full notes in agent-tasks-20261108/docs-branches-and-jack-gated-prep-20261116.md.
- docs/pass16-incident-review-20261115 (86b39f76, f663b8a4):
  - Clean merge onto main 9b9102e6.
  - ruff passes; test_fake_tool_shebang passes 9/9; the 3 edited test files collect.
  - The Linux run is not done (WSL down).
  - Ready to push on Jack's approval.
- docs/q12-v0.2.14-20261115 (3d4a7227, a66b22a5):
  - Clean merge onto main 9b9102e6.
  - ruff passes; the Secure Boot doc tests match main (same 6 native failures on both sides).
  - Needs one refresh before push: the PR #94 review's LOW-2 cites nwipe_runner.py:1548, now :1571 on 9b9102e6. LOW-1..4 still apply; record "rechecked on 9b9102e6".
- The 30 Jack-gated items are sorted into ready-on-yes (5), one-word decisions (9), spending/legal/authority (3) and physical (13).
- Main post-merge on 9b9102e6: CodeQL 43824321681 success; ci.yml 43824321691 still running at 07:5xZ.
- UPDATE 2026-11-16 ~08:27Z (Claude) to BW-SECOND-PASS-PREP-20261116:
  - Ledger reconciled: live facts re-read (main 9b9102e6, 0 open PRs, 0 alerts, latest release v0.2.14). PR #104 "current main" text fixed. The QEMU race row notes 7 first-attempt passes. A new JACK-GATED row records the 2026-11-16 WSL outage. Section B counts recounted.
  - Totals: 133 rows = 98 VERIFIED DONE, 31 JACK-GATED, 2 STILL OPEN, 2 SUPERSEDED. The Notion pack was regenerated; nothing is marked.
  - docs/q12-v0.2.14-20261115: PR #94 review recheck committed LOCALLY as 967b1719 (not pushed). PR #93 moved sleep_inhibit.start() before the final recheck/reservation, so LOW-2's start-side text and anchors were updated. LOW-1/3/4 are unchanged.
  - Merged branches docs/reading-level-paraphrase-181-20261116 and docs/scrub-owner-path-main-20261115 were still on the remote at 08:27Z. [Superseded: both DELETED, remote and local, ~08:55Z; see BW-MERGED-BRANCH-CLEANUP-20261116.]
- UPDATE 2026-11-16 08:38Z (Claude) to BW-181-HELPER-PR107-20261116: main post-merge on 9b9102e6 is GREEN. ci.yml 43824321691 success (Windows launcher tests 07:31:32Z; Linux image gate 08:36:12Z; CI gate 08:36:33Z). CodeQL 43824321681 success. 0 open PRs. BW-181 is fully closed.

## BW-MERGED-BRANCH-CLEANUP-20261116 (Claude Opus 5.5, 2026-11-16 ~08:55Z): DONE

- Verified before deleting: each remote tip was an ancestor of main 9b9102e6 with 0 unique commits, and its PR was MERGED.
  - docs/reading-level-paraphrase-181-20261116 at d3e86654 (PR #107).
  - docs/scrub-owner-path-main-20261115 at 2113ac51 (PR #105).
- Remote deletion: `git push --force-with-lease=<ref>:<sha> origin :<ref>` for each. ls-remote then showed 0 matches. No workflow triggers on non-main branch deletion (ci.yml: push/PR to main + dispatch only).
- Local: worktrees beamo-wipe-pr93-prep-20261115 and beamo-wipe-pass16-incident-20261115 were clean, so I detached both at origin/main 9b9102e6. Then `git branch -d` on both branches (safe delete).
- Untouched: the Jack-gated local branches docs/pass16-incident-review-20261115 (f663b8a4) and docs/q12-v0.2.14-20261115 (967b1719) still exist and are still unpushed. Other agents' branches were not touched, and I did not prune remote-tracking refs.
- Main still 9b9102e6, 0 open PRs.

## BW-END-STATE-20261116 (Claude Opus 5.5, 2026-11-16 10:31Z): non-WSL fallback EXHAUSTED; waiting on Jack

- Live state:
  - PR #102 merged as 7a8f7327; PR #106 as ea02106d; PR #107 as 9b9102e6.
  - main = 9b9102e6, with post-merge ci.yml 43824321691 and CodeQL 43824321681 success.
  - 0 open PRs; 0 open code-scanning alerts.
- Local only, unpushed (Jack's call): docs/pass16-incident-review-20261115 (f663b8a4) and docs/q12-v0.2.14-20261115 (967b1719).
- Records reconciled: ledger 133 rows = 98 VERIFIED DONE, 31 JACK-GATED, 2 STILL OPEN, 2 SUPERSEDED. The Notion pack is current (98 rows); nothing is marked.
- The only remaining Claude-writable item is BW-168: implementing the opt-in QEMU_SCREEN_AWAKE journey in scripts/qemu-verify.sh. It is held because it could not be run or validated (it needs Linux/KVM; WSL is down; hosted QEMU is Jack's call).
- BW-CLEANUP-PHASE-QUEUED-20261115 has not started; it waits for an explicit go-ahead.
- Leftover bash/wsl processes of unproven ownership are still alive: 4932/30300 and 47780+72580/69356+33940. Left for Jack's word.

## BW-DOCS-BRANCHES-PUSHED-20261116 (Claude, 2026-11-16 ~15:56Z)

- Status: PUSHED (branches only). Jack approved pushing both docs branches. The approval covers only these two pushes: no PR, merge or Notion change, and none of the 31 JACK-GATED ledger decisions.
- `docs/pass16-incident-review-20261115` -> origin at `f663b8a4` (2 commits ahead of main `9b9102e6`, 14 behind; merge-tree clean, tree 81dca94b).
- `docs/q12-v0.2.14-20261115` -> origin at `967b1719` (3 commits ahead, 14 behind; merge-tree clean, tree 17c5b544). Its line-number fix was already in 967b1719. I rechecked it on main `9b9102e6` before pushing: `nwipe_runner.py:1571` start(), `:1588` _reserve_target_under_lock, `:2198` stop().
- Pre-push checks:
  - No owner path, hostname or email in either diff.
  - The commit author identity matches existing main commits.
  - The workflow triggers allow this: ci.yml runs only on pull_request/push to main plus dispatch, and agent-pr/release run only on dispatch.
- After the push: no workflow run started, main is still 9b9102e6, 0 open PRs.
- Not run: hosted CI. Branch 1's fake-tool test fix (f663b8a4) has still never run on Linux.
- Next action (needs Jack's word): open a PR per branch into main. That starts the hosted CI gate (~60 min Linux/ISO/QEMU) and is branch 1's first Linux run. Merge only on all-green, with --match-head-commit.
- Stray: one mistyped push command (abbreviated SHA as the refspec) failed with "src refspec does not match"; nothing was pushed by it.

## BW-DEEP-REVIEW-9b9102e6-STATIC-20261116 (Claude, 2026-11-16 ~17:20Z): code-reading half DONE, NO GENUINE DEFECT; runtime half BLOCKED on WSL

- Go-ahead: Jack, code-reading half only, report-only. Nothing was edited, committed, pushed or opened, and no test ran. I read with git only, from the read-only clone. No WSL, no UAC, no Notion change.
- Scope: code merged after 93a7c9e9 and up to main 9b9102e6.
- PR #93 (1f826129; diff d72403d5..1f826129, unchanged by #106/#107): nwipe_runner.py, safety.py, ui/accessible_wizard.py. One independent reviewer, plus my spot check.
  - No defect. These are intact: the nwipe argv and boot exclusion, the reservation fd lifecycle, the flock acquire/release, the pinned engine fd, every sleep-inhibitor start->stop path, and the safety.py NVMe transport fallback.
  - Note 1 (confirmed by me): `_read_log_tail` (nwipe_runner.py:1927-1937). If `os.close` fails after a good read, the result is `""`, so a finished wipe could show as completion_missing. Fails closed; very unlikely.
  - Note 2: the damaged-progress-record rule (:65, :1028-1042) clears a 100% sample when a later target line contains %/round/pass/eta. It is fail-closed. The full set of nwipe 0.42 log lines was not verified.
  - Note 3: a busy-skip log that also has a damaged record reports indeterminate, not occupied. This is the conservative direction.
  - Note 4 (pre-existing): `_release_wipe_lock` -> `stop()` catches only OSError/TimeoutExpired/AttributeError. A BaseException there would skip the flock release. The uncertain-spawn path deliberately keeps the lock.
  - Not verifiable statically: the nwipe 0.42 log format and kernel NVMe instance reuse.
- PR #106 (ea02106d; diff 1f826129..ea02106d): translations. One independent reviewer, ast-only parse; I confirmed notes 1-2.
  - 187 changed strings (FR 37, DE 74, ES 34, IT 42) plus helper paragraphs.
  - Clean: placeholders, HTML, key names, typed tokens and keys. Quoted button names match their labels. The safety meaning is kept.
  - Notes: FR still says "deuxième clé USB" where DE/ES/IT now say report USB (fr.py:179, :198, helper/fr.html:581; consistent within FR). IT EXTRA_WORK_DOD (it.py:693) "Non è un certificato del DoD" is vaguer than before. IT REASON_PROTECTED gives a double colon. DE CON_REPORT_CHOICE drops "redacted". Plus minor DE/ES/IT style.
- PR #107 (9b9102e6; diff ea02106d..9b9102e6): helper/{index,fr,de,es,it}.html. Reviewed by me.
  - The MEDIA_STEP_UNSURE and POWER_EVENTS tail now match the app string in each locale exactly.
  - Note (pre-existing, not from #107): the helper says "Use Stop erase and wait..." where the app says "Use Stop erase to stop; wait..." in all 5 languages. The meaning is the same.
- Out of scope, not reviewed: PR #93's other files (ci_evidence, release_manifest, support_export, report_intent, evidence, etc.).
- Remaining: the runtime half needs Linux (WSL down; Jack/host). Whether to act on any note is Jack's call; no change is proposed.

## BW-DOCS-PRS-108-109-20261116 (Claude, 2026-11-16 ~17:45Z): PRs OPEN; merge on green (Jack approved) — UPDATE 2026-11-17: BOTH MERGED (#108 804caa28, #109 212921e0)

- Jack approved opening PRs for both docs branches and merging each on green. Nothing else is approved: WSL stays parked, no other merges or decisions.
- main requires `CI gate` and is strict (up to date). Both branches were 14 behind, so main 9b9102e6 was merged into each (no-ff).
  - pass16: f663b8a4 -> bfee0259 (tree 81dca94b).
  - q12: 967b1719 -> 9f9da80f (tree 17c5b544).
  - Both were fast-forward pushes; the trees equal the earlier merge-tree results.
- Local verification (native Windows):
  - ruff clean on all changed .py files: 5 in pass16; 6 tools in q12, checked via a git-archive export because the shared clone is sparse and excludes docs/evidence.
  - pass16: tests/test_fake_tool_shebang.py 9 passed. Its three edited files collect: 7 in test_qemu_iso_inspection, 31 in test_usb_download_verification, plus test_blacksmith_ci. Their Linux run was not done locally.
  - q12: three SB test files run on the export and on a main 9b9102e6 export. Identical FAILED sets, 6 each; no new failure.
  - SLIP: tests/test_qemu_secure_boot_signers_20261028.py calls subprocess `bash` (the System32 WSL launcher). My bash grep ran in the same command as the tests, so it did not gate them. Up to 5 bash calls per run (30 s cap each) ran in 2 runs. Afterwards no new bash/wsl process existed: only the old unproven pairs and a peer's BeamoComboQualification distro. Exclude this file natively in future.
- PR #108: docs/pass16-incident-review-20261115 -> main, head bfee0259. ci.yml 43920534790 and CodeQL 43920527525 were started by the PR.
- PR #109: docs/q12-v0.2.14-20261115 with base docs/pass16-incident-review-20261115 (stacked on purpose, so no wasted strict-rerun hosted run). Head 9f9da80f; 0 checks.
- Next:
  1. When #108's required checks are green, run `gh pr merge 108 --merge --match-head-commit bfee0259`.
  2. Then change #109's base to main.
  3. Merge the new main into q12 and push; that starts #109's CI.
  4. Merge #109 on green with --match-head-commit.
  5. Confirm the post-merge main runs.
- On a failure, rerun only the failed jobs, and only for a clear infrastructure flake. Otherwise fix it.
- Scratch worktrees (mine): scratchpad/wt-pass16 and scratchpad/wt-q12, registered in the beamo-wipe-readiness-20261026 clone.

## BW-BLANKET-APPROVAL-20261116 (Claude, 2026-11-16 ~18:20Z): records commit queued behind PR #109 — UPDATE 2026-11-17: DONE as PR #110 (merge c63c8a7e)

- Jack's blanket approval (Nov 16, main chat) covers committing and merging finished, locally verified Wipe work that is waiting on approval. It is subject to the standing rules: local verification first, batched, failed-job-only reruns. WSL stays parked. Signing purchase, physical tests and publishing stay Jack's.
- Candidates triaged:
  - QUALIFIES: ledger row 57, "Records on main are stale". A 3-way merge of this local record onto main's copy (base = this worktree's HEAD copy, 8a11ac3c) is clean, with 0 conflicts.
    - It replaces only the 3 stale lines (BW-GO-2026-6859 "PR OPEN"; BW-USB-FIRST-ANSWER heading and "NEXT" line) and adds ~1529 lines.
    - Owner paths are redacted to USERNAME per docs/evidence/redaction-main-20261115.md (13 lines).
    - 0 hostname, 0 email, 0 secret patterns.
    - No test or CI reads .ai/memory.
    - Builder: scratchpad/rec/build_record.sh <main-ref>.
  - NOT eligible:
    - 08887bdc (fix/owner-decisions-20261110): already carried to main via docs/record-pr96-merge-20261110.
    - 279b092a (docs/physical-acceptance-116-20261101): v0.2.13 physical prep, superseded by the v0.2.14 packet on main (c7adb3ee); physical tests are Jack's.
    - BW-153: 696af15 is already on main; the remaining localized-hint change is a decision, with no code written.
- Plan (strict up-to-date main means everything is serial):
  1. Merge #108 on green.
  2. Move #109 onto main, update it, and merge it on green.
  3. Then rebuild the record on the final main, commit it on docs/records-20261116, and open the PR. Its CI is the only run.
  4. Merge on green and confirm the post-merge main runs.
- UPDATE 2026-11-16 ~18:05Z (Claude):
  - PR #108 ci.yml 43920534790 is still in progress: Windows launcher tests success, Linux image gate running. CodeQL 43920527525 success 4/4.
  - #108 mergeStateStatus is BLOCKED (waiting on CI gate). #109 is unchanged (9f9da80f, base = #108's branch).
  - Ledger: rows 57 and 744 moved to STILL OPEN; rows 2272/2384 noted. Totals: 98/29/4/2.
  - The Notion pack's counts were updated; its 98 rows are unchanged.
- UPDATE 2026-11-16 18:54Z (Claude): PR #108 ci.yml 43920534790 is still in progress.
  - Linux image gate job 133486292241: step 7 (lint/types/tests/preview/launchers) took 17:38:56→18:45:49, 67 min. On main 9b9102e6 (job 133154406782) it took 46 min.
  - ISO build: 18:45:49→18:53:39. KVM verify started 18:53:39; it took ~12 min on main, so the expected finish is ~19:06Z. The job timeout is 120 min (19:38Z).
  - Check after completion: whether f663b8a4's fail-closed fakes caused the +21 min in step 7, or whether it was runner variance.
  - Records dry run on current main: clean (3 stale lines replaced, +1554); no owner path, hostname, email or secret.
- UPDATE 2026-11-16 19:05Z (Claude): PR #108 ci.yml 43920534790 attempt 1 FAILED. CodeQL 43920527525 success. Windows launcher tests success.
  - Linux image gate (job 133486292241): pytest 17406 passed / 16 skipped (65:44); ISO built; QEMU step 9 failed at 19:01:13Z. bios-quick_zero "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" (qemu-verify.sh:1435, send_key_for_marker release wait). After Return the erase reached WORKING/DONE, but the guest never acknowledged the release. This is the same symptom as run 41528619370 (bios-sata-usb, 2026-11-02, see the BW-129 section).
  - The PR changes 0 files under scripts/packaging/src/helper, so the ISO source is identical to main 9b9102e6, which passed QEMU.
  - Blacksmith's comment "test_boot_guard_rejects_false_identity_with_otherwise_selectable_target failed" is the gate's intentional NEGATIVE test (the beamo-wipe-negative copy, log line 1691, an expected failure), not a real failure.
  - Action: `gh run rerun 43920534790 --failed` at 19:04:56Z (attempt 2: Linux image gate + CI gate).
  - Step 7 at 67 min vs 31-46 min in the 5 prior runs: f663b8a4's helper is string checks only (4 test files), so this is runner variance.
  - Not yet decided: the release-ack race has now been seen twice; hardening qemu-verify.sh is a separate item (sits with the QEMU race hardening row, Jack's decision).
- UPDATE 2026-11-16 20:22Z (Claude): PR #108 attempt 2 (Linux image gate job 133539147963).
  - Step 7 succeeded, 19:05:21→20:14:14 (69 min); step 8 (ISO) succeeded, 20:14:14→20:21:34; step 9 (QEMU) started 20:21:34.
  - SLOW PYTEST, NOW SEEN TWICE (67 and 69 min, vs 31-46 min on the 5 prior runs; main 9b9102e6 was 45:24 for 17397 tests, attempt 1 was 65:44 for 17406). "Runner variance" is less likely.
  - The +9 tests come from test_fake_tool_shebang. Its helper only does string checks, and the CI log has no per-file durations (quiet progress lines cover only the small sub-runs), so the cause is not attributed.
  - OPEN NOTE, non-blocking: if it persists on main after merge, compare with `--durations=50` in a dispatch or locally on Linux (WSL down).
- UPDATE 2026-11-16 20:26Z (Claude): PR #108 ci.yml 43920534790 attempt 2 FAILED with the SAME QEMU glitch. NOT retried (Jack's instruction: do not retry blindly). PR #108 stays open, unmerged.
  - Linux image gate job 133539147963: pytest 17406 passed / 16 skipped (1:07:05); ISO built. Step 9 failed at 20:26:18Z: bios-everyday-repeat "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" (qemu-verify.sh:1435). Sequence: Return on LAST_CHANCE -> WORKING -> DONE, then no release ack within 20 s (key-up re-sent at 5 s and 10 s).
  - Occurrences of this release-ack glitch, all with no product change behind them:
    - run 41528619370 (2026-11-02, bios-sata-usb)
    - this run, attempt 1 (bios-quick_zero)
    - this run, attempt 2 (bios-everyday-repeat)
  - Main 9b9102e6 passed QEMU with identical ISO source (the PR changes 0 files in src/scripts/packaging/helper).
  - Hypothesis (unproven): both PR #108 attempts also ran pytest ~20 min slower than any recent run, so a slower runner class may widen the release-ack timing window.
  - #109 and the records PR are serialized behind #108 (strict up-to-date main), so they are blocked too.
  - DECISION FOR JACK, pick one:
    (a) one more failed-job rerun of 43920534790;
    (b) approve harness hardening in scripts/qemu-verify.sh (send_key_for_marker release wait), its own reviewed change and hosted run, under the QEMU race-hardening row;
    (c) leave #108 open.
- UPDATE 2026-11-16 ~20:55Z (Claude): review prep for the PR #108 decision WRITTEN at agent-tasks-20261108/qemu-release-ack-prep-20261116.md. Code and CI-evidence reading only; nothing run or rerun.
  - The serial logs show that the passing journeys emit one KEY_RETURN_RELEASED after WORKING, while the failing ones emit none, and QMP accepted every key-up.
  - The only KeyRelease bindings are on the root window, so no widget swallows the event.
  - tests.xml shows a median per-test slowdown of x1.48 vs main across unrelated Tk suites: the slow pytest was the runner, not #108.
  - Options (a)/(b1-3)/(c) are listed with risks. Claude recommends (a) once more; if it fails, (b1) plus a key-state diagnostic. Still Jack's decision.
- UPDATE 2026-11-16 21:28Z (Claude): Jack's decision: fix the QEMU harness first, do not just rerun. DONE as d52a25b0 on docs/pass16-incident-review-20261115 (PR #108, one push; bfee0259..d52a25b0).
  - ROOT CAUSE, from serial evidence across 15 journeys: every passing journey acknowledged Erase now's Return release between the first Working draw and Working's redraw once the erase launched. The failures sent key-up only after the 1 s poll saw Working; on slow runners (x1.48) it landed after that redraw and was never acknowledged. The key-up retries are no-ops, because the guest kernel drops a release for a key already up. The exact drop point inside X/Tk was not observed directly.
  - FIX: scripts/qemu-verify.sh start_erase_with_return. It releases on a new BEAMO_WIPE_RETURN_RESULT_CHECKING (0.1 s polling), keeps the release ack mandatory, still requires Working, never re-presses, and fails closed with a screendump. drive_report_export uses it. tests/test_audit_20260908_boot.py updated; tests/test_qemu_erase_start_release.py is new (6).
  - LOCAL CHECKS (Git Bash via a scratch pytest redirect plugin; WSL and System32 bash refused):
    - bash -n ok; ruff ok.
    - New tests 6/6. Break-the-fix: 5 fail on the old script.
    - The related files (audit_boot, diagnostic_markers, method_journeys, report_release_bound, usb_report_workflow) have identical failing sets vs bfee0259: 32 native-env failures in usb_report_workflow.
  - New PR run: ci.yml 43960441551 + CodeQL 43960430438 (head d52a25b0).
  - DISK: C: hit ~0.5 MB free at ~15:10 local. With the user's approval I deleted my own scratch exports (l10n, docsbranches, base108, sb-q12, sb-main), leaving ~5.4 GB free. Two l10n/de-review subfolders were "busy" and are left. The main consumer of C: is not identified (511 GB used).
- UPDATE 2026-11-16 22:27Z (Claude): PR #108 run 43960441551 (head d52a25b0) still IN PROGRESS. Windows launcher tests passed; CodeQL 43960430438 passed. Linux image gate is in step 7 (parallel lint/tests), running since 21:28:49Z (58 min; prior step 7 took 41-69 min). ISO build and QEMU (step 9) have NOT run yet, and the job timeout is 120 min. NEXT: on green, merge #108 pinned to d52a25b0, rebase #109 onto main and merge on green, open the records PR. Nothing merged yet.
- UPDATE 2026-11-16 23:07Z (Claude): run 43960441551 still IN PROGRESS. Step 7 passed (21:28:49-22:44:52Z, 76 min). Step 8 ISO build passed (22:44:52-22:54:22Z). Step 9 KVM/QEMU has been running since 22:54:22Z; at 13 min it is already past the point where attempts 1 and 2 failed (~4m44s). Expect the result ~23:12-23:17Z. Nothing merged yet. PR #102 was already MERGED, so no action is needed for it. C: free is 58.25 GB; I did not free that space.
- UPDATE 2026-11-16 23:13Z (Claude): PR #108 DONE.
  - Run 43960441551 passed every job: Windows launcher, the Linux image gate (step 9 KVM/QEMU 22:54:22-23:10:39Z) and the CI gate. CodeQL passed.
  - Step 12 (cache save) was skipped by its rule (push to main only).
  - Merged with --merge --match-head-commit d52a25b0569cd596f7172077d33cdd2b6cc5ed6c, giving merge commit 804caa28 (23:12:22Z).
- PR #109 is IN PROGRESS.
  - Base changed to main. Main 804caa28 merged cleanly into docs/q12-v0.2.14-20261115, and the push 9f9da80f..7eae40b0 contains only docs/ files.
  - New runs: ci.yml 43977365443 and CodeQL 43977358080.
  - NEXT: on all-green, merge with --merge --match-head-commit 7eae40b0b62eed127937f239587ea18d6a727843. Then open the records PR (item BW-BLANKET-APPROVAL-20261116).
  - PR #102 was already merged earlier; no action needed.
- UPDATE 2026-11-17 00:28Z (Claude): PR #109 run 43977365443 (head 7eae40b0) is still IN PROGRESS.
  - Passed so far: step 7 (23:13:36-00:16:50Z, 63 min), step 8 ISO (00:16:50-00:26:23Z), Windows launcher tests, and CodeQL.
  - Step 9 KVM/QEMU has been running since 00:26:23Z; expect the result ~00:39-00:44Z.
  - Not merged yet. NEXT: on green, merge #109 --match-head-commit 7eae40b0b62eed127937f239587ea18d6a727843, then open the records PR.
- UPDATE 2026-11-17 00:45Z (Claude): PR #109 DONE.
  - Run 43977365443 passed every job: the Linux gate including QEMU, Windows launcher tests, the CI gate and CodeQL.
  - Merged with --merge --match-head-commit 7eae40b0b62eed127937f239587ea18d6a727843, giving merge commit 212921e0 (00:43:03Z).
- Records PR #110 OPEN: branch docs/records-20261116, commit 69de0615, worktree scratchpad/wt-records.
  - The record was rebuilt on main 212921e0: 3 lines replaced, 1613 added, 0 conflicts, owner paths redacted.
  - NEXT: on green, merge #110 --match-head-commit 69de0615, then confirm the post-merge main runs (plan step 4).
  - Entries in this record written after the 00:4xZ rebuild are not in #110; they get carried by the next records PR.
- UPDATE 2026-11-17 00:52Z (Claude): Jack approved PR #110 at 6:52 PM CST: commit and merge on green. If a job fails, rerun only the failed jobs; no duplicate full rerun.
- UPDATE 2026-11-17 02:06Z (Claude): PR #110 DONE.
  - Run 43989987799 passed every job. Merged under Jack's 6:52 PM approval with --merge --match-head-commit 69de06154a7eac01e6cc4328e32ab37ae47aa4ea, giving merge commit c63c8a7e (02:06:34Z).
  - Main 212921e0 (#109) push run 43989868309 SUCCESS (all jobs, including the cache save); CodeQL 43989868098 SUCCESS.
  - Main c63c8a7e (#110) push runs were started by the merge; their conclusion is not yet observed.
  - The local-only worktree scratchpad/wt-records can be removed now that #110 is merged.
- UPDATE 2026-11-17 03:17Z (Claude): post-merge main c63c8a7e is GREEN.
  - CI 44000539670 passed every job: Windows launcher tests, the Linux image gate (QEMU step 9 03:03:09-03:15:43Z, cache save success) and the CI gate. CodeQL 44000539422 also passed.
  - The #108 -> #109 -> #110 plan is complete. No reruns were needed.

## BW-168-PROBE-IMPL-20261117 (Claude Opus 5.5, 2026-11-17 ~04:30-06:00Z): screen-awake probe IMPLEMENTED LOCALLY; NOT PUSHED; RUN IS JACK'S CALL

- Trigger: Jack's 10:00 PM CST queue-ahead. Next item in the ledger: row 5042 BW-168, "implement the opt-in QEMU_SCREEN_AWAKE journey locally (no run)". It needs neither WSL nor a Jack decision. Others: BW-187 needs Linux (WSL); BW-CLEANUP needs an explicit go; PR #93 is Jack's call.
- Local commit 88b36ed3 on feat/bw168-screen-awake-probe-20261117, base main c63c8a7e. Worktree: scratchpad/wt-bw168 (readiness clone; sparse, docs/evidence excluded). NOT pushed.
  - scripts/qemu-verify.sh:
    - drive_screen_awake plus helpers, run_screen_awake_journey, and a case on QEMU_SCREEN_AWAKE (0 by default, 1 runs the probe, anything else aborts).
    - boot_probe takes an optional QEMU_TARGET_BYTES (the Confirm token is recomputed for it) and an optional QEMU_TARGET_WRITE_BPS (throttle-group + throttle node). Without them the target argv is unchanged.
    - summary.txt gets screen_awake=pass only if the probe ran.
  - scripts/qemu_frame_check.py (new): stdlib PNG decoder and PASS-1/2/3 judge. Exits 0 PASS, 1 FAIL, 3 INCONCLUSIVE; writes screen-awake-verdict.json.
  - tests/test_qemu_screen_awake_probe_168.py (new, 29 tests): PNG filters, blank detection, each failure path, INCONCLUSIVE, a driver run against a fake guest and clock (no input between Working and the single Shift; frame times), runner sizing and validation, opt-in wiring (no workflow sets it), and the default target chain.
- Design versus the 2026-11-15 plan:
  - Target: sparse 4 GiB qcow2 throttled to 4 MiB/s, about 1024 s of erase. This replaces calibrating from timings, because the evidence serial logs carry no timestamps.
  - Not done:
    - Negative control (step 7, needs an f3e6b72 image).
    - LOW-2 redraw-latency observation (no serial timestamps).
    - power/display_blanking_change_failed is counted from the serial log only; the guest log isn't exported.
  - Frame-change check uses the whole frame, not just the progress area.
  - PASS-3 counts new BEAMO_WIPE_SCREEN_* markers. Unknown: whether the Done screen emits a screen marker on its own (that would be a false FAIL); a first run will show it.
- Found while testing (fixed before commit):
  - Release inventory test (pass20): a flat screen-awake-verdict.txt was not in publish_release_gcs._qemu_evidence_names. The verdict now goes to stderr. Probe evidence is flat .png/.json only, because ci-hosted.sh rejects subdirectories.
  - Accepted gap: bios-screen-awake-{serial,cmdline,qemu}.txt exist only in opt-in runs and are not in the publisher inventory (the indented boot_probe call is outside that test's scan). A release never sets QEMU_SCREEN_AWAKE.
- Checks (native Windows, Git Bash, scratch plugins; no WSL):
  - Passed: bash -n; ruff check.
  - New tests: 29/29 on the worktree and on a full-tree copy.
  - Related tests on a full tree (live_session_power, pass29, pass20, keyboard_layout, ci_hosted): bw168 fails 30 ⊂ main c63c8a7e fails 31. These are native-environment failures (os.O_CLOEXEC, Tk, not a git repo).
  - The wider run over all 44 qemu-verify test files showed only the pass20 difference (now fixed) plus sparse or flaky ones.
  - NOT RUN: any real QEMU/KVM run.
- NEXT (Jack):
  1. Approve pushing a PR. A PR to main starts the full ci.yml; the probe is not exercised there.
  2. Decide how to run it: the dispatch input or job in ci.yml is a workflow change. Note that the probe adds ~30 min, and the Linux job already runs ~100 min of its 120-min limit on slow runners, so it likely needs its own job. Hosted minutes are Jack's call.
- Ledger row 5042 (agent-tasks-20261108/wipe-completion-ledger-20261115.md) is effectively JACK-GATED now; I have not edited the ledger table.
- UPDATE 2026-11-17 05:23Z (Claude): rechecked main c63c8a7e.
  - CI 44000539670: completed success. Windows launcher tests, the Linux image gate (steps 7-12, including the trusted download cache save) and the CI gate all passed.
  - CodeQL 44000539422: success. 0 open PRs.
  - Ledger updated: rows 57 and 744 VERIFIED DONE; 5042 JACK-GATED; 5741 BW-187 is the only STILL OPEN row (it needs Linux/WSL).
  - No unblocked non-WSL, non-Jack item remains.

## BW-SECOND-PASS-C63-20261117 (Claude Opus 5.5, 2026-11-17 ~05:55-06:30Z): report-only review of main c63c8a7e (#108, #109, #110)

- Scope: reading only plus read-only GitHub API/asset reads (a ~1 MB ISO range read for the shim; three small checksum files). No fix, push, PR or rerun.
- Main CI after each merge was green: 804caa28 push 43977229529 (not in the record before now), 212921e0 push 43989868309, c63c8a7e push 44000539670. All three completed success.
- Q12 receipt (#109) matches the published release:
  - Tag v0.2.14 (annotated f7211d6a) peels to aecf8456. Published 2026-11-12T18:05:27Z by run 43259400038 (release, workflow_dispatch, success).
  - ISO and img.gz sizes and digests equal the GitHub asset digests. SHA256SUMS, .img.sha256 and .img.gz.sha256 equal the receipt.
  - Every 64-hex value in the README is in components.json or raw/. The grub.cfg hash matches.
  - Range-read shim from the published ISO: sha256 0fc347af..., security dir 19368 bytes = two WIN_CERTIFICATEs of 9792 and 9576 bytes. This matches the README's correction, which raw/ did not record.
  - Shim, GRUB, Debian CA and vendor dbx hashes equal the 0.2.12 receipt (docs/evidence/secure-boot-119/components.json).
- PR #94 review: the LOW-2 anchors (nwipe_runner.py:1571/1588/2198; sleep_inhibit.py:83/122/149) match the main source lines.
- Every SHA cited in the records and PR bodies is an ancestor of c63c8a7e.
- Redaction: the new files contain no owner path, hostname or email. The beamosupport.com mention at record line 79 is pre-existing (product support card).
- Findings, none fixed:
  - F1 (LOW, doc consistency): docs/secure-boot-acceptance.md:157 SB-NO-ANCHOR still gives "2023-only with no other authorization" as a no-anchor example. #109 corrected the shim to be signed under Microsoft UEFI CA 2023 too, so a db holding the 2023 third-party UEFI CA authorizes it. A tester could expect REJECT where accept is inferred. Suggest "Windows-only (no third-party UEFI CA 2011 or 2023)" in a later docs PR; Jack's call.
  - F2 (records staleness, expected): main's record ends at the 00:28Z entry (#109 "not merged yet"). It lacks the #109/#110 merges and main runs. The section headings BW-PASS16-INCIDENT-REVIEW and BW-Q12-PR94-BW168 still say "NOT PUSHED". The next records PR carries it.
  - F3 (PR text): #108's Summary says "Docs and tests only; no product code changes", but d52a25b0 also changed scripts/qemu-verify.sh (CI harness, not shipped). The added section discloses it. #109's stacking note is out of date after the rebase. Merged PRs; no action.
- Genuine product/code defect found: none.
- UPDATE 2026-11-17 ~06:40Z (Claude): Jack asked at 00:22 CST for a second records PR. It uses branch docs/records-20261117 off main c63c8a7e.
  - It carries the #109 and #110 merges, the main runs after them, BW-168-PROBE-IMPL (local only, unpushed) and the BW-SECOND-PASS-C63 findings.
  - It also updates the stale "NOT PUSHED" / "PRs OPEN" section headings.
- UPDATE 2026-11-17 06:25Z (Claude): records PR #111 OPEN.
  - Branch docs/records-20261117, commit a7caece5, worktree scratchpad/wt-records2. It changes 1 file: +79/-4 vs main c63c8a7e, 0 conflicts, redacted.
  - Runs: ci.yml 44030992460 and CodeQL 44030987837 (started 06:24Z).
  - NOT merged; merging needs Jack's approval (not given in the 00:22 CST request).
  - NEXT: on green with approval, merge --match-head-commit a7caece5. Lines in this record written after 06:2xZ are not in #111.
- UPDATE 2026-11-17 ~06:58Z (Claude): non-WSL fallback (00:51 CST request): records reconciliation and Notion verify-sweep prep. Local files only; nothing posted to Notion (no connector) and nothing pushed.
  - Notion pack agent-tasks-20261108/notion-wipe-markoff-evidence-20261115.md:
    - Re-verified every cited run ID live: 46 runs, 43 success. The 3 failures are cited on purpose:
      - 42577287668 is the failing run the fix closed;
      - 43749135479 and 43765377861 are the "segfault did not recur" runs. Their Linux job logs show 0 segfault lines; they failed 9 unrelated tests, and in another part of step 7, respectively.
    - Every cited PR merge SHA matches GitHub, and all are on main.
    - CORRECTED: the BW-129-TOKEN comment said "SATA release-ack risk closed by 42602052511". The race recurred on 2026-11-16 (43920534790) and was fixed by #108 (d52a25b0 / 804caa28; first passing hosted QEMU run 43960441551).
    - ADDED: A17 #108 (row 744), A18 #109 (rows 2272/2384, publication only; the rows stay JACK-GATED) and A19 #110 (row 57), each with its PR, CodeQL and main runs.
    - HOLD: BW-168, BW-187, rows 2272/2384, the cleanup phase and PR #111. Counts are now 100/30/1/2.
  - Ledger: rows 2272/2384 got UPDATE notes (receipt and review merged via #109; still JACK-GATED). Recount from the tables: 133 = 100 VERIFIED DONE / 30 JACK-GATED / 1 STILL OPEN (5741 BW-187) / 2 SUPERSEDED. The stale 112-row summary line got a recount.
  - Code scanning: 0 open alerts on main.
  - Backups of the pre-edit pack and ledger are in the scratchpad: pack-backup-20261117.md and ledger-backup2-20261117.md.
- UPDATE 2026-11-17 07:25Z (Claude): PR #111 run 44030992460 is still IN PROGRESS.
  - Passed: Windows launcher tests, CodeQL (4/4), step 7 (06:24:54-07:13:42Z) and step 8 ISO (07:13:42-07:19:46Z).
  - Step 9 QEMU has been running since 07:19:46Z.
  - Fallback work: there is still no Notion connector (ToolSearch "notion" finds none). Commit sweep of the pack: 142 cited commit IDs, 137 on main. The other 5 are cited on purpose:
    - 57bac5a, the pre-restack branch SHA of f5bfcf30;
    - 7f2f2a48 and bf2b4909, the old unscrubbed commits for an optional GitHub Support purge;
    - 88b36ed3 and a7caece5, the unpushed BW-168 commit and PR #111's head, both on the hold list.
- UPDATE 2026-11-17 07:33Z (Claude): PR #111 run 44030992460 is GREEN on head a7caece588ad97cd4fa0eeecaf0192fcc45172cb.
  - Passed: Windows launcher tests; the Linux image gate (step 7 06:24:54-07:13:42Z, step 8 ISO -07:19:46Z, step 9 KVM/QEMU 07:19:46-07:32:05Z, evidence steps); the CI gate (07:32:22Z); CodeQL 44030987837 (4/4).
  - Step 12 (cache save) was skipped by its push-to-main-only rule.
  - mergeStateStatus is CLEAN; main is still c63c8a7e, so the branch is up to date.
  - MERGE READY, awaiting Jack's approval. Not merged.
  - NEXT, on approval: gh pr merge 111 --merge --match-head-commit a7caece588ad97cd4fa0eeecaf0192fcc45172cb, then confirm main's push runs.
- UPDATE 2026-11-17 ~10:25Z (Claude): non-WSL fallback, local files only (nothing pushed, no PR). PR #109 re-collected live: MERGED 2026-11-17 00:43:03Z as 212921e044ca79ee2e5c21966bcdd061b40a30d2 (head 7eae40b0); main push runs 43989868309 (ci.yml) and 43989868098 (CodeQL) success. PR #111 unchanged: OPEN at a7caece5, run 44030992460 success, CodeQL pass, main c63c8a7e, CLEAN; still NO Jack approval, NOT merged. Fixed the Notion pack header run count (said 46 runs / 3 failures; the pack cites 59 run IDs: 55 success, 4 failure, two of them cited in A13 only for the segfault check). Re-verified with scratchpad pack_verify.py: 59 runs, 55 success, 4 failure, every failure now explained in the pack. Ledger totals unchanged: 133 = 100 VERIFIED DONE, 30 JACK-GATED, 1 STILL OPEN (BW-187), 2 SUPERSEDED. Next: merge #111 only on Jack's approval pinned to a7caece5; then the cleanup phase (Jack's call).
- UPDATE 2026-11-17 10:51Z (Claude): PR #111 MERGED on Jack's blanket approval (relayed 04:52 CST, pinned to a7caece5): `gh pr merge 111 --merge --match-head-commit a7caece588ad97cd4fa0eeecaf0192fcc45172cb`, merged 10:51:11Z as 4b35056b6bb1ad0d3bcb722981749689a742990d (parents c63c8a7e + a7caece5). Pre-merge re-verify 10:50Z: head a7caece5 (1 commit), run 44030992460 success, CodeQL + 4 Analyze pass, CLEAN, main c63c8a7e. Main push runs queued: ci.yml 44068634926, CodeQL 44068633687; result NOT YET COLLECTED. Open code-scanning alerts: 0. Local-only, not on main: this record's entries from 06:25Z on, the Notion pack header fix, BW-168 88b36ed3. Next: collect 44068634926/44068633687; cleanup phase is Jack's call.
- UPDATE 2026-11-17 11:25Z (Claude): main runs on 4b35056b at 11:22Z: CodeQL 44068633687 COMPLETED SUCCESS (4 Analyze jobs); ci.yml 44068634926 IN PROGRESS (Windows launcher tests success; Linux image gate on step 7 since 10:51:28Z). Not restarted. Second-pass prep checklist saved locally: agent-tasks-20261108/second-pass-prep-main-4b35056b-20261117.md (report-only; run once 44068634926 lands).
- UPDATE 2026-11-17 12:10Z (Claude): main ci.yml 44068634926 on 4b35056b attempt 1 FAILED (11:55:07Z). Windows launcher tests success; Linux image gate steps 7-8 success, step 9 (BIOS/UEFI QEMU) FAILED at 11:54:49Z in journey bios-sata-usb: "never emitted a new exact marker BEAMO_WIPE_RETURN_RESULT_CHECKING" (qemu-verify.sh start_erase_with_return); step 12 skipped after the failure; CI gate failed as a consequence. CodeQL 44068633687 success. Root cause (harness, not product): the guest serial shows LAST_CHANCE -> SCREEN_CHECKING -> RETURN_RESULT_WORKING -> SCREEN_WORKING -> SCREEN_DONE, i.e. the app accepted the one Erase now press and the erase finished, but the pre-erase check completed inside the Return handler, so the app reported RETURN_RESULT_WORKING instead of RETURN_RESULT_CHECKING. start_erase_with_return (added by PR #108, d52a25b0) accepts only CHECKING, held Return for its 20 s limit (173 autorepeat releases, no extra action: no RETURN_RESULT_DONE), then failed. Same tree as a7caece5, whose PR run 44030992460 passed: an intermittent harness race. Handling per the standing main-CI rule: failed-job-only rerun `gh run rerun 44068634926 --failed` at ~12:08Z (attempt 2: Linux image gate queued; Windows job kept). No full rerun, no merge. Evidence saved in the session scratchpad: main-4b35-failed.log, main-4b35-step9.log, main-4b35-artifacts/. Proposed fix (NOT made; code + PR need Jack's approval): in start_erase_with_return, accept a new RETURN_RESULT_CHECKING OR a new RETURN_RESULT_WORKING as the single accepted press, then key-up at once; keep the release and Working checks. Item ID: BW-QEMU-RETURN-WORKING-20261117, owner Jack (approval). Second-pass checklist (agent-tasks-20261108/second-pass-prep-main-4b35056b-20261117.md) NOT run: main is not green.
- UPDATE 2026-11-17 13:20Z (Claude): main ci.yml 44068634926 attempt 2 (failed-job-only rerun) GREEN on 4b35056b: Linux image gate success 12:06:22-13:13:16Z (step 7 tests 12:06:30-12:53:49Z, step 8 ISO -13:00:20Z, step 9 BIOS/UEFI QEMU 13:00:20-13:13:10Z, steps 10-11 success, step 12 trusted cache save success), CI gate success 13:13:26Z, Windows launcher tests success (kept from attempt 1). Second-pass checklist (agent-tasks-20261108/second-pass-prep-main-4b35056b-20261117.md) RUN: all 16 PR/main runs for #108-#111 completed success (44068634926 on attempt 2); main step 12 success on 43977229529/43989868309/44000539670/44068634926 and skipped by rule on the 4 PR runs; first-parent chain 804caa28 -> 212921e0 -> c63c8a7e -> 4b35056b with the expected parents; #111 diff = unfinished-work.md only (+79/-4), tree(4b35056b) == tree(a7caece5); 0 open code-scanning alerts; no open PRs; v0.2.14 still latest, tag peels to aecf8456, release run 43259400038 success; no bw168 branch on origin. Ledger 133 = 100 VERIFIED DONE / 30 JACK-GATED / 1 STILL OPEN / 2 SUPERSEDED, CRLF intact. Pack re-verify against 4b35056b: 59 runs (55 success, 4 failure, all explained), 20 PRs all MERGED, 142 SHAs resolve. Pack's two stale #111 notes (A19 note, HOLD list) updated locally (backup pack-backup-0716.md in the session scratchpad). Still open: BW-QEMU-RETURN-WORKING-20261117 (harness fix, Jack approval); records PR for local entries since 06:25Z (Jack approval); cleanup phase (Jack); BW-168 push (Jack); BW-187 (WSL parked).
- UPDATE 2026-11-17 ~14:00Z (Claude): records PR draft prepared LOCALLY (Jack asked at 07:57 CST; NOT pushed, NO PR until Jack approves).
  - Branch docs/records-20261117b off main 4b35056b, worktree scratchpad/wt-records3. It changes only this file.
  - It carries the entries above from 06:25Z onwards: the #111 merge (4b35056b), main runs 44068633687 (CodeQL, success) and 44068634926 (ci.yml: attempt 1 failed in QEMU bios-sata-usb, attempt 2 failed-job-only rerun success), the second-pass checklist results and BW-QEMU-RETURN-WORKING-20261117 below.
  - Correction to the ~06:58Z entry: the pack cites 59 run IDs, not 46 (55 success, 4 failure: 42577287668 and 43920534790 cited as failures; 43749135479 and 43765377861 cited only for the segfault check). The pack header was fixed locally at ~10:25Z.
  - Correction to the second-pass prep file: main's record at 4b35056b does not mention PR #111 at all (it was written before the PR existed), rather than calling it open.
  - NEXT, on Jack's approval: push the branch, open the PR, and merge only on green, pinned to its head.

## BW-QEMU-RETURN-WORKING-20261117 — QEMU Erase now step accepts only RETURN_RESULT_CHECKING (DONE: PR #112, MERGED AS fc87299b)

- ID/status: BW-QEMU-RETURN-WORKING-20261117, DONE 2026-11-17 (harness defect, not a product defect): fixed by PR #112, merged as fc87299b; see the 16:02Z UPDATE below. The original entry follows unchanged.
- Date/author: 2026-11-17 / Claude. Repo BeamoTech/beamo-wipe, main 4b35056b, file scripts/qemu-verify.sh (start_erase_with_return, added by PR #108 d52a25b0).
- Evidence: main ci.yml 44068634926 attempt 1, Linux image gate step 9, journey bios-sata-usb, 11:54:49Z: "QEMU bios-sata-usb never emitted a new exact marker BEAMO_WIPE_RETURN_RESULT_CHECKING", "ABORT: qemu verification failed at line 1589". The guest serial shows SCREEN_LAST_CHANCE -> SCREEN_CHECKING -> RETURN_RESULT_WORKING -> SCREEN_WORKING (3) -> SCREEN_DONE (2): the app accepted the one Erase now press and the erase finished. The pre-erase check completed inside the Return handler, so tk_wizard.py emitted BEAMO_WIPE_RETURN_RESULT_{screen} with screen WORKING, not CHECKING. The harness then held Return for its 20 s limit (173 autorepeat releases; no RETURN_RESULT_DONE, so no extra action) and failed. Same tree as a7caece5, whose PR run 44030992460 passed; attempt 2 of 44068634926 passed.
- Acceptance criteria: start_erase_with_return treats a new RETURN_RESULT_CHECKING OR a new RETURN_RESULT_WORKING as the single accepted press and sends key-up at once; it keeps the mandatory fresh KEY_RETURN_RELEASED and the Working check, and still never repeats the press. A regression test covers both marker orders. Local pytest passes; the hosted Linux image gate passes on the PR head.
- Next action: on Jack's approval, implement it on a new branch off main, run local tests, then push and open a PR.
- Blocker/owner: Jack (approval for the code change, push and PR). Until then a hosted run can fail the same way; handle it failed-job-only.
- UPDATE 2026-11-17 16:02Z (Claude): Jack's full approval (relayed ~14:25Z): finish all agent-actionable items, merge on green. WSL stays PARKED (correction 09:54 CST): BW-187 uses the non-WSL route.
  - BW-QEMU-RETURN-WORKING-20261117 DONE in PR #112 (head d62e391008f87c383bc6f5f47fea052ddf74618f; scripts/qemu-verify.sh + tests/test_qemu_erase_start_release.py). PR ci.yml 44108807495 success (step 7 tests 14:57:45-15:36:57Z, step 8 ISO, step 9 QEMU -15:57:40Z, CI gate), CodeQL 4/4 success. MERGED 16:00:07Z as fc87299b4455dafde46e25aad41eed71b7ed1825 with --match-head-commit. Main push runs: ci.yml 44120735113, CodeQL 44120734523 (in progress at 16:01Z; collect). Local native: the two new fail-closed tests time out on Windows under load (Git Bash spawn cost); they pass on Linux in step 7.
  - DE GLANCE_STARTED_AGO fix: PR #113 (l10n/de-glance-laufzeit-20261117, head ade00e6d on fc87299b): "Vor {text} gestartet" -> "Laufzeit: {text}" per docs/translations.md; tests pin minutes/days/under-a-minute. Local native: no new failures vs main (21 files). Merge on green pinned to its head.
  - Next: records PR (refresh docs/records-20261117b after #113), BW-187 hosted QEMU erase-another journey (non-WSL), cleanup phase (baseline = main hosted green), Jack-staging handoff (cert purchase, physical acceptance, publishing). Notion marking blocked: no Notion connector in this session.
- UPDATE 2026-11-17 17:50Z (Claude): hosted QEMU flakes, failed-job-only reruns per the standing rule.
  - Main ci.yml 44120735113 on fc87299b (after #112) attempt 1 FAILED: steps 7 (17414 passed) and 8 OK; step 9 bios-quick_zero "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" (scripts/qemu-verify.sh:1602 start_erase_with_return): accepted via RETURN_RESULT_CHECKING at 17:27:13Z, key-up sent, no fresh release ack in 20 s, but the erase reached Working and Done. This is the original lost-release race (#108's subject) on the unchanged CHECKING path, not the #112 WORKING path. Rerun --failed at ~17:47Z (attempt 2).
  - PR #113 ci.yml 44120852587 attempt 1 FAILED: steps 7 (17414 passed) and 8 OK; step 9 bios-troubleshoot-usb "never selected the troubleshoot boot entry" (drive_troubleshoot_boot): the guest booted the NORMAL entry (no BEAMO_WIPE_SAFE_VIDEO=1; it reached Owner and took 28 harness Returns). BIOS boot-menu key race (t then Return each second): a Return reached the menu before the t. Unrelated to #113's one German string. The blacksmith-sh "1 test failure" comment is the intended negative mutant test. Rerun --failed at ~17:40Z (attempt 2).
  - NEW item BW-QEMU-FLAKES-20261117 (OPEN, harness): (a) lost KEY_RETURN_RELEASED after CHECKING (app emits it from an after_idle callback bound on root <KeyRelease-Return>; a release during the Last chance -> Checking -> Working redraw can be missed); (b) BIOS troubleshoot/speech boot-menu key race. Acceptance: root-cause each with guest evidence and fix without weakening the release/no-repress requirements; needs iterating on a KVM worker (no local QEMU: WSL parked). Owner: Claude (approved), cost: hosted iterations.
  - Cleanup phase started. Baseline: hosted main green 44068634926 on 4b35056b; native per-file failure sets on base copy 4b35056b. Batch 1 (dead code) local commit b3d9750c on cleanup/dead-code-tk-20261117: remove the unused TkWizard._cycle_text_size; native text-size/help-menu/dead-code/ui-system tests: no new failures. Batch 2 (redundant constructs) local commit 074afad2 on cleanup/redundant-constructs-20261117: 6 files, 9+/12-, outside discover/safety/nwipe_runner/wizard; ruff and mypy (61 files) clean; 94 related test files natively: no consistent new failure (release_manifest cases flip run to run on both sides; the change merges two identical branches).
  - BW-187 non-WSL acceptance: local commit e47f6da3 on test/owner-carry-two-disk-dry-run-187: tests/test_owner_carry_two_disk_dry_run_187.py runs a full two-disk dry run through app._run_session with the shipped DryRunRunner (no injected results); passes natively with the 28 existing BW-187 tests. PR after #113 so hosted Linux runs it.
  - Jack staging handoff written: agent-tasks-20261108/jack-staged-handoff-20261117.md (cert purchase, physical acceptance, 0.2.15 publication).
- UPDATE 2026-11-17 ~18:10Z (Claude): five unnumbered Wipe Notion Done rows (Sept 2026, old BeamoINT URLs that redirect here) settled from live gh/git; none has a ledger row (pre-ledger), so no Ref is assigned. PR #4 merged 2026-09-08 as 7bc73a0c; PR #5 merged 2026-09-09 04:10:49Z as 042dbf23 (tree = head e931d6da); PR #6 merged 04:11:04Z into its stacked base, with its change on main as 3ae7d775 (tree = head 84ed2dde); all five evidence folders exist on main. Row 1 (cross-platform, PR #5): historical, keep as the PR #5 row. Row 2 (UI pass, PR #4): historical, keep. Rows 3 (verify pass 2) and 4 (PR #5 python-tests fix): duplicates of row 1. Row 5 (UI pass 2, PR #6): historical, keep, and correct "OPEN" to merged. Written into the Notion pack ("Unnumbered September rows"); Notion itself is not edited (no connector). Ledger totals unchanged (133).
- UPDATE 2026-11-17 ~19:30Z (Claude): PR #113 (German "Laufzeit") merged as 91fc285f, pinned to head ade00e6d after its required check passed. Main fc87299b ci.yml 44120735113 attempt 2 (failed-job rerun) FAILED: bios-troubleshoot-usb booted the normal entry (BW-QEMU-FLAKES part b), the same as PR #113 run 44120852587 attempt 1. Main 91fc285f ci.yml 44218469728 in progress at this note; CodeQL 44218468822 completed.
  - BW-QEMU-FLAKES part (b) fix: PR #114, branch ci/bios-boot-hotkey-atomic-20261117, head 938bf06d (worktree scratchpad wt-flk). On BIOS the hotkey and Return go in one QMP input-send-event; UEFI sends the hotkey only; a kiosk boot without the requested entry's marker stops the keys and fails. Native: all 45 qemu-verify test files show no new failures against base 91fc285f (kiosk safe-video cases fail natively on both). The Unix-socket payload test is Linux-only; I checked the payload with an in-process fake. Next: merge on green, pinned to head; then the queue (BW-187 e47f6da3, cleanup b3d9750c, 074afad2, records, BW-168, 0.2.15 staging).
  - BW-QEMU-FLAKES part (a) remains OPEN: lost KEY_RETURN_RELEASED after RETURN_RESULT_CHECKING (44120735113 attempt 1, bios-quick_zero: CHECKING at 17:27:13, erase reached Done, no new release within 20 s). Candidate (unproven): the Checking->Working redraw destroys the focused widget before the key-up is routed. Next step: a guest diagnostic marker in _on_return_release, so a recurrence shows whether Tk received the release. This touches safety-sensitive key handling and is not done yet.
- UPDATE 2026-11-17 ~21:00Z (Claude): main 91fc285f ci.yml 44218469728 FAILED: bios-speech-usb never selected the speech entry (the same BIOS boot-menu race). PR #114 (part b fix) passed every check on its head 938bf06d and was merged pinned, as b8b852c6. BW-QEMU-FLAKES part (b) is fixed pending a green main run on b8b852c6; part (a) remains OPEN (see the 19:30Z note). BW-187 test rebased to 3b7ce33c on b8b852c6 (native: 29 #187 test files pass) and opened as PR #115; merge on green, pinned. Then: cleanup b3d9750c, 074afad2, records, BW-168, 0.2.15 staging.
- UPDATE 2026-11-18 ~04:50Z (Claude): main b8b852c6 ci.yml 44229797887 SUCCESS (the first green main since the BIOS boot-menu fix); CodeQL 44229797586 success. PR #115 (BW-187 two-disk dry-run test) passed every check on head 3b7ce33c and was merged pinned, as daa9e01c. BW-187 acceptance (non-WSL route) is done pending the main run on daa9e01c. Cleanup batch 1 rebased to e9b657f0 (wt-c1): ruff clean; mypy on tk_wizard.py gives the same 137 errors on base b8b852c6 and on the branch; the native comparison of 40 related test files vs base worktree base-b8b8 is running. Open it as its own PR when no new failures show.
- UPDATE 2026-11-18 ~05:30Z (Claude): cleanup batch 1 opened as PR #116 (branch cleanup/dead-code-tk-20261117, head 146565c8 on daa9e01c). Native comparison vs base b8b852c6 over 40 Tk/UI test files: the branch-only case lowres[owner-size2] fails on base too when run alone (Windows os.O_CLOEXEC), so it is run-order noise; mypy 137 = 137. The only other references to _cycle_text_size are frozen docs/evidence "before" copies (preserved). Merge on green, pinned; then batch 2 (074afad2), records, BW-168, 0.2.15 staging.
- UPDATE 2026-11-18 ~07:00Z (Claude): main daa9e01c ci.yml 44238299024 SUCCESS. PR #116 (cleanup batch 1) passed every check on head 146565c8 and was merged pinned, as 6265dfa3. Cleanup batch 2 rebased to 290354b5 on 6265dfa3 (wt-c2): ruff clean; all three unquoted-annotation files have `from __future__ import annotations`; module imports ok (with the fcntl shim); mypy 158 = 158 vs base. The native comparison over 117 related test files (branch vs base-b8b8 at 6265dfa3) is running; open the PR if no new failures show.
- UPDATE 2026-11-18 ~08:30Z (Claude): cleanup batch 2 opened as PR #117 (branch cleanup/redundant-constructs-20261117, head 290354b5 on 6265dfa3). Native comparison over 117 files: the only differences were release bundle/manifest tests, which flip on both sides across 3 sequential runs each; engine1-False also fails on base in 2 of 4 solo runs ("cannot safely read" on Windows). Merge on green, pinned. Next: records PR (refresh docs/records-20261117b to cover #113-#117 and the BW-QEMU-FLAKES state), BW-168, 0.2.15 staging. BW-QEMU-FLAKES (a) still OPEN.
- UPDATE 2026-11-18 (Claude): records PR. This PR carries every record entry written since PR #111, which was merged as 4b35056b. It supersedes the unpushed draft branch docs/records-20261117b (19b58512).
  - Merged since #111, each pinned to its head after its checks passed:
    - #112, the QEMU RETURN_RESULT_WORKING fix (fc87299b);
    - #113, the German "Laufzeit" wording (91fc285f);
    - #114, the BIOS boot-menu hotkey fix (b8b852c6);
    - #115, the BW-187 two-disk dry-run test (daa9e01c);
    - #116, cleanup batch 1, dead code (6265dfa3);
    - #117, cleanup batch 2, redundant constructs (af7d77f4).
  - Main CI was green on b8b852c6, daa9e01c and 6265dfa3. Cleanup phase: the baseline was main green at 4b35056b. Each batch was one small single-area PR with the full ci.yml gate, merged on green, and judged locally by comparing which tests failed against a clean main copy. No further cleanup batch is queued: the remaining candidates are readability-neutral or in safety modules, so they were left alone.
  - BW-187: the non-WSL acceptance is done via #115, which runs a full two-disk dry run through the app loop with the shipped DryRunRunner. WSL stays parked by Jack.
  - Remaining agent queue:
    1. BW-QEMU-FLAKES part (a) diagnostics;
    2. the BW-168 push and hosted run (local commit 88b36ed3);
    3. the 0.2.15 release staging PR: version bump and notes, without dispatching release.yml.
  - Jack-only items, staged and not done: the code-signing purchase (#182), real-PC and physical acceptance (121 rows NOT TESTED), and publishing 0.2.15.
  - Blocked: Notion mark-off (no Notion connector in the agent session); rows 2272/2384 (Jack's decisions).

## BW-QEMU-FLAKES-20261117 — two intermittent QEMU harness races (PARTS B AND C DONE; PART A REOPENED 2026-12-02 AS AN X/INPUT LOSS; PART A CLOSED 2026-12-03 AS A KNOWN HARNESS FLAKE, SEE BW-CLOSE-20261203)

- ID/status: BW-QEMU-FLAKES-20261117. Harness defects, intermittent; not product defects.
- Date/author: 2026-11-17 / Claude. Repo BeamoTech/beamo-wipe, file scripts/qemu-verify.sh.
- Part (b), BIOS boot-menu key race: DONE.
  - Evidence: main ci.yml 44120735113 attempt 2 and PR #113 run 44120852587 attempt 1: bios-troubleshoot-usb booted the normal entry ("never selected the troubleshoot boot entry", 58 Returns sent into the wizard). Main 91fc285f run 44218469728: bios-speech-usb "never selected the speech boot entry".
  - Cause: T or S and then Return were sent as two taps 0.4 s apart. The hotkey could be dropped before the guest keyboard was ready, and the Return then booted isolinux's default.
  - Fix: PR #114, head 938bf06d, merged as b8b852c6. On BIOS the hotkey and Return go in one QMP input-send-event command; UEFI sends GRUB's hotkey only. If the kiosk starts without the requested entry's marker, the probe stops sending keys and fails. Test: tests/test_qemu_boot_hotkey_atomic.py.
  - Verified: main ci.yml on b8b852c6 (44229797887), daa9e01c (44238299024) and later commits passed.
- Part (a), lost KEY_RETURN_RELEASED after the accepted Erase now press: OPEN.
  - Evidence: main ci.yml 44120735113 attempt 1, bios-quick_zero. RETURN_RESULT_CHECKING arrived at 17:27:13Z and the key-up was sent; there was no fresh release acknowledgement in 20 s, but the erase reached Working and Done.
  - Candidate cause (unproven): the Checking -> Working redraw destroys the X11 event target before the key-up is routed. TkWizard._on_return_release acknowledges at after_idle; the Space path already uses after(25) for a similar starvation.
  - Acceptance criteria: guest evidence names the layer that loses the release, and a fix keeps the one-press, mandatory-release and no-repress requirements. The hosted gate passes.
  - Next action: add a diagnostic BEAMO_WIPE_KEY_RETURN_RELEASE_RECEIVED marker in _on_return_release, so a recurrence shows whether Tk received the release. It touches the safety-sensitive key handling, so it gets its own PR and tests.
  - Blocker/owner: Claude (approved). Needs hosted KVM runs; there is no local QEMU (WSL parked by Jack). Until then, handle a recurrence with a failed-job-only rerun.
- UPDATE 2026-11-18 (Claude): the #119 diagnostics merged as 0804a418. Part (a) recurred on main b0fe7c59: ci.yml run 44331845385, bios-extra, "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" after RETURN_RESULT_CHECKING on the Erase now press.
  - Counts for that boot: KEY_RETURN_RELEASE_RECEIVED=49, KEY_RETURN_RELEASE_SUPERSEDED=44, KEY_RETURN_RELEASED=5. RECEIVED equals SUPERSEDED plus RELEASED, so no release was pending: the KeyRelease for this press never reached the root `<KeyRelease-Return>` binding.
  - This rules out the after_idle candidate. The release is lost below Tk's binding: QEMU input, the guest kernel or X server, or X focus delivery during the Checking transition.
  - Not rerun (status-only instruction). The next main push (0b78aa85, the #122 merge) runs the gate again.
  - Next action: a follow-up harness/UI PR that keeps the one-press, mandatory-release and no-repress requirements, after the 0.2.15 prep PR unless Jack reorders.
- UPDATE 2026-11-19 (Claude): layer diagnostics merged. PR #124 (branch diag/return-release-focus-xinput-20261118, head b8227b2a) merged pinned as 85a880cd at 01:16:19Z after its PR run 44424656881 and CodeQL passed. The first head f4aa4136 failed one new test only (run 44414805423: _drive_to stops at Last chance for Done); b8227b2a fixed the test.
  - Guest: the kiosk logs BEAMO_WIPE_APP_FOCUS_LOST (plus _RETURN_HELD while Return is held) when Tk's focus leaves the application, and BEAMO_WIPE_APP_FOCUS_REGAINED. On Done, only when sys_vendor is QEMU, it scans the bounded tail of the Xorg log and emits XINPUT_LOG_SCANNED or XINPUT_LOG_MISSING, plus XINPUT_LAGGING, _SYN_DROPPED, _CLIENT_BUG and _KERNEL_BUG per warning class found. No log text leaves the guest; a customer PC never reads the log.
  - Host: the QEMU marker summary lists every new marker. On a lost release, start_erase_with_return waits up to 60 s for Done, sending no key, so those markers are captured; the journey still fails.
  - Main CI on 85a880cd (44435632796) was in progress when this was written.
  - Next action: on the next recurrence, read the APP_FOCUS_* and XINPUT_* counts in the failed case's summary, then fix the named layer without weakening one press, mandatory release or no repress. Blocker: needs a recurrence on hosted KVM runs; no local QEMU (WSL parked by Jack).
- UPDATE 2026-11-25 (Claude Opus 5.5): first recurrence with the #132 serial-drop diagnostics (part c), on main 0813339f, `ci.yml` 44773974948 (classified under BW-MAIN-CI-0813339F).
  - Case `bios-extra-repeat`: the Erase now press was accepted and the erase reached Done, but SERIAL_MARKER_DROPPED_EAGAIN sits exactly where SCREEN_CHECKING and RETURN_RESULT_CHECKING should be. The host missed the acceptance marker and failed the journey.
  - Named layer: the guest's non-blocking write to the QEMU serial port (`emit_serial_marker`, O_NONBLOCK, EAGAIN) during the Last chance -> Checking transition. Not Tk, X input or focus (no APP_FOCUS_*/XINPUT_* warnings).
  - New sub-item BW-QEMU-FLAKES part (c), OPEN: serial marker loss on EAGAIN.
    - Acceptance: a marker the guest emits during a QEMU journey reaches the host, or its loss can no longer fail an accepted press, without weakening one press, mandatory release or no repress, and the hosted gate passes.
    - Candidate fixes (not chosen): retry the write briefly on EAGAIN before counting a drop; or carry the drop count in the marker. Accepting SCREEN_WORKING alone as acceptance evidence is NOT proposed, because it would hide a lost press result.
    - Next action: a separate diag/harness PR with tests. It touches the diagnostics used by the safety journeys, so it needs its own review. Not started.
  - Part (a) (lost key release, no drop) stays OPEN, unchanged.
  - UPDATE 2026-11-26 (Claude Opus 5.5): part (c) triage prep (no source change).
    - Evidence kept on the Linux host under `~/.cache/beamo-wipe-evidence/`: the failing 0813339f run's full qemu-evidence plus job log (SHA256SUMS, 55 files; artifact expires 2026-11-27), and ci-evidence from 12 green `ci.yml` runs (2026-11-20 to 2026-11-26). Triage note: `qemu-flakes-c-TRIAGE.md` there (host-local, not committed).
    - Drops are routine: 11 of the 12 green runs contain drop markers (26 drop lines). All 26 are in the report-export step (report USB hot-plugged, Space held); those boots passed because no awaited marker was lost. The 0813339f failure is the only drop seen at Last chance -> Checking.
    - Key-release diagnostics (KEY_RETURN_RELEASE_RECEIVED/_SUPERSEDED, KEY_SPACE_RELEASE_RECEIVED; #119/#124) are 62% of all marker lines (14404 of 23346), one per X autorepeat release while a key is held.
    - ttyS0 speed is never set (no `console=ttyS0,<baud>`, no stty; serial-getty masked). `emit_serial_marker` opens ttyS0 O_NONBLOCK per marker on the Tk UI thread and counts EAGAIN as a drop. diagnostics.py, qemu-verify.sh, ui/ and the kiosk script are unchanged from 0813339f to 51ab7a72, so the defect is live.
    - Hypotheses (unproven): the UART transmit buffer fills when marker traffic meets a short guest stall; the default port speed may throttle draining (unverified for QEMU's 16550 model with a file backend).
    - Fix options (not chosen): bounded wait on EAGAIN (UI thread; small, tested bound); ordered background writer; aggregate per-autorepeat diagnostics while keeping the host's printed counts; set a QEMU-only port speed. Not proposed: accepting SCREEN_WORKING alone.
    - Success measure for the fix: zero drop lines across several hosted runs, against 26 in this 12-run baseline.
  - UPDATE 2026-11-26 (Claude Opus 5.5): part (c) cause found and FIX IN PR (branch `fix/serial-marker-write-lock-20261126`, worktree `../beamo-wipe-serial-lock-20261126`, on main 9a0ae76e). Status: FIXED IN PR, acceptance PENDING hosted runs.
    - Cause (supersedes the full-buffer and port-speed hypotheses above): concurrent writers in the same process. Linux takes the per-tty write lock with a trylock when the file is O_NONBLOCK (`tty_write_lock`), so a marker written while another thread's marker write is in progress fails with EAGAIN although the port has room.
    - Evidence: (1) none of the 27 drops (26 green-run + the failure) left a partial line; a full buffer would sometimes write part of a line. (2) Every drop sits next to a worker-thread marker. All 26 green-run drops have EXPORT_* markers within 4 lines before or 2 after; the export runs on the `beamo-report-export` thread (`wizard.begin_report_export`) while the UI thread reports Space releases. The failure has `BOOT_FINDMNT_MULTIROW` (twice) just before it, from the final recheck on the `beamo-erase-transition` thread (`wizard._launch_operation`), while the UI thread emitted the lost SCREEN_CHECKING/RETURN_RESULT_CHECKING. (3) Local pty reproduction (this host, kernel 7.0): 2 threads x 20000 non-blocking per-marker writes gave ~5000 EAGAIN with 0 partial writes; with an in-process lock, 0 EAGAIN (repeated runs). One writer gave 0 EAGAIN in one run and 170 in another (the reader lagged and the pty buffer filled; 1 partial write).
    - Fix (lower risk than options A-D, which were not used): `diagnostics._serial_write_lock` serializes only the non-blocking write and its drop accounting inside the process. Open and close stay outside it (close can wait for the port to drain). No wait or retry on EAGAIN, no new thread, no marker, host-check, qemu-verify or port-setting change. Drop counting stays, so any remaining cause still shows up.
    - Tests: `tests/test_serial_marker_write_lock.py` (3 tests; fake tty that fails a second concurrent writer with EAGAIN like the kernel). With the lock removed, the two concurrency tests fail (3 of 3 runs). Its stand-ins only replace calls for the fake fd, so they are pytest-9.2-safe. Existing `tests/test_serial_marker_drops.py` unchanged and passing.
    - Local gate (this host, CI pins: pytest 9.0.3 in a `--system-site-packages` venv first on PATH, Xvfb 72 DPI, default `/tmp` temp): 17568 tests, 17047 passed, 519 skipped, 2 failed. Both are the known host-only failures in `docs/decisions/local-test-baseline-ubuntu-26-04.md` (D: `test_accessible_runtime::test_orca_announces_every_result`, no Orca stack; E: `test_doctor_decode_depth_pass12_20261021[deep-object-desktop]`, Python 3.14). The full run was throttled by the shared agents' cgroup `memory.high` (9.55 GB) at test 17442 and hit its 90-minute timeout, so those last 127 tests ran separately (126 passed in 5.6 s, plus the known E failure). `git diff --check` clean.
    - Remaining acceptance: the PR's hosted gate passes, then zero drop lines across several hosted runs (baseline 26 in 12). Cross-process writers (the kiosk shell's printf to ttyS0, only before the UI starts or after a graphical failure) are not covered by the lock; if drops recur, read them first.
  - UPDATE 2026-11-26 20:05Z (Claude Opus 5.5): part (c) DONE. PR #151 merged as b877b08a (2026-11-26 17:45:17Z). Acceptance met: the hosted gate passed on the PR and on main, and five hosted runs containing the fix had 0 `SERIAL_MARKER_DROPPED` lines in 16 serial logs each (PR #151 45762052234, main b877b08a 45870390855, PR #152 45870600199, PR #153 45877438095, main 411d0565 45877268142), versus 26 drop lines in 12 baseline runs (11 of 12 with drops). Evidence `~/.cache/beamo-wipe-evidence/qemu-flakes-c-*` (SHA256SUMS in each). If a drop line reappears, read it first for a cross-process writer (kiosk shell printf) and reopen. Part (a) stays OPEN (needs a hosted recurrence).
  - UPDATE 2026-11-26 20:40Z (Claude Opus 5.5): part (a) re-read in the light of part (c). Status: OPEN, LIKELY THE SAME CAUSE AS (c), NOT PROVEN.
    - Both part (a) recurrences predate the #132 drop counters, so a serial drop could not show. Job logs (artifacts expired) kept at `~/.cache/beamo-wipe-evidence/qemu-flakes-a-joblogs/` (SHA256SUMS): main 44120735113 attempt 1 (fc87299b, bios-quick_zero) and main 44331845385 (b0fe7c59, bios-extra).
    - Both failed at the Last chance -> Checking transition, the same window as the part (c) failure on 0813339f. In both, the erase-transition recheck had emitted BOOT_FINDMNT_MULTIROW (count 3: one at boot, two at the transition) from a worker thread. In 44331845385 RECEIVED 49 = SUPERSEDED 44 + RELEASED 5: the final press lost both its RELEASE_RECEIVED and RELEASED markers, which a dropped serial write explains as well as an X-level loss. Green runs (24 survey journeys + 10 post-fix) all have RELEASED >= 6 and show the final RECEIVED/RELEASED interleaved with the worker's FINDMNT and SCREEN_WORKING markers (for example survey 45728454199 bios-extra lines 137-144), so the collision window is real.
    - Since b877b08a the lock removes that loss; any remaining loss now shows as a DROPPED line or, if no drop line, as a genuine part (a) with APP_FOCUS_*/XINPUT_* counts. No part (a) recurrence in the 5 runs with the fix.
    - Acceptance unchanged (guest evidence names the layer). Proposed for Jack: close part (a) as explained by (c) if no lost-release failure occurs in the main runs over the next two weeks (to 2026-12-10); a recurrence with no DROPPED line reopens it as an X/input issue. Not closed by this note.
  - UPDATE 2026-12-02 (Claude Opus 5.5): part (a) REOPENED. The first recurrence since the (c) lock is on main d2fc23fb (PR #156 merge): ci.yml 46782425377 attempt 1, case `bios-sata-usb`, "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" after the accepted Erase now press; the erase reached Working and Done. Counts: KEY_RETURN_RELEASE_RECEIVED 51 = SUPERSEDED 46 + RELEASED 5. No SERIAL_MARKER_DROPPED, APP_FOCUS_* or XINPUT warning markers (XINPUT_LOG_SCANNED=1). The key-up never reached Tk's `<KeyRelease-Return>` binding, and no serial drop explains it, so part (c) does not account for it. The 2026-12-10 close proposal is void.
    - Evidence: `%USERPROFILE%\beamo-release-evidence\qemu-flakes-a-46782425377\` on Windows host `abs` (ci-evidence artifact + failed job log, SHA256SUMS, 119 files). Attempt 2 (failed jobs only) passed.
    - Next action: an X/input-layer investigation on hosted runners (ci.yml now runs on GitHub-hosted ubuntu-24.04 after PR #157). It must keep one press, mandatory release and no repress. Not started. Until then, the recurrence policy (one failed-jobs-only rerun after classification) stands.

## BW-168-SCREEN-AWAKE-PROBE-20261118 — QEMU probe PASS, fully green re-run 44379454698; physical rows NOT TESTED

- ID/status: BW-168. QEMU probe done; physical acceptance is Jack's.
- Date/author: 2026-11-18 / Claude. PR #120 merged as a5e7b0c1 (probe, manual screen-awake.yml); PR #122 merged as 0b78aa85 (the workflow runs the full source gates).
- Evidence: screen-awake.yml run 44313547521 on a5e7b0c1. screen-awake-verdict.json: pass1, pass2 and pass3 true. The erase ran 13:46:48-14:04:00 UTC; erase frames stayed lit (61% at 645 s), the after-645 frame was fully black, and the wake frame equals after-030.
  - The job itself ended "failure" at the final CI-evidence step: it ran only the launchers source gate, and ci_evidence requires a receipt from every gate. PR #122 fixes that. The probe verdict was produced before that step and is unaffected.
- Remaining: physical #168 rows stay NOT TESTED (Jack, real PC). Re-dispatching the fixed screen-awake.yml for a fully green run is Jack's call.
- UPDATE 2026-11-18 (Claude): re-dispatched under Jack's blanket approval. screen-awake.yml run 44379454698 on main 9ba5f0b8 completed success (19:20-21:22Z), every job green, verdict PASS: pass1, pass2 and pass3 true. Erase frames stayed lit, the after-645 frame was black, the wake frame equals after-030, and no new screen markers appeared after the wake. Every other QEMU case in that run also passed.
  - This is QEMU evidence only. The physical #168 rows stay NOT TESTED (Jack, real PC).

## BW-RELEASE-0.2.15-PREP-20261118 — DONE: MERGED AS 9ba5f0b8; 0.2.15 PUBLISHED AND VERIFIED 2026-11-18

- ID/status: BW-RELEASE-0.2.15-PREP. Branch release/prep-0.2.15-20261118 off main 0b78aa85.
- Date/author: 2026-11-18 / Claude.
- Content: 0.2.14 -> 0.2.15 in pyproject.toml, __init__.py, release.yml's default, README, cloudbuild.yaml, script defaults, helper pages, qemu-verify/vm-test docs, result-summary goldens and the two version tests; compatibility matrix v1.17 and runbook 1.15; new docs/release-0.2.15.md covering #93 and #102-#122.
  - Kept as history: physical acceptance and Secure Boot receipt references to 0.2.14, docs/boot-exclusion-signals.md status, manufacturing/release-verification examples, tag and arbitrary-version fixtures.
- Acceptance: the PR's CI gate passes on its head and it merges pinned.
- Not done and not agent-authorized: dispatching release.yml, creating the v0.2.15 tag or draft, publishing, changing the v0.2.11 rollback target. Those are Jack's.
- UPDATE 2026-11-18 (Claude): released under Jack's blanket approval ("I approve everything to get merged and approved and all that now continue and finish it all up"). The rollback target was not changed.
  - PR #123 merged pinned as 9ba5f0b8 after its run on head 853aa6a6 passed. Head 851afafb had failed on version-bound fixtures: 17 developer_tests desktop versions, the tag test and the share golden checksum; 853aa6a6 fixed them.
  - Main ci.yml 44379309748 on 9ba5f0b8: success.
  - Annotated tag v0.2.15 (object 4557d2f9, message "Beamo Wipe 0.2.15") peels to 9ba5f0b8.
  - release.yml run 44396104185 on main 9ba5f0b8: success. Verify 20:55:45-22:35:59Z (readiness check, source gates, ISO, QEMU, transfer pack); publish 22:36:11-22:42:53Z (signing, publishing, the workflow's own asset verification).
  - GitHub release "Beamo Wipe 0.2.15": published 22:42:45Z, Latest, not a draft, 16 assets. ISO 846200832 bytes, sha256 2f9e47d7...; img.gz 957069101 bytes, sha256 0181dfc7....
  - Agent checks after publication:
    - every small downloaded asset matches GitHub's digest;
    - SHA256SUMS and the .sha256 sidecars agree with GitHub's digests for the ISO, manifest and img.gz;
    - the published keys.json equals packaging/release-keys/keys.json;
    - the manifest and release-downloads.json signatures verify with pinned key 93caaf7ca93eff4d via release_signing;
    - the manifest says version 0.2.15, source.commit 9ba5f0b8, dirty false, tag v0.2.15, nwipe 0.42, with every gate's source_commit 9ba5f0b8;
    - prior_stable is 0.2.11 at 662cf470, the v0.2.11 peel.
  - Not checked locally: the ISO and img.gz bytes were not downloaded. They are covered by GitHub's digests matching SHA256SUMS and the signed manifest.
  - Still open: physical and real-PC acceptance rows (Jack); the code-signing certificate purchase stays fenced.

## BW-NOTION-REFS-184-208-20261124 — Notion Refs 184-208 reconciled from git and GitHub (16 RECORDS DONE, NOTHING BUILT; 0 IN PROGRESS; 9 NOT STARTED)

- Date/author: 2026-11-24 / Claude (Opus 5.5), Linux checkout
  `/home/beamo/dev/BeamoTech/beamo-wipe`. This replaces the stranded Windows
  thread "USB Release Readiness for PR 94". Its workspace path no longer exists,
  and this entry does not rely on it.
- Evidence: git at origin/main `9ae7f8cf`, plus GitHub's public REST API (runs,
  jobs, annotations, PR reviews and comments). `gh` is not signed in on this
  checkout, so job logs and artifacts (HTTP 403) were not read.
- Scope: Refs 184-208 only. The merges #126, #127 (Ref 183), #132, #134 and
  #138 since the Nov 18 entry are in BW-NON-NOTION-MERGES-20261124 below.
- Definitions:
  - "Record DONE" means the design record is merged to main and the post-merge
    main `ci.yml` and CodeQL ("Push on main", dynamic) runs passed, attempt 1.
  - Every record is a PROPOSAL. Nothing is adopted or built.
  - "Ref N" is the Notion row, not a repository issue number.
- Gate: everything here depends on Ref 184 Phase 0, Jack's §4 approvals and §6
  D1-D11 (the D-decisions packet). The agent takes no action on it, or on
  BW-182, until Jack acts.

| Ref | Topic / record | Merge (PR) | Post-merge main ci.yml / CodeQL | State | Waits on |
|---|---|---|---|---|---|
| 184 | Three modes and safety model, `three-mode-architecture.md` | 62cdd345 (#128) | 44531093492 OK / 44531093376 OK | Record DONE; decision OPEN | Jack: §4 (L3, L6, N1-N5) and D1-D11 |
| 185 | 16 GB USB layout, `usb-16gb-layout.md` | a8c5854b (#129) | 44544516375 OK / 44544516044 OK | Record DONE; build GATED | Ref 184 (L3 amendment), D185-1..4 |
| 186 | Network setup, `network-setup.md` | 15513086 (#130) | 44579693040 OK / 44579691097 OK | Record DONE; build GATED | Ref 184 Phase 2, D186-1..6, size (Ref 202) |
| 187 | Network hardening, `network-hardening.md` | 384331fc (#131) | 44594970979 OK / 44594969981 OK | Record DONE; build GATED | Ref 184 Phase 2, D187-1..5 |
| 188 | OS catalog and downloader, `os-catalog-downloader.md` | 1d727981 (#133) | 44669409187 OK / 44669408610 OK | Record DONE; build GATED | Ref 184 Phase 2, D1, D188-1..6, size (Ref 202) |
| 189 | Computer check (read-only), `computer-check.md` | c6cba2c7 (#135) | 44691906162 OK / 44691905988 OK | Record DONE; build GATED | Ref 184 decision (Phase 1, no rule change), D189-1..5 |
| 190 | Plan / Help me choose, `help-me-choose.md` | 0a387796 (#136) | 44700123272 OK / 44700122013 OK | Record DONE; build GATED | Ref 184 Phase 3, D190-1..5 |
| 191 | Multi-disk session, `multi-disk-session.md` | 4564493f (#137) | 44709252333 OK / 44709251725 OK | Record DONE; build GATED | L6 amendment, D191-1..5 |
| 192 | Keep my OS, `keep-my-os.md` | 5047b825 (#139) | 44719370635 OK / 44719370647 OK | Record DONE; build GATED | Ref 184 Phase 4, D4, D192-1..5 |
| 193 | Journey journal and resume, `journey-journal.md` | bd372558 (#140) | 44730930545 OK / 44730929147 OK | Record DONE; build GATED | L3 amendment (Ref 185), D193-1..5 |
| 194 | Linux install, `linux-install.md` | d2150bd8 (#141) | 44740127204 OK / 44740126105 OK | Record DONE; build GATED | Phase 4 (N1, N3-N5, D1-D4, D7, D8, D11), D194-1..5 |
| 195 | Windows 11 install, `windows-install.md` | 3c80741f (#142) | 44750101593 OK / 44750100950 OK | Record DONE; build GATED | D1 first, then Phase 4, D195-1..5 |
| 196 | First boot and hand-off, `first-boot-handoff.md` | 6602ba53 (#143) | 44760967855 OK / 44760966919 OK | Record DONE; build GATED | Phase 4 (N4, D7, D8, D11), D196-1..5 |
| 197 | Shares the #143 record with Ref 196 | 6602ba53 (#143) | as Ref 196 | Record DONE (joint); split UNCONFIRMED | D196-5: confirm the 196/197 split from Notion |
| 198 | Backup before erase, `backup-before-erase.md` | 0813339f (#144) | **44773974948 FAILURE** / 44773972331 OK | Record DONE; build GATED; CI follow-up OPEN (below) | N2, D198-1..5 |
| 199 | Journey timeline, `journey-timeline.md` | 9ae7f8cf (#145) | 44963235181 OK / 44963234482 OK | Record DONE; build GATED | Ref 184 Phase 3, D199-1..4 |
| 200 | Report (write and read-back) | none | none | NOT STARTED | Phase 5; D6, D10 |
| 201 | Firmware sanitize evaluation | none | none | NOT STARTED | Phase 1; D5 (recommendation: keep Option A, evaluate only) |
| 202 | Image size budget study | none | none | NOT STARTED | Phase 1 study, Phase 5 review; Notion scope not in repo |
| 203 | QEMU harness for the new journeys | none | none | NOT STARTED | Phase 1 harness, Phase 5 gate; Notion scope not in repo |
| 204 | Offline staged media | none | none | NOT STARTED | Ref 184 Phase 2 |
| 205 | Unknown: not mentioned anywhere in the repository | none | none | NOT STARTED / UNKNOWN | The Notion row text |
| 206 | Self-update | none | none | NOT STARTED | D9 (Phase 2) |
| 207 | `docs/claims.md` review | none | none | NOT STARTED | Verified features (Phase 5) |
| 208 | Physical acceptance | none | none | NOT STARTED / BLOCKED | Jack's physical authorization; this PC's no-physical constraint (AGENTS.md) |

- Checks completed (2026-11-24):
  - Each merge's runs were listed by head_sha. Each merge has exactly one
    `ci.yml` run and one CodeQL run, both attempt 1. All passed except
    44773974948.
  - Refs 200-208 have no `docs/decisions/` record, no remote branch and no
    merge on main. Searched with `git grep` and the remote branch list.
- Not checked: Notion itself (no connector here), the full Notion row texts
  (the records say they were unavailable), and job logs or artifacts (no `gh`
  sign-in).
- Review gap: none of PRs #128-#145 has a GitHub review or a Greptile comment
  (public API: 0 reviews; the only comment is a Blacksmith bot comment on
  #145). Jack (jallieson) merged them all. The cause is unknown, and none of
  these PRs records an independent review of its final diff.
- Open follow-up BW-MAIN-CI-0813339F:
  - Failure: main `ci.yml` 44773974948 on 0813339f (#144, adds only
    `backup-before-erase.md`). The Linux image gate step "Verify image,
    vulnerabilities and BIOS/UEFI with KVM" exited 1 (annotation at line 928),
    so the CI gate failed. Windows launcher tests passed.
  - Context: PR #144's head c0be039c passed `ci.yml` 44761094863. The next main
    9ae7f8cf adds only `journey-timeline.md` on top, and it passed 44963235181.
  - Cause: unknown. A known QEMU flake (BW-QEMU-FLAKES part A) is possible, but
    that is a hypothesis, not a finding. Artifact
    `ci-evidence-0813339f…-44773974948-1` was unexpired on 2026-11-24.
  - Next action: with an authenticated `gh`, read the failed step's log and
    the ci-evidence artifact. Classify the failure and record it here. Do not
    rerun it blindly.
  - UPDATE 2026-11-25 (Claude Opus 5.5): CLASSIFIED. Harness flake: a guest
    serial marker was dropped on EAGAIN, not a product defect. Not rerun.
    - Evidence: job 136437418786 log, and artifact
      `ci-evidence-0813339f…-44773974948-1` (read 2026-11-25, expires
      2026-11-27; host-local copy only).
    - Failing case `bios-extra-repeat` (step 9, 18:16:35-18:23:43Z):
      "never emitted a new exact marker BEAMO_WIPE_RETURN_RESULT_CHECKING or
      BEAMO_WIPE_RETURN_RESULT_WORKING", `qemu-verify.sh` line 1669 (the
      Erase now press in `start_erase_with_return`).
    - Guest serial log `bios-extra-repeat-serial.txt`, in order:
      SCREEN_LAST_CHANCE, RETURN_RESULT_LAST_CHANCE, KEY_RETURN_RELEASED,
      BOOT_FINDMNT_MULTIROW x2, **SERIAL_MARKER_DROPPED_EAGAIN**,
      SCREEN_WORKING x2, SCREEN_DONE, XINPUT_LOG_SCANNED, report markers.
    - The passing `bios-extra` boot of the same run has, at that point:
      BOOT_FINDMNT_MULTIROW, SCREEN_CHECKING, RETURN_RESULT_CHECKING,
      BOOT_FINDMNT_MULTIROW, KEY_RETURN_RELEASED, SCREEN_WORKING.
    - Reading: the guest accepted the press, went through Checking to
      Working and reached Done. The non-blocking write to the serial port
      (`diagnostics.emit_serial_marker`, O_NONBLOCK) failed with EAGAIN, so
      SCREEN_CHECKING and RETURN_RESULT_CHECKING (and probably that
      KEY_RETURN_RELEASED) never reached the host. The drop marker is
      written once per batch, without a count, so "count=1" means at least
      one lost write, not exactly one marker.
    - No APP_FOCUS_* or XINPUT_* warning markers were emitted; this is not
      the lost-key-release case (BW-QEMU-FLAKES part a).
    - Result: the #132 diagnostics did their job on this recurrence; see the
      BW-QEMU-FLAKES-20261117 UPDATE of 2026-11-25 for the follow-up.
- Next actions:
  1. Jack: the D-decisions packet (Ref 184 §4/§6 and each record's D-items).
     The agent takes no action.
  2. Agent, after Jack decides: build in Ref 184 phase order.
  3. Agent, now: confirm the Ref 197 split and the Ref 205 topic once Notion
     access exists.
- Repo/branch: this entry is on `docs/records-20261124` from main 9ae7f8cf
  (worktree `/home/beamo/dev/BeamoTech/beamo-wipe-records-20261124`). The
  commit was local when written. It was pushed 2026-11-25 and merged to
  main via PR #146 (merge 5474da80); see BW-RECORDS-PR146-20261125.

## BW-NON-NOTION-MERGES-20261124 — merges #126, #127, #132, #134 and #138 reconciled from git and GitHub (5 MERGED AND GREEN; 3 LEAVE FOLLOW-UPS OPEN)

- Date/author: 2026-11-24 / Claude (Opus 5.5), Linux checkout
  `/home/beamo/dev/BeamoTech/beamo-wipe`. This continues the takeover from
  the stranded Windows thread and does not rely on it.
- Evidence: git at origin/main `9ae7f8cf`, plus GitHub's public REST API (PR,
  runs, reviews and comments). `gh` is not signed in on this checkout; no job
  log was needed, because every run passed.
- Scope: the five merges since the Nov 18 entry that are not Notion Refs
  184-208.
  - #125 (39d0ce5c) is the records PR that added the Nov 18 entry itself
    (a008043f).
  - With BW-NOTION-REFS-184-208-20261124, every main merge from #125 to #145
    is now recorded.
- Definitions:
  - "Merged and green" means the PR head's `ci.yml` (pull_request) and CodeQL
    ("PR #N", dynamic) passed, and the merge commit's post-merge main
    `ci.yml` (push) and CodeQL ("Push on main") passed.
  - All runs are attempt 1. Jack (jallieson) merged each PR.

| PR | Branch / head | Merge | What it changed | PR head ci.yml / CodeQL | Post-merge main ci.yml / CodeQL | State | Open follow-up |
|---|---|---|---|---|---|---|---|
| #126 | safety/token-ascii-only-20261119 / b3c54dba | 7ae9b836 | safety: the confirm token ignores ASCII case only (`lower()`, not `casefold()`), so "ß"→"ss" and the Kelvin sign no longer match; typing feedback uses the same rule. Test: `tests/test_confirm_token.py` (+15 lines) | 44486701578 OK / 44486694821 OK | 44496493614 OK / 44496493469 OK | DONE | None |
| #127 | feat/ref183-stick-check-20261119 / 675af6c5 | 1db531e8 | Notion Ref 183 first increment: read-only offline stick check `scripts/check-beamo-stick.py`, img.json schema 2 file list, `usb_media_files.py`; Windows-only `st_ctime_ns` change in release_signing; record `usb-copy-tamper-protection.md`. Tests: `tests/test_stick_check.py` and others | 44509477881 OK / 44509468060 OK | 44519947818 OK / 44519945749 OK | Stick check DONE (detection only); rest of Ref 183 GATED | Ref 183 hardware and trusted-boot options need owner decisions (the record's status). The check runs only from a release that ships img.json schema 2 (0.2.15 was cut before this) |
| #132 | diag/serial-marker-drops-20261119 / 0e0e25dc | 809cc11e | diag: counts lost serial markers after the port opened (`..._DROPPED_EAGAIN` / `_OTHER`). BW-QEMU-FLAKES part (c), from PR #130's first hosted run. No wipe, selection or flag change. Test: `tests/test_serial_marker_drops.py` | 44615920470 OK / 44615911491 OK | 44660666047 OK / 44660665032 OK | Diagnostics DONE; root cause OPEN | BW-QEMU-FLAKES: read the DROPPED counts on the next recurrence. Part (a) stays OPEN (entry above) |
| #134 | fix/bughunt-20261120 / d0b81380 | b616e744 | safety: an untyped mounted UUID now covers typed members with that UUID, and the Btrfs refusal fires for untyped mounted rows (`discover.py`). Stick check reports added folders even when empty (Ref 183 follow-up). Tests: `tests/test_untyped_mounted_filesystem_members.py` (11), `tests/test_stick_check.py` (+3) | 44671114490 OK / 44671110516 OK | 44678212654 OK / 44678212184 OK | DONE | Ref 183 record §9 (test coverage): the FAT 8.3 short-name alias case is OPEN (owner decision, false-alarm trade-off; not reproduced) |
| #138 | fix/help-menu-review-hold-20261120 / f8fc6dc7 | a0f7e236 | safety: Help & settings (console F10 and Tk menu, plus the Keyboard shortcuts page) over the final review holds the 5 s countdown and restarts it fresh on close. Test: `tests/test_help_menu_175.py` (7 new) | 44678304878 OK / 44678302683 OK | 44684219908 OK / 44684218968 OK | Console and Tk DONE; GTK OPEN | GTK's modal popover is not changed; it needs a Linux GTK runtime check (commit f8fc6dc7) |

- Checks completed (2026-11-24):
  - Each PR's head and merge commit were listed by head_sha, and the PR
    record gave merged_at and merged_by.
  - Each SHA has exactly one `ci.yml` run and one CodeQL run, all attempt 1
    and all success.
  - Each PR's diff was read with `git diff --stat` over the merge, and its
    commit messages were read in full.
- Not checked:
  - The code was not re-reviewed.
  - No local tests were run for this records entry, and none read
    `.ai/memory`.
  - Notion and the Ref 183 row were not checked (no connector here).
- Review gap, as for #128-#145: #126, #127, #132, #134 and #138 have no
  GitHub reviews and no Greptile comment (public API: 0 reviews; only a
  Blacksmith bot comment on #127).
  - Three of them carry `safety:` commits (#126, #134, #138). Their tests are
    in the diffs, but none of these PRs records an independent review of its
    final diff.
  - The cause is unknown.
- Follow-ups opened or linked:
  1. BW-138-GTK-HOLD: give GTK's help popover the same review hold.
     - Acceptance: Erase now is unavailable while the popover is open, a
       fresh full delay follows closing it, and there is a test plus a Linux
       GTK runtime check.
     - Next action: implement on a `safety:` branch; local pytest under
       Xvfb at 72 DPI.
     - Blocker: none known for the source change. Not started.
     - UPDATE 2026-11-25 (Claude Opus 5.5): IMPLEMENTED LOCALLY, NOT PUSHED,
       RUNTIME CHECK BLOCKED.
       - Before the change, `accessible_wizard.py` on main 9ae7f8cf had no
         review hold, and no branch, stash or worktree held this work.
       - Work: commit 4e07d7ef on `safety/gtk-help-review-hold-20261124` from
         main 9ae7f8cf (worktree
         `/home/beamo/dev/BeamoTech/beamo-wipe-gtk-hold-20261124`).
       - Change: the popover's "show" takes `begin_review_overlay`; "hide"
         or "closed" from the same popover releases it. render() and
         close() also release it. The commit also adds one line to the
         `docs/screens.md` #175 row.
       - Checks passed locally (Ubuntu 26.04, Python 3.14, scratch venv):
         - The six new no-GTK tests pass, and fail with the source change
           reverted.
         - `ruff` and `mypy` pass with the gate's own options.
         - 91 test files that reference `accessible_wizard`, `help_menu`,
           `review_overlay` or `screens.md` show no difference from main,
           apart from the new tests. Three plain-console flush timing cases
           failed once under host load; they passed 3/3 on both trees in
           isolation.
       - Not run here: the three GTK runtime tests, and Tk and Orca. This
         host has no GTK 3 typelib, Xvfb or tkinter, so 52 test modules
         cannot collect. The full suite did not finish within 55 min, on
         this branch or on main.
       - Remaining acceptance: the three runtime tests pass under
         `dbus-run-session -- xvfb-run` (72 DPI) with GTK 3. Then push, PR,
         review and the hosted gate.
       - Blocker: a GTK 3 + Xvfb runtime. Either install `python3-gi
         gir1.2-gtk-3.0 xvfb python3-tk` here (system packages; needs
         owner OK) or use the hosted gate (final candidate only).
       - Push/PR: not authorized yet (parked for Jack).
     - UPDATE 2026-11-25 (Claude Opus 5.5): GTK RUNTIME CHECK PASS (local).
       - Jack approved installing system packages on this host. Installed
         python3-gi 3.56.2-1, gir1.2-gtk-3.0 3.24.52-0ubuntu1, xvfb
         2:21.1.22-1ubuntu1.3 and python3-tk 3.14.3-0ubuntu2 (plus apt's
         automatic dependencies). Nothing was restarted.
       - On 4e07d7ef, under
         `dbus-run-session -- xvfb-run -a -s "-screen 0 1600x1000x24 -dpi 72"`
         with the scratch venv plus /usr/lib/python3/dist-packages:
         - The three new GTK runtime tests (F10/Esc fresh delay; text size
           keeps the hold; leaving the review releases it) PASSED.
         - The existing test_gtk_runtime_menu PASSED: 4 passed in 1.20 s.
       - Control: with main 9ae7f8cf's `accessible_wizard.py` in place, the
         three new runtime tests FAILED. The file was restored afterwards,
         and the worktree was clean at 4e07d7ef.
       - Still not run: an Orca speech check, and the full suite with
         GTK and Tk.
       - Remaining acceptance: push, PR, review and the hosted gate. Not
         authorized; parked for Jack.
     - UPDATE 2026-11-25 (Claude Opus 5.5): FULL LOCAL SUITE, NO REGRESSION.
       - Branch 4e07d7ef and main 9ae7f8cf ran side by side on this host:
         Ubuntu 26.04, Python 3.14, scratch venv plus system python3-gi and
         python3-tk.
         - Command: `dbus-run-session -- xvfb-run -s "-screen 0 1600x1000x24
           -dpi 72" pytest -rA --continue-on-collection-errors`, with
           `--basetemp` on /home.
         - Logs: `/home/beamo/.cache/beamo-wipe-fullsuite-20261125/`
           (`branch.txt`, `main.txt`, per-test `*-res.txt`,
           `shared-failures.txt`).
       - Per-test results:
         - branch: 17019 passed, 31 failed, 6 errors.
         - main: 17010 passed, 31 failed, 6 errors.
         - The +9 passes are exactly the nine new GTK-hold tests, all PASSED.
         - The failed and errored tests are identical on both trees. The
           only textual difference is one nested-pytest fixture path that
           contains the basetemp name.
       - The 37 shared failures and errors are host baseline, not this
         change. They fail on main too, in files including
         test_cancel_observed_exit (10), test_audit_20260905_wizard (6),
         test_serial_marker_drops (6 errors),
         test_recovery_boot_alias_pass3 (3) and test_gtk_dependency_handling
         (2). This host is not the Debian bookworm CI image. They are not
         diagnosed here (separate item).
       - An earlier attempt (2026-11-25 ~07:23-08:25 local) finished, but
         its logs were cut off. The `/tmp` tmpfs per-user quota filled up
         with this session's own pytest temp folders. Those folders
         (pytest-10, -27, -28, all beamo-wipe tests and idle) were deleted,
         and the run was repeated with temp on /home.
       - BW-138-GTK-HOLD local acceptance is now complete. Remaining: push,
         PR, review and the hosted gate (Jack). An Orca speech check needs
         Orca installed (owner OK).
  2. BW-183-FAT-ALIAS: the FAT 8.3 alias case in the Ref 183 record.
     - Owner decision (Jack): no name-based skipping, or an entry-identity
       check.
     - The agent takes no action until Jack decides.
  3. BW-QEMU-FLAKES parts (a) and (c): no change. The next hosted recurrence
     supplies the counts.
     - BW-MAIN-CI-0813339F (entry above) may be such a recurrence. Not
       established; it needs the log.
- Repo/branch: this entry is on `docs/records-20261124` (worktree
  `/home/beamo/dev/BeamoTech/beamo-wipe-records-20261124`), after 754d438e.
  It was local when written. Jack approved the push on 2026-11-25; it was
  merged to main via PR #146 (merge 5474da80). See
  BW-RECORDS-PR146-20261125.

## BW-HOST-TEST-BASELINE-20261125 — 37 host-only test failures explained (DONE: FINDINGS RECORDED; 3 FOLLOW-UPS NOT STARTED, 1 NEEDS OWNER OK)

- Date/author: 2026-11-25 / Claude (Opus 5.5), Linux host (Ubuntu 26.04.1,
  Python 3.14.4). Design record:
  `docs/decisions/local-test-baseline-ubuntu-26-04.md` on
  `docs/records-20261124` (local when written; on main since PR #146,
  merge 5474da80).
- Scope: the 31 failed + 6 errored results that were identical on main
  9ae7f8cf and on 4e07d7ef in the 2026-11-25 full local suite.
- Finding: none is a product defect, and none comes from 4e07d7ef.
  - 24 come from how the run was set up (`--basetemp` on /home trips the
    safety rule that keeps logs and recovery on /tmp; a `PYTHONPATH`
    override defeats a missing-GTK simulation).
  - 10 come from tooling that differs from CI's (pytest 9.2.0 vs the 9.0.3
    pin; system `python3` without qrcode/pytest).
  - 1 needs the screen-reader stack (x11-utils, Orca).
  - 1 is Python 3.14 decoding deep JSON without RecursionError.
  - 1 is nested-test output; the outer test passed.
- Checks: each cause was isolated by a focused rerun that changes only that
  factor (record §3). Logs are in
  `/home/beamo/.cache/beamo-wipe-fullsuite-20261125/` (host-local).
- Follow-ups, not started:
  - BW-HOST-PYTEST-FSTAT, BW-HOST-JSON-DEPTH and BW-HOST-RUNBOOK: agent,
    not Jack-gated.
  - BW-HOST-A11Y-PKGS: needs the owner's OK to install packages.
- Push/PR: this record was merged to main via PR #146 (merge 5474da80) on
  Jack's approval. The code follow-up branches below are a separate matter.
- UPDATE 2026-11-25 (Claude Opus 5.5): BW-HOST-PYTEST-FSTAT DONE LOCALLY.
  - Commit e7f80384 on `test/host-pytest-fstat-20261125` from main 9ae7f8cf
    (worktree `/home/beamo/dev/BeamoTech/beamo-wipe-pytest-fstat-20261125`).
    Not pushed; no PR.
  - Change, tests only:
    - test_serial_marker_drops and test_accountable_audit_2026_09_03 fake
      `os.fstat` for the fake port fd 41 only.
    - test_external_boundaries returns a real `os.stat_result` with only
      `st_uid` changed.
    - No product code changes.
  - Checks completed:
    - The 8 tests pass on pytest 9.2.0 and on the pinned 9.0.3, and the
      three files pass in full on both.
    - Mutation: inverting the S_ISCHR check in `emit_serial_marker` and
      removing the uid check in `default_log_dir` made all 8 fail on both
      versions. The sources were restored.
    - ruff (full and S-rules) is clean.
  - Not run: the full suite on this branch (scope is these 3 files), and
    hosted CI.
  - Remaining acceptance: push, PR and the hosted gate (Jack).
- UPDATE 2026-11-25 (Claude Opus 5.5): BW-HOST-JSON-DEPTH DONE LOCALLY.
  - Commit b17b77c6 on `test/host-json-depth-20261125` from main 9ae7f8cf
    (worktree `/home/beamo/dev/BeamoTech/beamo-wipe-json-depth-20261125`).
    Not pushed; no PR. Test only:
    `developer_tests/test_doctor_decode_depth_pass12_20261021.py`;
    `dev.py` unchanged.
  - Change:
    - The deep-payload expectation follows whether this interpreter's
      json.loads raises RecursionError. If it raises, the probe is blocked.
      If it decodes, only deep-object + desktop is accepted.
    - On Python <3.12 the deep payloads must raise.
    - New forced-recursion case: RecursionError handling is tested on every
      version.
  - Checks completed:
    - 24/24 pass on Python 3.14.4 with pytest 9.2.0 and 9.0.3.
    - 24/24 pass with a test-only plugin simulating 3.11's RecursionError
      (the plugin is in the session scratchpad, not committed). The
      original test passes under it too.
    - Dropping RecursionError from dev.py's except clause fails the 4
      forced-recursion cases (dev.py restored).
    - ruff check and ruff format --check (0.9.2) are clean.
  - Not run: a real Python 3.11-3.13 interpreter (none installed; the
    owner said install nothing), the full suite on this branch, and hosted
    CI.
  - Remaining acceptance: push, PR and the hosted gate (Jack). The hosted
    gate's 3.11 run is the real-interpreter check.
- UPDATE 2026-11-25 (Claude Opus 5.5): BW-HOST-RUNBOOK DONE LOCALLY.
  - New `docs/local-test-runbook-ubuntu.md` on `docs/records-20261124`
    (local when written; on main since PR #146, merge 5474da80), linked
    from `docs/development.md` Troubleshooting.
  - It covers:
    - `/tmp` tmpfs per-user quota (about 2.1 GB per full suite; shared
      parent folder; clean only your own idle pytest-N); keep logs off
      `/tmp`;
    - no `--basetemp` off `/tmp` (22 by-design failures);
    - CI pins (pytest 9.0.3) with the venv first on `PATH`;
    - no `PYTHONPATH` override;
    - the standard `dev.py setup/test` route (GTK runtime tests skip in a
      plain venv), plus a GTK-inclusive route: pre-create `.venv-linux`
      with `--system-site-packages`, then `dev.py setup`;
    - the expected host-only failures (Orca: owner OK; decode-depth: fixed
      by b17b77c6; the nested fixture line is not a failure).
  - Checks completed:
    - Each statement was checked against the 2026-11-25 targeted reruns
      and against dev.py: setup reuses an existing `.venv-linux`, pins
      pytest==9.0.3, and `test` adds the venv to the child PATH under
      dbus-run-session + xvfb-run at 72 DPI.
    - `git diff --check` is clean.
  - Not done:
    - A full-suite run with the runbook's commands; `dev.py setup` would
      pip-install and the owner said install nothing.
    - The pyopenssl/cryptography warning with system site packages was not
      examined.
  - Next action: run the GTK-inclusive route once installs are allowed,
    then replace the derived table in §5 with observed results.

## BW-RECORDS-PR146-20261125 — records branch pushed and merged (PR #146, merge 5474da80); "local only" wording corrected

- Date/author: 2026-11-25 / Claude (Opus 5.5), Linux checkout. Jack's
  decision (relayed): "Merge everything. I fully approve it all."
- Push: `docs/records-20261124` pushed at d30abe02 (9 commits, records and
  docs only: 4 files, +555 lines).
- PR #146: https://github.com/BeamoTech/beamo-wipe/pull/146.
  - Checks on head d30abe02, all green: `ci.yml` 45679464349 (Linux image
    gate 1h21m26s, Windows launcher tests, CI gate) and CodeQL 45679455417
    (4 Analyze jobs). Proof skipped.
  - Greptile: one review of d30abe02, confidence 5/5, no inline comments,
    no findings. No human reviews.
  - Merged 2026-11-25 20:33:55Z by jallieson with
    `gh pr merge 146 --merge --match-head-commit d30abe02…`; merge commit
    5474da804aeac5e506337dff398b7976fbe7dd98.
- Post-merge main on 5474da80 (as of 21:34Z):
  - CodeQL "Push on main" 45696177229: SUCCESS (4 Analyze jobs).
  - `ci.yml` 45696176943: Windows launcher tests SUCCESS; Linux image gate
    IN PROGRESS ("Build and inspect ISO"). Not yet green.
  - UPDATE 2026-11-25 (Claude Opus 5.5): `ci.yml` 45696176943 FAILED.
    - Linux image gate failed at step 9 "Verify image, vulnerabilities and
      BIOS/UEFI with KVM" (21:35:35-21:36:04Z). The ISO had built and its
      checksums verified. The vulnerability check then failed:
      "error: while downloading
      https://security-tracker.debian.org/tracker/debsecan/release/1/bookworm:
      HTTP Error 503: Backend is unhealthy", then "ABORT: qemu verification
      failed at line 627 (exit 1)". The CI gate failed because it requires
      the Linux image gate.
    - Cause: an outage of Debian's security tracker, external to this repo.
      PR #147's Linux image gate passed the same step about an hour later on
      essentially the same tree.
    - Not rerun, by instruction. The next main run (fab7e325, PR #147) is
      the re-check.
- Correction (this entry's branch `docs/records-pushed-correction-20261125`
  from main 5474da80): the entries above that said `docs/records-20261124`
  was "local, NOT PUSHED" now say it was merged via PR #146. Only wording
  about the records branch changed; history is kept ("local when written").
- Still local only, not pushed, no PR (unchanged by this entry):
  - `safety/gtk-help-review-hold-20261124` 4e07d7ef (BW-138-GTK-HOLD);
  - `test/host-pytest-fstat-20261125` e7f80384 (BW-HOST-PYTEST-FSTAT);
  - `test/host-json-depth-20261125` b17b77c6 (BW-HOST-JSON-DEPTH).
  - Next action: each needs push, PR, hosted gate and merge on green under
    Jack's "merge everything" decision, one item at a time.
- Still parked for Jack: the D-decisions packet (Refs 184-208), BW-182 and
  BW-183-FAT-ALIAS. Blocked: Ref 197/205 (Notion access).
- Next action for main 5474da80: confirm `ci.yml` 45696176943 finishes
  green; if it fails, read the failed step's log before any rerun.
  - UPDATE 2026-11-25: done; it failed on the Debian tracker 503 (above).
- UPDATE 2026-11-25 (Claude Opus 5.5): PR #147 (this correction, head
  d14deef8) merged.
  - Checks on d14deef8, all green: Linux image gate 1h11m20s, CI gate,
    Windows launcher tests, CodeQL and its 4 Analyze jobs; Proof skipped.
  - Greptile: one review of d14deef8, 5/5, "No actionable issues found",
    no inline comments.
  - Merged 22:48:16Z by jallieson, pinned to d14deef8; merge commit
    fab7e325b505a65247019638cf236720a56b3f83.
  - Main on fab7e325 (as of 22:53Z): CodeQL "Push on main" 45716305389
    SUCCESS (4 Analyze jobs); `ci.yml` 45716305330 Windows launcher tests
    SUCCESS, Linux image gate IN PROGRESS. Next action: record its final
    result in the next records update; if it fails, read the failed step's
    log before any rerun.
  - UPDATE 2026-11-26 (Claude Opus 5.5): main `ci.yml` 45716305330 on
    fab7e325 COMPLETED SUCCESS: Windows launcher tests 22:48:51-22:50:53Z,
    Linux image gate 22:48:25-23:55:28Z, CI gate 23:55:35-23:55:40Z. With
    CodeQL 45716305389 also green, main is green again after the 5474da80
    tracker outage; that run's content is covered by this green run.
- UPDATE 2026-11-26 (Claude Opus 5.5): PR #148 (BW-MAIN-CI-0813339F
  classification and the 5474da80 correction, head ecc37732) merged.
  - Checks on ecc37732, all green: Linux image gate 1h16m1s, CI gate,
    Windows launcher tests, CodeQL and its 4 Analyze jobs; Proof skipped.
  - Greptile: one review of ecc37732, 5/5, "No actionable issues found",
    no inline comments.
  - Merged 2026-11-26 00:23:59Z by jallieson, pinned to ecc37732; merge
    commit 0e14bd1517431776045d1ced31e36c944df7e5de. Its main runs are
    recorded by the next records update.
  - Open from it: BW-QEMU-FLAKES part (c) (serial marker loss on EAGAIN),
    a separate diag/harness PR, not started.
- UPDATE 2026-11-26 (Claude Opus 5.5): main green on the PR #148 and #149
  merges.
  - 0e14bd15 (PR #148 merge): `ci.yml` 45728454199 COMPLETED SUCCESS
    (Linux image gate 00:24:07-01:28:43Z, Windows launcher tests, CI gate);
    CodeQL "Push on main" 45728453556 SUCCESS.
  - PR #149 (head f4646d4b): all checks green (Linux image gate 1h3m37s,
    CI gate, Windows launcher tests, CodeQL and its 4 Analyze jobs; Proof
    skipped); Greptile one review, 5/5, no findings. Merged 2026-11-26
    01:30:46Z by jallieson, pinned to f4646d4b; merge commit
    51ab7a724f8a3f0f4835ea6fb7b5d42b6daa77dc.
  - 51ab7a72 (PR #149 merge): `ci.yml` 45736260523 COMPLETED SUCCESS
    (Linux image gate 01:30:56-02:35:49Z, Windows launcher tests
    01:31:05-01:32:36Z, CI gate 02:35:55-02:35:59Z); CodeQL "Push on main"
    45736259438 SUCCESS (4 Analyze jobs).
  - The main run for this records PR's own merge is recorded with the next
    substantive PR (BW-QEMU-FLAKES part c), not by another records-only PR.
- UPDATE 2026-11-26 (Claude Opus 5.5): PR #150 merged and main green on it.
  - PR #150 (head 1260d43c): all checks green (Linux image gate, CI gate,
    Windows launcher tests, CodeQL and its 4 Analyze jobs; Proof skipped);
    Greptile one review, 5/5, no findings. Merged 2026-11-26 03:46:03Z,
    pinned to 1260d43c; merge commit
    9a0ae76eacf8b72b3aa2aeed638c2480b3ce4ad1.
  - 9a0ae76e (PR #150 merge): `ci.yml` 45751002551 COMPLETED SUCCESS
    (Linux image gate 03:46:12-04:54:01Z, Windows launcher tests
    03:46:28-03:47:53Z, CI gate 04:54:08-04:54:13Z); CodeQL 45751002440
    SUCCESS.
  - Recorded in the BW-QEMU-FLAKES part (c) fix PR
    (`fix/serial-marker-write-lock-20261126`).

## BW-RECORDS-RECONCILE-20261126 — stale section headers reconciled against git (RECONCILED; NO HEADER EDITED; OPEN ITEMS LISTED BELOW)

- Date/author: 2026-11-26 / Claude (Opus 5.5), Linux checkout. Branch
  `docs/records-reconcile-20261126` from main 9a0ae76e (worktree
  `../beamo-wipe-records-reconcile-20261126`). Local when written.
- Why: 109 `##` headers in this file still say PENDING / LOCALLY / NOT
  PUSHED / IN PROGRESS / OPEN / QUEUED / BLOCKED. Most describe work that
  later landed. Headers are kept as history; this entry gives the current
  state, so read it before acting on an old header.
- Method (repeatable): for every such section, (1) each `tests/...py` it
  names: present on origin/main, and the first-parent main merge that added
  it; (2) each commit SHA it cites: ancestor of origin/main, v0.2.14
  (aecf8456, 2026-11-12) or v0.2.15 (9ba5f0b8, 2026-11-18). Plus spot reads
  of every section with no test or SHA evidence.

### A. UI review items BW-127 to BW-187: ON MAIN AND RELEASED

- Covers BW-127..BW-187, BW-139..147-STACK, BW-155B, BW-158 and
  BW-158-LIMITSLINE-B (option b: the Storage limits button shows only with
  Show more open; tests/test_limits_line_158.py), BW-172..BW-180, BW-174B,
  BW-175B, BW-177G, BW-180F, BW-181, BW-183, BW-184, BW-185, BW-186 and the
  BW-INT-20261107 entries.
- Every named test file is on main. All but two were added by PR #94 (merge
  d1c85087, 2026-11-10; PR head f00e55c, hosted `ci.yml` 42602052511 green
  including Orca). BW-182's signing test and the BW-116 packet test came with
  PR #96 (66082da4). The BW-174B (a7b0188) and BW-175B (9454c9b) fixes and
  BW-158's 87ef77d8 are in PR #94. Both releases contain #94 and #96.
- So "MERGE PENDING", "HOSTED GATE", "GTK/ORCA RUNTIME" and "LINUX 72 DPI"
  in these headers are met: every main merge runs the suite, GTK and the
  Orca test under Xvfb at 72 DPI (`scripts/ci-hosted.sh` lines 36, 145-151),
  most recently main 9a0ae76e (`ci.yml` 45751002551, green). A local full
  run on this host at 72 DPI on 2026-11-26 (main 9a0ae76e plus PR #151)
  passed except the two known host-only failures; BW-177G's and BW-158's
  test files: 119 passed, 0 skipped. "COMPARISON" steps were pre-merge
  checks; not re-run, superseded by the hosted gate on the merged tree.
- Still open from these headers (human, hardware or owner; NOT agent-doable):
  - FR/DE/ES/IT native-speaker review of the new strings (PR #106 was a
    Claude review, not a native speaker).
  - Hands-on checks: BW-127 phone QR scans; BW-131/132 listening to Orca
    speech (the automated Orca test passes); BW-133 real audio; BW-140 real
    X/console keymaps; BW-144 and BW-185 real hardware; BW-165 a real
    terminal; BW-183 Windows 10/11 VM acceptance.
  - The owner questions listed in the BW-INT-20261107 entry of 2026-11-09
    (#184 HP/ASUS keys, #185 wording and VMD/no-NVMe case, #186 section 12
    decisions and the others there). BW-182 signing: deferred by the owner.
  - Physical acceptance: every PHY row (BW-116-PACKET) is NOT TESTED.

### B. October audit and release passes: SHIPPED

- BW-SECURITY-PR93-G1, BW-SECURITY-MAIN-HANDOFF-20261027,
  BW-COMPREHENSIVE-REPASS R3/R4/R5, BW-INTEGRATED-AUDIT-20261025,
  BW-AUDIT-20261024, BW-RELEASE-20261017-ALL, BW-BUG-AUDIT PASS8..PASS21,
  BW-READINESS-WORK-20261026, BW-COMPAT-UX-20261027, BW-FINISH-20261028,
  BW-PASS2-20261028 and BW-PASS3-20261028.
- Every cited commit that resolves is on main and in v0.2.14, except: PASS16
  also cites commits first released in v0.2.15; PASS21's 35107a8d came via
  PR #90 (29bd8059); R4 cites no commit, and its evidence
  (`docs/evidence/bug-audit-20261025-pass4/`) came via PR #93 (1f826129),
  so it is in v0.2.15; G1's test came via PR #93. BW-FINISH's one off-main
  SHA (bf2b490) is a pre-rebase PR #93 head.
- Their code-qualification "BLOCKED" notes were about those local passes.
  The code has since shipped in qualified releases 0.2.14 and 0.2.15
  (BW-RELEASE-0.2.15-PREP: published and verified 2026-11-18). Not
  re-audited pass by pass here.
- NOT closed by shipping (corrected 2026-11-26 after Greptile on PR #154):
  their historical-incident attribution checks stay OPEN, because their own
  acceptance says later passing tests do not explain those events. See the
  list in D.

### C. November process entries: SUPERSEDED OR DONE

- BW-PR93-PREP-20261115: PR #93 merged as 1f826129; its off-main SHAs
  (7f2f2a48, bf2b4909) are pre-rebase heads.
- BW-PASS16-INCIDENT-REVIEW, BW-Q12-PR94-BW168, BW-SCRUB-MAIN,
  BW-DOCS-PRS-108-109: their own headers carry MERGED updates.
- BW-168-PROBE-IMPL: merged via #120; probe PASS (BW-168-SCREEN-AWAKE-PROBE).
- BW-CLEANUP-PHASE-QUEUED: done; batches #116 and #117 merged, no further
  batch queued (2026-11-18 update in BW-QEMU-FLAKES).
- BW-END-STATE-20261116 and BW-DEEP-REVIEW-9b9102e6 (runtime half blocked
  on WSL): snapshots of 9b9102e6; superseded by later main, now verified on
  every merge by the hosted gate. Not re-run.

### D. Genuinely open now (current list)

- Agent-doable, local work done, waiting for push/PR approval:
  - `test/host-pytest-fstat-20261125` e7f80384 (BW-HOST-PYTEST-FSTAT);
  - `test/host-json-depth-20261125` b17b77c6 (BW-HOST-JSON-DEPTH);
  - `safety/gtk-help-review-hold-20261124` 4e07d7ef (BW-138-GTK-HOLD).
  - Re-verified 2026-11-26: main has not touched any of their files since
    their base 9ae7f8cf. Cherry-picked together with PR #151 onto main
    9a0ae76e in a scratch worktree, all apply cleanly. Their test files plus
    test_serial_marker_write_lock, test_help_menu_175 and
    test_accessible_runtime at 72 DPI: pytest 9.0.3 with system GTK, 379
    passed, 1 skipped, 1 failed (the known Orca host failure; the JSON-depth
    test now passes on Python 3.14); pytest 9.2.0 venv without GTK, 178
    passed, 5 skipped.
- BW-138-GTK-HOLD independent review (2026-11-26, a separate Claude
  subagent given only the code, not my conclusions): APPROVE WITH NITS, no
  safety or correctness defect.
  - Checked: erase cannot start early (the gate is `wizard.erase_enabled`,
    overlay depth 0); every close path releases the hold (Esc, screen
    change, rebuild, `close()`, nested overlay); no re-entrancy; parity
    with Tk `_hold_review_for_help`. The commit's 3 GTK runtime tests ran
    and passed here (they were not run where it was written). 12 mutation
    checks; only "no status refresh on release" survives (harmless).
  - Low, NOT CHANGED (owner's call): the fresh 5 s countdown starts on the
    popover's `closed` signal, when its fade-out begins; on Xvfb the fading
    popover stays mapped ~0.37 s and takes no input. Tk removes its menu
    at once. Releasing on `hide` only would close the gap.
  - Nits FIXED in local follow-up 830c9d9e (tests only): text size is locked
    on Last chance, so the runtime test named for it never rebuilt; it is
    renamed, and new runtime tests cover Sounds/High contrast (the items
    that really rebuild and reopen) and `close()` with the menu open.
    tests/test_help_menu_175.py: 89 passed. Removing the `close()` release
    now fails a behaviour test (before: source-text check only).
  - Branch is now 4e07d7ef + 830c9d9e, local, not pushed.
- PR #151 (BW-QEMU-FLAKES part c): all checks green on 5361c993, Greptile
  5/5; merge is Jack's. Its first hosted run had 0 drop lines in 16 serial
  logs (evidence `~/.cache/beamo-wipe-evidence/qemu-flakes-c-pr151-45762052234/`).
- BW-QEMU-FLAKES part (a): needs a hosted recurrence.
- Historical incident attribution from the October audit passes (OPEN,
  BLOCKED on records only Jack/the platform can supply; not closed by the
  0.2.14/0.2.15 releases or by later passing tests):
  - pass8: attributable platform execution/signal evidence for the
    06:29 UTC SIGTERM / exit 143 (PASS16 entry, BW-PASS16-INCIDENT-REVIEW);
  - pass9: the unavailable original failed timing trace (PASS16 entry);
  - pass16: the loop incident review is written (BW-PASS16-INCIDENT-REVIEW);
    its acceptance still needs the pass8 and pass9 records above;
  - pass18: the original 74.93 ms first GTK click latency (BW-P21-HISTORICAL);
  - pass19: two uncanceled native aborts, creator and cause unattributed
    (BW-P20-HISTORICAL, BW-P21-HISTORICAL).
  - Acceptance (unchanged): evidenced incident reconciliation from the
    original retained traces and platform incident records. Next action:
    Jack supplies or locates those platform records, or explicitly cancels
    these checks; until then they stay open.
- Jack-gated: the D-decisions packet (Refs 184-208), BW-182, BW-183-FAT-ALIAS,
  BW-HOST-A11Y-PKGS (installing Orca here), the runbook full run, Notion
  mark-off (no Notion connector), and the section A human/hardware items.
- UPDATE 2026-11-26 17:50Z (Claude Opus 5.5): Jack's merge decision, PR #151
  merged, and the local branches pushed.
  - Authority: the user relayed Jack's decision 2026-11-26 ("I give full
    merge and continuation permission for everything so merge everything
    ..."). The D-decisions packet and the BW-182 certificate purchase stay
    Jack's and are not touched.
  - PR #151 (BW-QEMU-FLAKES part c, head 5361c993): all checks green (Linux
    image gate, Windows launcher tests, CI gate, CodeQL + 4 Analyze; Proof
    skipped); Greptile one review, 5/5, no inline comments. Merged
    2026-11-26 17:45:17Z, pinned to 5361c993; merge commit
    b877b08a08c7124ecf3731776be73f25d177179b. Main runs on it: `ci.yml`
    45870390855, CodeQL 45870390677 (results in the next update).
  - The two host-compat test branches (`test/host-pytest-fstat-20261125`
    e7f80384, `test/host-json-depth-20261125` b17b77c6) were cherry-picked
    onto b877b08a as `test/host-pytest-compat-20261126` (beb70c17,
    1d99b38b; worktree `../beamo-wipe-pytest-compat-20261126`) and opened as
    PR #152. Local: 96 passed on pytest 9.0.3 and 9.2.0. The two old
    branches are superseded by it.
  - `safety/gtk-help-review-hold-20261124` rebased onto b877b08a (32bcfc41,
    cb42ca13) and opened as PR #153. Local: tests/test_help_menu_175.py 89
    passed (GTK 3, Xvfb 72 DPI). Open owner's call recorded on the PR: the
    ~0.37 s fade gap (release on `hide` only would close it).
  - This records branch was rebased onto b877b08a (9b400934); it is pushed
    after the b877b08a main run so that run is recorded here.
  - NEXT: merge #152 and #153 when all checks are green and Greptile is
    clean; count drop lines in the b877b08a main run and the #152/#153 runs
    (all contain the fix) toward part (c) acceptance.
- UPDATE 2026-11-26 18:40Z (Claude Opus 5.5): PR #152 merged; PR #153
  rebased.
  - PR #152 (head 1d99b38b): all checks green (Linux image gate run
    45870600199, Windows launcher tests, CI gate, CodeQL + 4 Analyze; Proof
    skipped); Greptile one review, 5/5, no findings, no inline comments.
    Merged 2026-11-26 ~18:36Z, pinned to 1d99b38b; merge commit
    411d05651f8304afd071a2b4332c5ed032ad2e18. Main runs on it: `ci.yml`
    45877268142, CodeQL 45877267774.
  - Part (c) acceptance sample: PR #152's run 45870600199 (contains the
    #151 fix) had 0 `SERIAL_MARKER_DROPPED` lines in 16 serial logs (1993
    lines). Evidence `~/.cache/beamo-wipe-evidence/qemu-flakes-c-pr152-45870600199/`
    (SHA256SUMS, 134 files). Running tally with the fix: 2 runs, 0 drops
    (PR #151 run 45762052234, PR #152 run 45870600199); baseline 26 drop
    lines in 12 runs.
  - Main requires up-to-date branches (`CI gate`, strict), so PR #153 was
    rebased onto 411d0565 (793efbb2, c2a0171d) and force-pushed with lease;
    its run on cb42ca13 was cancelled by the workflow's PR concurrency.
    Local after rebase: test_help_menu_175 + test_external_boundaries 114
    passed. Greptile on cb42ca13: 5/5, no findings; its summary says
    "jallieson explicitly acknowledged" the fade gap, but no such comment
    exists (it read the PR body, posted from the jallieson account). The
    fade gap stays an open owner's call.
- UPDATE 2026-11-26 18:53Z (Claude Opus 5.5): main green on b877b08a (PR
  #151 merge, the part c fix).
  - `ci.yml` 45870390855 COMPLETED SUCCESS (Linux image gate
    17:45:27-18:50:25Z, Windows launcher tests 17:45:43-17:47:12Z, CI gate
    18:50:32-18:50:37Z); CodeQL 45870390677 SUCCESS.
  - Part (c) sample: 0 drop lines in 16 serial logs (1978 lines). Evidence
    `~/.cache/beamo-wipe-evidence/qemu-flakes-c-main-b877b08a-45870390855/`
    (SHA256SUMS, 132 files). Tally with the fix: 3 runs (PR #151, PR #152,
    main b877b08a), 0 drops; baseline 26 in 12.
  - Still running: main 411d0565 (`ci.yml` 45877268142), PR #153 on
    c2a0171d (`ci.yml` 45877438095). NEXT: merge #153 when green and
    Greptile clean, then rebase and push this records branch.
- UPDATE 2026-11-26 20:05Z (Claude Opus 5.5): PR #153 merged; main green
  on 411d0565; part (c) DONE.
  - PR #153 (BW-138-GTK-HOLD, head c2a0171d): all checks green (Linux image
    gate 45877438095 18:38:15-19:44:43Z, Windows launcher tests, CI gate,
    CodeQL + 4 Analyze; Proof skipped). Greptile reviewed cb42ca13 (5/5, no
    findings) and did not re-run after the strict-rule rebase; the rebase was
    patch-identical (`git range-diff` all `=`, diffs byte-identical) and the
    new base (PR #152) touched none of its files. That evidence is on the PR
    (issuecomment-7201929664), with a correction to Greptile's claim that
    jallieson acknowledged the fade gap. Merged 2026-11-26 19:45:37Z, pinned
    to c2a0171d; merge commit 9ec44f9395910196c761a6ac0a75614ae948e826.
    BW-138-GTK-HOLD: DONE (merged). Still open, owner's call: the ~0.37 s
    fade gap (release on `hide` only would close it).
  - 411d0565 (PR #152 merge): `ci.yml` 45877268142 COMPLETED SUCCESS (Linux
    image gate 18:50:43-19:59:33Z, Windows launcher tests 18:50:55-18:52:17Z,
    CI gate 19:59:38-19:59:43Z); CodeQL 45877267774 SUCCESS. 0 drop lines in
    16 serial logs; evidence
    `~/.cache/beamo-wipe-evidence/qemu-flakes-c-main-411d0565-45877268142/`.
  - BW-HOST-PYTEST-COMPAT (pytest 9.2 fstat stand-ins, Python 3.14 depth
    test): DONE, merged in PR #152. The local branches
    `test/host-pytest-fstat-20261125` and `test/host-json-depth-20261125`
    are superseded by it.
  - BW-QEMU-FLAKES part (c): DONE (see its entry). Part (a): OPEN.
  - Main 9ec44f93 (PR #153 merge): `ci.yml` 45886026711 running when this
    was written; recorded with the next substantive PR.
  - This records PR is pushed on 9ec44f93. Remaining Jack-gated items are
    unchanged (D-decisions packet, BW-182, BW-183-FAT-ALIAS,
    BW-HOST-A11Y-PKGS, runbook full run, Notion mark-off, the GTK fade-gap
    choice, native review, hardware and physical rows).
- UPDATE 2026-11-26 21:06Z (Claude Opus 5.5): main green on 9ec44f93 (PR
  #153 merge).
  - `ci.yml` 45886026711 COMPLETED SUCCESS (Linux image gate
    19:59:49-21:04:48Z, Windows launcher tests 20:00:04-20:01:29Z, CI gate
    21:04:55-21:05:00Z); CodeQL 45886026777 SUCCESS.
  - 0 drop lines in 16 serial logs (1976 lines); evidence
    `~/.cache/beamo-wipe-evidence/qemu-flakes-c-main-9ec44f93-45886026711/`
    (SHA256SUMS, 132 files). Runs with the part (c) fix: 6, all 0 drops, no
    part (a) lost-release failure.
- UPDATE 2026-11-26 21:20Z (Claude Opus 5.5): PR #154 merged.
  - PR #154 (records reconciliation, head c00dac20): Greptile review 1 on
    b524df17 was 4/5 with one P2 ("Open incident checks disappear"), valid;
    fixed in c00dac20 (historical incident checks kept OPEN in section D)
    and answered on the PR (discussion_r4712927724). Greptile review 2 on
    c00dac20: 5/5, no findings. All checks green (Linux image gate
    45888304462, Windows launcher tests, CI gate, CodeQL + 4 Analyze; Proof
    skipped). Merged 2026-11-26 21:19:26Z, pinned to c00dac20; merge commit
    a394d9def1e82f989f577b574415f28ff0df999d. Its main run is recorded with
    the next substantive PR.
  - This branch (`docs/records-parta-20261126`, worktree
    `../beamo-wipe-records-parta-20261126`) is LOCAL, held to ride with the
    next substantive PR instead of a records-only hosted run. Push it alone
    only if Jack wants the part (a) proposal on main sooner.
  - Agent-doable work on the Wipe backlog is exhausted for now; every
    remaining open item needs Jack, the owner, hardware or a hosted
    recurrence (see BW-RECORDS-RECONCILE-20261126 section D).
- UPDATE 2026-11-26 22:55Z (Claude Opus 5.5): main green on a394d9de (PR
  #154 merge).
  - `ci.yml` 45897333070 COMPLETED SUCCESS (Linux image gate
    21:19:35-22:28:30Z, Windows launcher tests 21:19:51-21:21:16Z, CI gate
    22:28:37-22:28:42Z); CodeQL 45897332812 SUCCESS (4 Analyze jobs,
    21:19:33-21:23:00Z).
  - Serial logs of this run not downloaded or counted (single-item status
    check); the part (c) tally stays at 6 runs, 0 drops.
  - This branch stays LOCAL (not pushed, no PR), per the 2026-11-26
    instruction.

## BW-RELEASE-0.2.16-20261127 — release prep for 0.2.16 (DONE: v0.2.16 -> 6f3d907e PUBLISHED 2026-11-27, RE-VERIFIED 2026-12-01)

- Date/author: 2026-11-27 / Claude (Opus 5.5), Linux checkout. Branch
  `release/prep-0.2.16-20261127` (worktree `../beamo-wipe-release-0.2.16`),
  on `docs/records-parta-20261126` (c14a462e) over main a394d9de, so the
  held part (a) / 9ec44f93 / #154 records ride in the same PR.
- Authority: Jack's directive relayed 2026-11-27 ("Merge absolutely
  everything and get it all deployed to production fully and completely and
  then let me know everything that's left to do"). Spend, purchases
  (including BW-182) and the D-decisions packet stay excluded.
- Content (mirrors PR #123 for 0.2.15): 0.2.15 -> 0.2.16 in pyproject.toml,
  `__init__.py`, release.yml's default, README, cloudbuild.yaml, script
  defaults, helper pages, qemu-verify/vm-test docs, result-summary goldens
  (share.txt checksum regenerated), the desktop developer_tests versions,
  the tag test, compatibility matrix v1.18 (new changelog row) and runbook
  1.16; new `docs/release-0.2.16.md` covering #124-#154.
  - Kept as fixtures/history: the matrix 1.17 changelog row,
    `scripts/check-beamo-stick.py`'s "for example" message, and the
    arbitrary versions in test_corresponding_source, test_release_publisher
    and test_stick_check (none compares against `__version__`).
- Local checks: version-bound and release tests (desktop developer_tests,
  matrix, runbook, tag, corresponding source, publisher, stick check,
  release promotion, result-summary goldens and every test naming
  `__version__` or release notes): 1761 passed, 86 skipped. Full local
  suite: see the UPDATE below.
- Remaining acceptance and next actions, in order: PR CI gate green and
  Greptile clean on the final head; merge pinned; main `ci.yml` green on
  the merge commit; annotated tag v0.2.16 on that commit; dispatch
  release.yml with version 0.2.16 on main; verify the published release as
  for 0.2.15 (asset digests, SHA256SUMS, keys.json, manifest and
  release-downloads signatures against pinned key 93caaf7ca93eff4d,
  manifest version/commit/tag/nwipe/prior_stable 0.2.11).
- Not changed: the v0.2.11 rollback target. Physical and real-PC acceptance
  rows stay NOT TESTED (Jack).
- UPDATE 2026-11-27 05:10Z (Claude Opus 5.5): full local gate on 73559a80.
  - Run: pytest 9.0.3 venv with system GTK, Xvfb 72 DPI, Python 3.14,
    `--basetemp` on disk (`~/.cache/beamo-wipe-pytest-tmp/`) to avoid the
    tmpfs memory throttling of 2026-11-26: 17042 passed, 519 skipped, 23
    failed in 1:08:59.
  - 22 of the 23 are an artifact of that on-disk basetemp (tests that need
    pytest's temp under /tmp or on tmpfs: test_session_tmpfs_pass17_ui,
    test_cancel_observed_exit x10, test_audit_20260905_wizard x6,
    test_recovery_boot_alias_pass3 x3, test_discover, test_evidence). Rerun
    with the default /tmp basetemp: all 22 passed.
  - The remaining failure is the known host-only D baseline
    (`test_accessible_runtime::test_orca_announces_every_result`, no Orca
    stack; docs/decisions/local-test-baseline-ubuntu-26-04.md). The E
    JSON-depth baseline no longer fails (fixed by #152).
  - Net: 17064 passed, 519 skipped, 1 known host failure. Lesson: do not
    move basetemp off /tmp for this suite.
- UPDATE 2026-12-01 (Claude Opus 5.5, Windows host `abs`, takeover):
  PUBLISHED. The record above was not updated after publication. Facts from
  GitHub:
  - PR #155 merged as 6f3d907e. Main `ci.yml` 45950278278 SUCCESS and
    CodeQL 45950277655 SUCCESS on 6f3d907e.
  - Tag v0.2.16 -> 6f3d907e.
  - `release.yml` 45957167545 (workflow_dispatch, 2026-11-27 07:15Z)
    SUCCESS. GitHub release "Beamo Wipe 0.2.16" published
    2026-11-27T08:25:32Z, marked Latest.
  - Re-verified 2026-12-01 from the published assets (scratchpad script
    `verify_release.py`, WSL venv, cryptography 50.0.1, pycdlib 1.14.0):
    - keys.json equals the pinned registry;
    - manifest and release-downloads signatures "accepted version 0.2.16
      key 93caaf7ca93eff4d";
    - SHA256SUMS and every downloaded inventory entry match;
    - the manifest names source 6f3d907e, nwipe 0.42 (6082bde0) and
      prior_stable 0.2.11;
    - `Start Beamo Wipe.exe` in the ISO is unsigned (PE certificate table
      0,0), sha256 8558f7ba…dddff, recorded in the ISO's
      `desktop-build.json`.
  - The unsigned launcher path was already the working release path.
  - Status: DONE.

## BW-TAKEOVER-20261201 — Jack's Nov 30 directives: Refs 199-208 decided, unsigned releases, merge everything, release 0.2.17 (DONE: MERGED d2fc23fb; 0.2.17 PUBLISHED FROM 727fda51 AND VERIFIED 2026-12-02; FOLLOW-UPS LISTED)

- Date/author: 2026-12-01 / Claude (Opus 5.5, high effort) as the
  implementation sub-agent of T3 thread "Wipe Release Without Azure Signing".
  Windows host `abs`. Claude auth was checked by the parent (ilovedevex,
  firstParty max).
- Authority: Jack's Nov 30 directives, relayed Dec 1 (the WIN Wipe thread
  is frozen until Dec 4):
  1. decide D-decisions BW-199..208 and the GTK fade gap, record the
     reasoning and implement;
  2. release without the Azure signing certificate;
  3. merge everything substantive and publish the latest release from main,
     unsigned.
  - `release.yml` publication is explicitly authorized.
  - Ref 116 and Ref 208 physical acceptance: NOT TOUCHED, NOT TESTED /
    BLOCKED (Jack's hands-on item).
- Repo/branch: `decisions/refs-199-208-unsigned-20261201` from main
  6f3d907e. Worktree
  `C:\Users\ilove\dev\BeamoTech\beamo-wipe-decisions-20261201`. Native
  WSL test clone `~/work/bw-decisions-20261201`.
- Commits:
  - 8a05fbd3 `safety:` the GTK help-menu review hold ends on `hide`, not
    `closed`;
  - 4973d417 `release:` unsigned launchers, Authenticode never a gate, plus
    the Ref 207 claims line and `tests/test_unsigned_release_path.py`;
  - 985caf73 `docs:` `docs/decisions/refs-199-208-decisions.md`, with links
    from the Ref 184 and Ref 199 records;
  - c59be840 `release:` prepare 0.2.17;
  - plus this records commit.
- Decisions: the table and per-item reasoning are in
  `docs/decisions/refs-199-208-decisions.md`.
  - Scope note: "BW-199..208" was read as Notion Refs 199-208, the only
    matching packet.
  - Still Jack's: Ref 184 §4 (L3, L6, N1-N5), D1-D4, D7, D8, D11 and the
    Refs 185-198 D-items.
- Unsigned release (item 2):
  - Main had no code that refuses unsigned launchers. 0.2.15 and 0.2.16
    shipped unsigned through `release.yml`; see the 0.2.16 update above.
  - The only planned refusal was #182 signing-plan step 3. It is dropped in
    `docs/code-signing.md`, and a guard test is added.
- Stale branches (item 3): all 16 `git branch -r --no-merged origin/main`
  branches were classified on 2026-12-01. None carries pending substantive
  work. Nothing was deleted (deletion is Jack's call).
  - Patch-equivalent on main (`git cherry`, 0 unapplied):
    - `codex/unfinished-work-guidance-20261014`;
    - `integrate/ui-review-20261107`;
    - `land-safety-fail-closed`;
    - `land-ui-improvement-20260909`;
    - `safety/fail-closed-inventory-and-enter`.
  - Squash-merged by PR (the PR head equals the branch tip unless noted):
    - `codex/cross-platform-20260908` (#5, 042dbf23; the tip adds #6's
      squash, on main as 3ae7d775);
    - `codex/ui-improvement-20260909` (#6);
    - `codex/secure-boot-expectations-119` (#81);
    - `codex/publish-pending-qtdh11n9` (#87);
    - `release/main-0.2.14` (#91);
    - `greptile-review-rules` (#92);
    - `journey/first-run-guidance` (#8, 96d2dbaf).
  - Content on main in later rewritten form:
    - `codex/bug-audit-20260907` (215/218 added lines verbatim on main);
    - `codex/bugfix-20260908` (423/435);
    - `fix/safety-audit-20261019` (6157/6163).
    - The rest are September/October test lines and comments that main
      rewrote. The behaviours exist on main: hard-link log refusal, runner
      "already running" lock, terminal-loss handling, optional-log read
      failure, launcher replacement guard.
  - `handoff/security-review-blocked-20261027`: its two safety commits are
    on main (8bf5a3b6, 3fe89136, 2026-11-15; PR #93). Its two unmerged
    commits are October "how to resume" notes for that now-merged review.
- Local checks (2026-12-01, WSL Ubuntu, Python 3.14.4, pytest 9.2.0 venv,
  GTK 3.24, Xvfb 72 DPI):
  - `tests/test_help_menu_175.py` all pass. Mutation check: re-adding the
    `closed` release fails 3 tests (the source check and both new runtime
    tests).
  - 39 version-bound and release test files: 685 passed, 14 skipped, 0
    failed (native clone).
  - Host-only failures, identical on unchanged main 6f3d907e:
    `test_limits_line_158` GTK 800x600 layout (window allocation 852x689;
    host fonts and theme).
  - Worktree artifact: under `/mnt/c`, WSL git cannot read the worktree's
    Windows `.git` path (`test_compat_story` check-ignore,
    `test_ci_evidence_pipeline` rev-parse). That is why the native clone
    exists.
  - Full suite: see the next UPDATE.
- Host changes made: apt `gir1.2-gtk-3.0 librsvg2-common python3-tk
  at-spi2-core python3-pyatspi` in the existing WSL Ubuntu (additive, no
  reboot or service change), and venv `~/.venvs/bw-20261201`. No Windows,
  firmware, disk or USB change.
- Remaining, in order:
  1. Full local gate.
  2. Push and open the PR.
  3. CI gate green and Greptile handled on the final head.
  4. Merge pinned to the head.
  5. Main `ci.yml` green on the merge commit.
  6. Annotated tag v0.2.17 on it.
  7. `gh workflow run release.yml --ref main -f version=0.2.17`.
  8. Verify the release (`verify_release.py`: signatures, inventory,
     manifest source, unsigned launcher in the ISO).
  9. Record the results.

### Parent checkpoint 2026-12-01 — PR #156 verification pending

- Author: Codex, active takeover parent; branch/worktree as above; pushed head
  `0fbed798eae408cae34b34d6e729a6bc3dcd3480`; main remains `6f3d907e`.
- PR: https://github.com/BeamoTech/beamo-wipe/pull/156 (open, not merged).
- Read all currently returned PR review/comments: Greptile one review on the
  exact head, 5/5, zero findings, no inline threads. Windows launcher tests
  and CodeQL passed; Linux image gate pending (run 46741712736). The skipped
  Blacksmith Proof check is not counted as acceptance.
- Full local candidate suite: 827 failures and 50 errors. Main baseline
  comparison was started by the implementation delegate (task b0i84xl39);
  classification remains PENDING. Do not claim host-only without comparison.
- Remaining acceptance: classify failures, resolve regressions, complete all
  applicable gates; reconcile deferred decision implementations with requested
  scope (including Ref 205 marked canceled solely for missing scope); merge,
  verify exact main commit, tag/release 0.2.17, verify published artifacts.
- Ref 116 physical acceptance remains untouched. No release completion claim.
- This checkpoint is local only; include in the next necessary source update
  or final evidence record, not a standalone CI-triggering push.

### UPDATE 2026-12-01 23:25Z — local failures classified, decision scope corrected (Claude Opus 5.5, implementation sub-agent)

- Author/ref: Claude (Opus 5.5, high), sub-agent of the takeover parent.
  Worktree `C:\Users\ilove\dev\BeamoTech\beamo-wipe-decisions-20261201`,
  branch `decisions/refs-199-208-unsigned-20261201`. New local commits on
  0fbed798: 342c20f9 (`test:`), 44dd0bcd (`docs:`) and this record. Main
  is unchanged at 6f3d907e. State: committed locally; pushed only if the PR
  head says so.
- **Local suite: CLASSIFIED. No regression.**
  - The 827 failed + 50 errors on c59be840 were all harness causes on this
    WSL host. The earlier main baseline (task b0i84xl39) never ran: its
    node-ID list was word-split at a space ("file or directory not found:
    Beamo"), so it is not evidence.
  - Causes, each checked by a rerun that changed only that factor (see
    `docs/local-test-runbook-ubuntu.md` §6):
    - 419: WSLg `WAYLAND_DISPLAY=wayland-0` sent GTK to the Wayland
      compositor instead of Xvfb ("Window did not reach (800, 600)",
      allocation +52x89). This corrects the earlier "host fonts and theme"
      note for `test_limits_line_158`.
    - 448: `/tmp` is a 3.9 GB tmpfs, filled to 100% by three old pytest
      basetemps (ENOSPC). Only this user's idle `/tmp/pytest-of-ilove/pytest-*`
      were removed.
    - 1: `xdpyinfo` was missing; `x11-utils` was apt-installed in WSL.
    - The rest (preview gate, bare `python3`, nested pytest output) did not
      recur under the corrected harness.
  - Second-order harness causes found while matching `ci-hosted.sh`
    `run_pytest`:
    - 267: `-n 200` was missing, so the isolated-X11 guard refused `:99`.
    - 65: `PYTHONPATH=<repo>/src` was missing (CI exports it).
    - 12: Python 3.14 PEP 765 `SyntaxWarning` for the `return` in the
      `finally` block at `support_export.py:1364`, emitted on every compile
      under `PYTHONDONTWRITEBYTECODE=1`. Tk child tests require an empty
      stderr. The same 12 failed identically on unchanged main 6f3d907e
      (`~/work/bw-main-6f3d907e`). They pass with bytecode caching.
  - **Final local full suite on 44dd0bcd: 17,499 passed, 0 failed, 0 errors,
    94 skipped** (2026-12-01 22:36:51Z to 23:18:17Z, 41m21s).
    - Harness: native clone `~/work/bw-decisions-20261201`, venv
      `~/.venvs/bw-ci-0903` (system site packages; pytest 9.0.3,
      cryptography 50.0.1, qrcode 8.2) first on PATH.
    - Display and session: `-u WAYLAND_DISPLAY`, `GDK_BACKEND=x11`,
      `PYTHONPATH=src`, `BEAMO_ISOLATED_X11_TEST=1`, a private
      `XDG_RUNTIME_DIR`, `xvfb-run -a -n 200` at 1600x1000x24 / 72 DPI,
      default `/tmp`.
    - Orca was deselected, as in CI's suite half.
  - Skipped (94), all tools missing on this host, not passes:
    - 43 Playwright;
    - 28 QR decoder;
    - 12 manufacturing ISO absent;
    - 5 Chrome;
    - 2 lb config;
    - 2 Go;
    - 1 gcloud;
    - 1 Windows-only (BW-162).
  - NOT RUN locally: `test_accessible_runtime::test_orca_announces_every_result`
    (Orca and speech-dispatcher are not installed in WSL; hosted CI runs it).
  - Also run: the new inhibitor tests plus `test_live_session_power.py`
    (26 passed), and 11 doc-reading test files (280 passed). ruff is clean on
    the changed test file.
  - Logs (local only): Claude scratchpad
    `C:\Users\ilove\AppData\Local\Temp\claude\d309d6dfe6141a4b\12da29cd-d15f-4fee-aa57-a63eef5e2165\scratchpad\`
    (`final_full.log`, `branch_full.log`, `branch_rerun*.log`,
    `main_rerun3.log`, `ab_x11.log`, `ci_suite*.sh`). The scratchpad can be
    cleared; this entry is the durable record.
- **Decision scope corrected (44dd0bcd).**
  - Ref 205 was "Canceled" only because its text was missing. It is now
    **OPEN, undecided**.
    - Searched: repo, backlog, `~/dev` checkouts, T3 threads.
    - Notion could not be searched: there was no Notion connector in this
      session.
    - Next action: read the Notion row (Jack or an agent with Notion), then
      decide it.
  - `refs-199-208-decisions.md` now has an "Implementation status and
    blockers" table.
  - Built and tested:
    - the fade gap;
    - unsigned releases;
    - Ref 207;
    - the Ref 203 merge rule (new in `docs/qemu-verify.md`);
    - D199-3 and D199-4 for today's single-erase journey. New tests show the
      screen-awake inhibitor is released at the end and on Stop. Mutation:
      removing the release fails both.
  - In force: Ref 202 (the cap), D5 (Option A), D6 and D10.
  - Decided but blocked on decisions that were not delegated (Jack):
    - D199-1: the Phase 3 journey; L6 and N2.
    - D199-2: the Ref 188 downloader; L3, D1 and D188-1..6.
    - Ref 204: L3, N1, D1 and D188-1..6.
    - D9 / Ref 206: L3 (Ref 185) and D186-1..6. The interim "no
      self-update; verified re-flash or replacement" policy is already in
      `docs/manufacturing.md`.
  - The 0.2.17 notes no longer claim that Ref 205 is decided.
  - Ref 116 and Ref 208: NOT TESTED / BLOCKED, untouched.
- Host changes: apt `x11-utils` in the existing WSL distribution; venv
  `~/.venvs/bw-ci-0903`; old pytest temp removed. No Windows, firmware,
  disk, USB, network or reboot change. Git identity was passed per command
  only, with no config change.
- PR #156 at 0fbed798 (before this update):
  - passed: CI gate (required), Linux image gate (46741712736), Windows
    launcher tests, CodeQL;
  - Greptile: 1 review, 5/5, 0 findings, 0 threads;
  - not counted as review or acceptance: Blacksmith Proof (skipped) and
    Devin (skipped: trial expired, no credits).
- Remaining, in order:
  1. The hosted gate and Greptile on the new head.
  2. Merge pinned to the head.
  3. Main `ci.yml` green on the merge.
  4. Tag v0.2.17.
  5. `release.yml` (version 0.2.17).
  6. Verify the published artifacts.
  7. Record the results.
  - Follow-up, not started (any owner): Python 3.14 portability of
    `support_export.py:1364` (PEP 765). The product runs Python 3.11 on
    bookworm, so no product effect today.

### UPDATE 2026-12-01 23:40Z — Ref 205 decided (design only); scope reconciled (Claude Opus 5.5, implementation sub-agent)

- Author/ref: Claude (Opus 5.5, high), sub-agent of the takeover parent,
  under Jack's delegated Refs 199-208 authority. Worktree
  `C:\Users\ilove\dev\BeamoTech\beamo-wipe-decisions-20261201`, branch
  `decisions/refs-199-208-unsigned-20261201`, on PR #156 head 3b3cb506.
  New commit 11da58ec (`docs:`) and this entry. Main is unchanged at
  6f3d907e.
- **Source found.** Ref 205 exists: Notion
  <https://app.notion.com/p/6860a633535c8256853b0159b3c99068>, "Add a
  refurbisher workflow for many computers", status "To do", last edited
  2026-11-17. The parent read it through its Notion connector and relayed
  the full text; this agent had no Notion connector. The earlier
  "unknown"/"canceled"/"OPEN: topic unknown" notes above (including the
  2026-11-24 Ref table row and the 23:25Z update) were caused by the
  missing connector, not a missing row. They stay as history; this entry
  supersedes them.
- **Decision: DONE.** D205-1..12 in
  `docs/decisions/refurbisher-workflow.md`, summarized in
  `refs-199-208-decisions.md` (status now "DECIDED, all of Refs 199-208").
  Profiles hold an allowlist of plan choices only and never secrets,
  identities, asset tags or authorization (L8). Any doubt rejects the whole
  profile (N3). Unfit choices are cleared with a reason, never swapped.
  Profiles live only in the Ref 185 state area. Cached images are
  re-verified per computer before final authorization (N1). Asset tags are
  optional per computer, kept with that computer's report and withheld from
  the sharing copy. The batch report is per-computer reports plus an index
  on the separate report USB (D6), read back, with no combined "all
  erased". Every gate runs on every computer.
- **Implementation: BLOCKED, nothing built.** The row's own prompt stops at
  design while Ref 184 is unapproved. Missing: the L3 amendment, N1 and N3
  (Jack, Ref 184 §4); the Ref 188 verified cache (D1, D188-1..6); the Ref
  193 journal (D193-1..5); the Ref 200 journey report (Phase 5). An asset
  tag or batch index on today's report was not built: it would be the
  feature ahead of its phase. Remaining acceptance: build D205-1..12 with
  the §7 tests (foreign profiles, changed hardware, gates, cache tampering,
  mixed outcomes, privacy) and a `qemu-verify.sh` case in one PR.
- Also changed: `docs/release-0.2.17.md` now says Refs 199-208 are decided
  (decisions, not features); `three-mode-architecture.md` §6 update note
  points to the Ref 205 record. No safety-law, claims, nwipe, flag or code
  change. Ref 116 and Ref 208 stay NOT TESTED / BLOCKED.
- Checks (local, WSL clone `~/work/bw-decisions-20261201` at 11da58ec, venv
  `~/.venvs/bw-ci-0903`, `PYTHONPATH=src`): 36 doc-reading test files plus
  `test_unsigned_release_path.py` and `test_physical_acceptance_{111,116}.py`:
  956 tests, 942 passed, 0 failed, 0 errors, 14 skipped (12 manufacturing
  ISO absent, 2 Chrome absent). The full suite was not rerun: this change is
  prose only, and the 44dd0bcd full run (17,499 passed, 0 failed) stands for
  the code. Hosted CI and Greptile were not started by this agent; the push
  triggers them on the PR.
- Remaining, in order (unchanged): hosted gate and Greptile on the final
  head; merge pinned to the head; main `ci.yml` green on the merge; tag
  v0.2.17; `release.yml` (unsigned launcher allowed; Ed25519 manifest and
  download signatures kept); verify the published artifacts; record the
  results.

### Checkpoint 2026-12-02 00:05Z — PR #156 final head 2dc9c1a8 awaiting gate and Greptile (Claude Opus 5.5, takeover parent)

- State: local note only, uncommitted in this worktree (not pushed, to avoid
  restarting CI). Main unchanged at 6f3d907e. Nothing merged, tagged or
  released.
- Checks on 2dc9c1a8: Windows launcher tests, CodeQL and Analyze
  (actions/go/js-ts/python) SUCCESS. Linux image gate (ci.yml run
  46769655804, job 143079823099) IN PROGRESS, 33 min into the parallel
  lint/tests step at 23:59Z. The last green run (46741712736) took 64 min for
  that step and 88 min in total, so it should finish around 00:55Z. Blacksmith
  Proof was skipped and does not count.
- Greptile: review 1 on 0fbed798, 5/5, no findings, no inline threads. No
  automatic review on the final head yet. Re-review requested on 2dc9c1a8:
  issuecomment-7330017203.
- Next: when the gate is green and Greptile is clean on 2dc9c1a8, follow steps
  4-9 of the BW-TAKEOVER plan (pinned merge -> main ci.yml -> tag v0.2.17 ->
  release.yml -> verify -> record).
- Blockers: none that need Jack. Waiting on hosted CI and Greptile only. Ref
  116 untouched.
- 2026-12-02 00:04Z: Greptile review 2 on the final head 2dc9c1a8: 5/5,
  no findings, no inline threads (summary issuecomment-7325355874 updated
  00:02:18Z; "Greptile Review" check SUCCESS). Greptile is done for this
  head. The only merge blocker left is the Linux image gate.

### UPDATE 2026-12-02 02:25Z — PR #156 merged; main ci.yml attempt 1 failed on the known QEMU lost-release race (Claude Opus 5.5, takeover parent)

- PR #156 merged pinned to 2dc9c1a8 as d2fc23fb (2026-12-02 00:51:24Z).
  Every check on the head passed (CI gate, Linux image gate, Windows,
  CodeQL + 4 Analyze, Greptile Review, Devin Review). Greptile review 2 on
  2dc9c1a8 was 5/5 with no findings.
- Main ci.yml 46782425377 on d2fc23fb, attempt 1: FAILED. Steps 7 (lint,
  types, tests) and 8 (ISO) passed; step 9 failed in the `bios-sata-usb` case:
  "never emitted a new exact marker BEAMO_WIPE_KEY_RETURN_RELEASED" after the
  accepted Erase now press. The erase reached Working and Done.
  - Counts: KEY_RETURN_RELEASE_RECEIVED 51 = SUPERSEDED 46 + RELEASED 5. No
    SERIAL_MARKER_DROPPED, APP_FOCUS_* or XINPUT warning markers;
    XINPUT_LOG_SCANNED=1.
  - Classification: a real BW-QEMU-FLAKES part (a) recurrence. This is the
    first one since the part (c) serial lock (b877b08a), and it has no drop
    line, so (c) does not explain it. Per the 2026-11-26 note, it reopens
    part (a) as an X/input-level loss below Tk's `<KeyRelease-Return>`
    binding. It is not a product safety defect (press accepted once, erase
    completed). The 2026-12-10 "close as explained by (c)" proposal is void.
  - Evidence: `%USERPROFILE%\beamo-release-evidence\qemu-flakes-a-46782425377\`
    (ci-evidence artifact + failed job log, SHA256SUMS, 119 files).
- Action: failed-jobs-only rerun (the documented recurrence policy), attempt 2
  requested 02:2xZ. Tag/release wait for a successful push run on d2fc23fb.
- Follow-up (OPEN, not started): BW-QEMU-FLAKES part (a), X/input-layer
  investigation on hosted KVM, keeping one press, mandatory release and no
  repress.
- 2026-12-02 03:35Z: main ci.yml 46782425377 attempt 2 on d2fc23fb SUCCESS
  (Linux image gate, Windows, CI gate).
- Main has moved: Jack merged PR #157 "CI: run only on free capacity (no paid
  runners)" as 727fda51 (02:49Z). It moves every workflow, release.yml
  included, from Blacksmith to ubuntu-24.04 / windows-2025. Version unchanged
  at 0.2.17. `release.yml` publishes only the main HEAD, with tag == GITHUB_SHA
  and a green push ci.yml on that SHA. So v0.2.17 goes on 727fda51, after its
  main ci.yml (46797927959, in progress at 03:36Z) passes. d2fc23fb is not
  tagged.
- 2026-12-02 04:40Z: main ci.yml 46797927959 attempt 1 on 727fda51 FAILED
  (the first main run on GitHub-hosted ubuntu-24.04). Step 7: 1 failed,
  17576 passed, 16 skipped (57:49).
  `tests/test_tk_runtime.py::test_held_space_does_not_shutdown_failed_done`
  stayed at WORKING when its 3 s wall-clock deadline expired, waiting for a
  fake 0.05 s failing erase to reach Done. The test is unchanged since Nov 18
  and passed on d2fc23fb and on PR #157. The run shares the runner with the
  parallel ISO apt installs. The "negative test" FAILED line in the log is the
  expected broken-copy rejection ("correctly rejected").
  Classified as a runner-timing flake (unproven). Evidence:
  `%USERPROFILE%\beamo-release-evidence\main-ci-46797927959-tk-timing\`.
  One failed-jobs rerun requested (attempt 2).
  - Follow-up (OPEN) if it recurs: a `test:` PR raising this deadline to
    match the 5/15 s siblings (the Done assertion stays), or making the wait
    event-driven. Not started.
- 2026-12-02 05:54Z: main ci.yml 46797927959 attempt 2 on 727fda51 SUCCESS
  (Linux image gate, Windows, CI gate). The Tk timing test passed on the
  rerun, so the deadline follow-up stays not started (one occurrence).
- Annotated tag v0.2.17 (tag object 38f71de0) -> 727fda51, pushed. Tagger
  identity is the repo's established one (passed with `git -c`, no config
  change).
- release.yml dispatched: run 46820564362 (workflow_dispatch, --ref main,
  version=0.2.17, head 727fda51), in progress. Next: verify the published
  assets, then open a records PR.

### UPDATE 2026-12-02 07:20Z — 0.2.17 published from 727fda51 and independently verified (Claude Opus 5.5, takeover parent)

- Author/ref: Claude (Opus 5.5) as the takeover parent, Windows host `abs`.
  Records branch `records/release-0.2.17-20261202` (worktree
  `..\beamo-wipe-records-20261202`) on main 727fda51. The checkpoint notes
  above were written uncommitted in the decisions worktree and moved here.
- Merges on main:
  - PR #156 -> d2fc23fb (pinned to 2dc9c1a8, 2026-12-02 00:51:24Z).
  - PR #157 (Jack, "CI: run only on free capacity", every workflow moved
    off Blacksmith) -> 727fda51 (02:49Z). This became the main head and the
    release source.
  - No other open PRs (checked 2026-12-01 23:59Z: only #156).
- Main ci.yml (push) on the release source 727fda51: run 46797927959, attempt 2
  SUCCESS. Attempt 1 failed one test
  (`test_tk_runtime.py::test_held_space_does_not_shutdown_failed_done`,
  3 s deadline, classified above as runner timing, one occurrence).
- Tag: annotated v0.2.17 (object 38f71de0) -> 727fda51.
- release.yml run 46820564362 (workflow_dispatch, ref main, version 0.2.17):
  SUCCESS on attempt 1. Both jobs passed: "Qualify customer image bytes" and
  "Sign and publish verified release". GitHub release "Beamo Wipe 0.2.17"
  published 2026-12-02T07:04:01Z, marked Latest, not a draft or prerelease,
  16 assets. build_id 9a7fb83d-c17e-543a-8ede-c4b1149a5566.
- Independent verification (2026-12-02 ~07:15Z): all assets downloaded with
  `gh release download`. Checked with the 0.2.16 verifier
  (`verify_release.py`, sha256 173f1f25…14f4, WSL venv bw-20261201,
  cryptography 50.0.1, pycdlib) against this checkout at 727fda51.
  ALL CHECKS PASSED:
  - keys.json equals `packaging/release-keys/keys.json`;
  - the manifest and release-downloads.json signatures were "accepted version
    0.2.17 key 93caaf7ca93eff4d";
  - SHA256SUMS (iso 39b7c54e…87ef, manifest 497f6ecc…6f58) and all 14
    downloadable inventory entries match their size and hash;
  - the manifest is 0.2.17 and its source names 727fda51; nwipe 0.42 @
    6082bde0, pinned `/usr/lib/beamo-wipe/nwipe`; prior_stable 0.2.11;
  - every `.sha256` sidecar matches, including the decompressed USB image
    (img 4877607f…dc54);
  - `Start Beamo Wipe.exe` in the ISO is UNSIGNED (PE certificate table
    0,0), sha256 50f47874…4cbb, recorded in the ISO's `desktop-build.json`.
    Unsigned release path verified end to end (directive 2).
- Not tested here: physical boot, physical USB writing, Ref 116 (Jack's
  hands-on item, untouched). The release's `untested-physical.txt` is
  unchanged policy.
- Follow-ups (OPEN, none blocks 0.2.17):
  - BW-QEMU-FLAKES part (a), reopened (see that section).
  - If `test_held_space_does_not_shutdown_failed_done` times out again on
    the GitHub-hosted runners: a `test:` PR that gives it the 5-15 s
    deadline its siblings use, keeping the Done assertion.
  - Ref 205 implementation blocked on its documented prerequisites (see the
    Ref 205 entry above).
  - BW-182 signing: an Authenticode certificate stays a later nice-to-have,
    never a release gate.

## BW-CLOSE-20261203 — Jack's "finish everything agent-doable" pass: backlog decided, fixed or handed to Jack (IN PR; LIST OF JACK'S REMAINDERS BELOW)

- Date/author: 2026-12-03 / Claude (Opus 5.5) as the active writer, Windows
  host `abs` with its WSL Ubuntu. Branch `fix/backlog-close-20261203` from
  main 01aed093, worktree `C:\Users\ilove\dev\BeamoTech\beamo-wipe-close-20261203`,
  native WSL clone `~/bw-close-20261203`.
- Authority: Jack's direction relayed 2026-12-02: "continue working this
  project until everything agent-doable is finished ... For judgment calls
  inside this project's own scope, decide and proceed, and report the
  decision. Stage anything that needs Jack himself ... Ref 116 physical
  acceptance stays with Jack and hardware."
- Commits on the branch:
  - 1f85ec09 `fix:` BW-183-FAT-ALIAS. `scripts/check-beamo-stick.py` records
    the (st_dev, st_ino) of every ignored OS-file name and every checked
    release entry; an ignored name that is the same folder entry as a
    release file or folder (a FAT 8.3 short-name alias) is reported as a
    changed release entry and no longer ignored. Tests use hard links as the
    alias stand-in (3 alias cases plus ordinary OS files that still pass).
    Mutation (call removed): the alias tests fail. Decision (Jack's earlier
    either/or): entry identity, not name-based skipping removal, because it
    keeps the Windows/macOS clutter tolerance customers need.
  - 9afd6d5b `test:` the nine 3 s Tk runtime waits get a 15 s budget (the
    asserted outcome is unchanged). Cause: main 727fda51 ci.yml 46797927959
    attempt 1 timed out `test_held_space_does_not_shutdown_failed_done` on
    the GitHub-hosted runner while ISO apt work shared it.
  - de4a253f `fix(ci):` `scripts/qemu-verify.sh` retries debsecan up to 3
    times only for "error: while downloading" (30 s apart); any other
    failure, fixed vulnerabilities or three lost downloads still fail the
    gate. Classifies main 5474da80 (ci.yml 45696176943) as a Debian
    security-tracker download failure. Tests: `tests/test_qemu_debsecan_retry.py`
    (8 outcome sequences, fake debsecan); mutation (no break) fails them.
  - 4f9aa558 `docs:` `docs/local-test-runbook-ubuntu.md` §5 expected results
    refreshed (decode depth fixed by PR #152; Orca runs in hosted CI; the
    2026-12-01 full-suite numbers).
  - dfab1aa1 `fix:` PEP 765 follow-up from BW-TAKEOVER: the `return` in
    `read_export_log`'s finally block moved out (body unchanged in
    `_read_authenticated_log_fd`; close failure sets a flag). Python 3.14
    `-W error::SyntaxWarning` compile: old file errors, new file clean.
  - plus this record.
- Local checks (WSL Ubuntu, Python 3.14.4, venv `~/.venvs/bw-ci-0903`,
  Xvfb 72 DPI, runbook §6 env):
  - subset on 4f9aa558: test_stick_check, test_tk_runtime, test_qemu_*,
    test_security_audit_2026_09_03, test_runbook, test_ci_hosted,
    test_blacksmith_ci, test_ci_evidence_pipeline,
    test_usb_download_verification, test_x_input_markers: all passed except
    platform skips (exit 0).
  - dfab1aa1: the 9 `read_export_log` test files (report cleanup, export
    regressions, USB report workflow, result presentations): all 219 passed.
  - Not run locally: the full suite and Orca (hosted CI runs both on the PR).
- Decisions (inside the project's scope, made under the authority above):
  - BW-QEMU-FLAKES part (a): CLOSED as a known harness flake. Two
    lost-release recurrences since the #124 layer diagnostics (b0fe7c59,
    d2fc23fb), each passed on one failed-jobs rerun; the product fails safe (the Done keyboard stays
    unarmed, no erase is repeated). Policy kept: one classified rerun.
    Reopen if it fails twice on one SHA or more than once in 10 consecutive
    main runs. Evidence: `%USERPROFILE%\beamo-release-evidence\qemu-flakes-a-46782425377\`.
  - Historical October incident attributions (PASS8 SIGTERM, PASS9 trace,
    PASS16 loop probe, PASS18 74.93 ms GTK latency, PASS19 aborts): CLOSED as
    unattributable. The host and its audit logs are gone, Jack answered "No,
    not knowingly", and nothing recurred across releases 0.2.14-0.2.17.
    Reopen on recurrence.
  - BW-INT owner questions: already answered on 2026-11-10
    (`docs/decisions/ui-review-owner-answers-2026-11-10.md`); only native
    review and physical checks remain (Jack's list below).
  - BW-HOST-A11Y-PKGS: SUPERSEDED. The Orca test runs in every hosted gate,
    so no package install on a local host is needed.
  - BW-183-FAT-ALIAS: DONE in 1f85ec09 (see above).
  - Main 5474da80 failure: CLASSIFIED and fixed (de4a253f).
  - Tk 3 s timeout follow-up: DONE (9afd6d5b), started after its first
    occurrence because GitHub-hosted runners are now the only CI.
- Remaining for this branch: push, PR, CI gate and Greptile on the final
  head, merge pinned, main ci.yml green on the merge.
- Jack's remainders (hardware, credentials, money or his decision), staged:
  - Ref 116 and Ref 208 physical acceptance (NOT TESTED / BLOCKED).
  - Ref 184 §4 (L3, L6, N1-N5), D1-D4, D7, D8, D11 and the Refs 185-198
    D-items; Ref 205 implementation waits on them.
  - BW-182 Authenticode certificate (optional; never a release gate).
  - Native-speaker review of the translations.
  - Hardware checks: real audio, Orca listening, phone QR scans, keymaps,
    terminals, real report USB.
  - BW-183 acceptance on a real Windows VM / physical stick.
  - Notion mark-offs and the Ref 197 split (no Notion connector here).
  - Cursor mirror sign-in.
  - beamo-wipe-usb: boot evidence and physical acceptance of the package;
    merging the 0.2.17 ISO repin PR (an explicit human pin change).

### UPDATE 2026-12-03 09:56Z / 11:17Z — PR #159 merged; main CI green (Claude Opus 5.5)

- PR #159 (branch `fix/backlog-close-20261203`, head 4a7d5234) merged pinned
  as 3112ffbc at 2026-12-03 09:55:23Z.
  - Every check on the head passed: CI gate, Linux image gate (ci.yml
    47067669120), Windows launcher tests, CodeQL and its 4 Analyze jobs.
  - Greptile: 1 review, 5/5, no findings, no inline threads.
  - Not counted: Devin was skipped (trial expired) and Blacksmith Proof
    was skipped.
- Main on 3112ffbc: ci.yml 47080869153 SUCCESS (completed
  2026-12-03T11:17:13Z; Windows launcher tests, Linux image gate and CI
  gate all success, first attempt) and CodeQL 47080867169 SUCCESS.
  BW-CLOSE-20261203 is therefore DONE: every agent-doable item is closed;
  only Jack's remainders listed in that entry are open.
- beamo-wipe-usb:
  - PR #28 merged as 1ea1048 (main validate 47069664619 success).
  - PR #29 (0.2.17 ISO repin) was staged for Jack's merge (merged
    2026-12-04, below).
- Later on main (not this thread): PR #160 (Cloud Build CI config on the
  free-tier worker) merged as 1fd70022 on 2026-12-03 18:01Z; main ci.yml
  47168956929 and CodeQL 47168955128 on 1fd70022: success.

### UPDATE 2026-12-04 — 0.2.17 USB repin merged with Jack's approval (Claude Opus 5.5)

- Authority: "Jack approves merging PR 29 and everything else pending"
  (relayed 2026-12-04).
- beamo-wipe-usb PR #29 merged pinned to head c6e0052 as c9973b9
  (~07:12Z). The merge tree equals the tested head; main validate run
  47287410312 on c9973b9: success. The usb backlog records it in PR #30.
- Removed from Jack's list above: merging the 0.2.17 ISO repin.
- No other agent-doable item is pending. "Everything else pending" had no
  other open PR in either repo; the remaining items need Jack's hardware,
  sign-ins or content decisions (the Ref 184 §4 / D-item answers are
  choices between options, which a blanket approval does not pick), so
  they stay on the list in BW-CLOSE-20261203.
- This note lands as the records update for both events above.

## BW-DECIDE-BUILD-20261204 — Owner delegated every remaining decision; Ref 184 §4/§6 and Refs 185-198 decided; three-mode build started (DECIDED; BUILD IN PROGRESS, PHASE BY PHASE)

- Date/author: 2026-12-04 / Claude (Opus 5.5), Windows host `abs` with its
  WSL Ubuntu. Branch `decisions/refs-184-198-20261204` from main e0410689,
  worktree `C:\Users\ilove\dev\BeamoTech\beamo-wipe-decisions-20261204`;
  WSL clone `~/bw-close-20261203` (same branch, patch-applied for tests).
- Authority (owner, 2026-12-04): "When it comes to anything that is just a
  decision to be made, go ahead and make all of those decisions yourself now
  and then go ahead and start work on all of them and then finish them all."
- DONE in this branch: `docs/decisions/refs-184-198-decisions.md` decides
  Ref 184 §4 (L3, L4, L6, L7, N1-N5; L18 note confirmed stale),
  D1-D4, D7, D8, D11 and every D-item of Refs 185-198, including the
  Ref 196/197 split. `AGENTS.md` "Safety boundaries" carries the new laws;
  each Ref 184-198 record and `refs-199-208-decisions.md` point to it.
- Main calls:
  - The catalog is embedded in each signed release, so there is no new key.
  - Windows 11 comes from an owner-supplied, hash-checked ISO.
  - Ubuntu 24.04 LTS and Debian 13 are installed by their own installers.
  - Two images come from one build: today's system image plus a full-layout
    image.
  - There is no issuer pinning and no Wi-Fi carry-over.
  - Backups go to FAT32 or exFAT only.
- Local checks: the 53 doc-scanning test files passed in WSL (Python 3.14),
  except `test_live_session_power.py::test_inhibit_is_live_only_and_releases`.
  That test also fails on clean main e0410689 in this WSL (a FakeProc without
  `__exit__` under Python 3.14 subprocess), so it is unrelated. Hosted CI
  passes it.
- Build plan and order: the "Build order and acceptance" table in the
  decisions record. Next: Phase 1, Ref 189 Computer check.
- Still not agent-doable (hardware, a person):
  - Ref 116 and Ref 208 physical rows;
  - supplier stick sizes (D185-2);
  - real Wi-Fi and phones;
  - Windows Setup and first boots on real PCs;
  - Windows/macOS insertion behaviour of the full-layout stick.
- Progress 2026-12-04 (Claude, Opus 5.5):
  - Decisions: PR #162 (head 687a8cbf). The Greptile L3/D185-4 finding was
    fixed and its thread resolved. Waiting on the Linux image gate, then merge.
  - Ref 189: PR #163, branch `feat/ref189-computer-check-20261204`, head
    0aa17913. Both Greptile findings were fixed and answered on the PR:
    missing power readings are now unavailable, and the network reading is
    correct under the kiosk's PrivateNetwork. Waiting on CI and a Greptile
    re-review, then merge after #162.
  - Ref 185 part 1: branch `feat/ref185-usb-layout-20261204`, stacked on
    Ref 189.
    - Built: `src/beamo_wipe/usb_layout.py` (read-only resolver),
      `scripts/build_full_layout_image.py`, the kiosk layout marker, the
      `ci-hosted.sh` build step, and the `bios-full-usb`/`uefi-full-usb`
      QEMU probes with publisher evidence names.
    - Tests: `tests/test_usb_layout_185.py`.
    - Local: ruff, the S subsets, mypy, shellcheck and the focused tests
      pass in WSL. The full suite result is recorded on the PR.
    - The hosted QEMU proof of the full-layout boots is still pending: the
      PR's Linux image gate.
  - Open BW-185-P2: the state/cache mount module and the D185-4 file-system
    re-create (a `safety:` PR).
    - Mounts: by boot-disk partition only, `nosuid,nodev,noexec`, under
      `/run/beamo`.
    - Tests: regular-file fixtures.
    - Needed before Ref 188 cache writes and the Ref 193 journal.
  - Open BW-185-PUB: publish the full-layout image (compressed, with a block
    map) through `release.yml`, `prepare_release_assets.py`,
    `publish_release_gcs.py` and `verify-usb-download.py`.
    - This changes release automation, so it lands with the next authorized
      release.
    - `docs/manufacturing.md` keeps the system image as the only golden image
      until then.
  - Next in order: Ref 185 P2, then Refs 186/187, 188/204, 206 (Phase 2).
  - BW-185-P2: built on branch `feat/ref185-areas-20261204`, stacked on
    Ref 185 part 1.
    - Code: `src/beamo_wipe/usb_areas.py`, plus `usb_layout.area_partition`
      and the shared ext4 format constants.
    - Tests: `tests/test_usb_areas_185.py` uses fake tools and mount tables
      plus one real `mkfs.ext4` on a regular file. These tests, ruff and
      mypy pass in WSL.
    - Remaining: the UI prompt that creates `RecreateConsent` (with Ref 190)
      and the first callers (Refs 188, 193).
  - Ref 186 design note: the kiosk unit has `PrivateNetwork=yes` and
    `RestrictAddressFamilies=AF_UNIX`, so Wi-Fi and downloads need a
    separate network helper service outside the kiosk, reached over
    AF_UNIX. Keep the kiosk itself offline.
  - Refs 186/187 part A: built on branch
    `feat/ref186-187-network-base-20261204`, stacked on Ref 185 part 2.
    - Packages, unit hardening, firewall, clock floor, iwd and networkd
      configuration, kiosk markers and the QEMU `require_network_off_marker`.
    - Tests: `tests/test_network_base_186_187.py`, including a real
      `nft -c` in a user namespace. These tests pass in WSL.
    - Not yet proven: that the bookworm-backports firmware package names
      (`firmware-mediatek` and the others) install. This needs the hosted
      ISO build.
    - Part B is not started: the Connect screen, network start and stop
      from an install journey, and an HTTPS clock check.
  - Ref 188 part 1: built on branch `feat/ref188-os-catalog-20261204`,
    stacked on the network base.
    - Code: `os_catalog.py`, `os_catalog.json` and
      `scripts/build_os_catalog.py`. The catalog was built 2026-12-04 in
      WSL from signed SHA256SUMS/SHA512SUMS, verified with `gpgv` against
      the pinned Ubuntu and Debian CD key fingerprints.
    - Tests: `tests/test_os_catalog_188.py` passes.
    - BW-188-WIN (open, needs a person): pin the official Windows 11
      Home/Pro ISO SHA-256 values from Microsoft's download page into
      `windows-11.accepted_sha256`, and set `support_until` to that
      feature version's end of servicing. Until then Windows is not
      offered.
    - Re-run the builder before each release so the catalog picks up new
      point releases.
  - Local full suite (6 shards, Python 3.14 WSL) on the network-base head:
    the first finished shard failed only
    `test_laptop_power.py::test_inhibitor_failure_and_unexpected_exit_never_claim_active`.
    That test also fails on clean main (a FakeProc without `__exit__` under
    Python 3.14), so the failure is pre-existing.
