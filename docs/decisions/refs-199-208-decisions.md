# Decisions: Notion Refs 199-208, the GTK fade gap and unsigned releases

> **Status: DECIDED 2026-12-01, all of Refs 199-208. Implementation:
> partly built; the rest is blocked on named prerequisites (see
> "Implementation status and blockers").** Ref 205 was decided last, once
> its Notion text was available (see "Ref 205" below). Made by Claude (Opus 5.5, high effort)
> under Jack's 2026-11-30 directive. The directive was relayed on 2026-12-01
> and delegates "ALL D-decisions BW-199 through BW-208" and the GTK
> fade-gap call to the agent. It also says that releases must not need the
> Azure signing certificate.
>
> **Scope.** "BW-199 through BW-208" means Notion Refs 199-208, the
> repository's only matching packet. It lists those Refs with their
> D-items: `.ai/memory/unfinished-work.md`, BW-NOTION-REFS-184-208-20261124.
> That covers D199-1..4, D205-1..12 and the Ref 184 items those Refs own:
> D5 (Ref 201), D6 and D10 (Ref 200) and D9 (Ref 206).
>
> **Out of scope, still Jack's:**
> - Ref 184 §4 (the L3 and L6 amendments, N1-N5);
> - D1-D4, D7, D8 and D11 (Phase 4, Refs 192-197);
> - the Refs 185-198 D-items;
> - Ref 116 and Ref 208 physical acceptance, which stay NOT TESTED /
>   BLOCKED.
>
> **No safety law changes.** Every `AGENTS.md` rule and every
> `docs/claims.md` prohibition stays in force. None of these decisions
> needs an amended law.

## Principles used for every call

1. **Fail closed.** When two options are both honest, take the one that
   keeps the current safety model with fewer new moving parts.
2. **Decide the product choice now, build in phase order.** These Refs
   depend on Ref 184 phases that are not decided or built. The download,
   network and install journeys do not exist yet. A decision ends the
   wait for a choice. It does not jump the phase gate.
3. **Build now what stands alone.** A decision that needs no new journey
   is built and tested in this change. Those are the fade gap, the
   unsigned-release policy, the Ref 207 claims review and the Ref 200/202
   baselines, which already exist.

## Decisions

| Ref / ID | Question | Decision | Built now? |
|---|---|---|---|
| D199-1 | Whole-journey estimate | **Per-step estimates.** A whole-journey "about N" only when every remaining step has an estimate. | No: Phase 3 |
| D199-2 | Download pause | **Offer pause** for downloads only. Erase and install have Stop only, as today. | No: Phase 2/3 (Ref 188) |
| D199-3 | Finish sound | **Only at the journey's end and when the owner is needed.** For today's single-erase journey that is the current finish sound, unchanged. | Unchanged today |
| D199-4 | Screen awake | **Whole journey.** Released at the end or on Stop. Today's erase inhibitor is unchanged. | Unchanged today |
| D6 (Ref 200) | Where the report is written | **Keep today: `/tmp` plus a separate report USB only.** Not the Beamo USB state area. | Already built |
| D10 (Ref 200) | Telemetry | **None.** | Already true |
| Ref 200 | Report write and read-back | Today's separate-USB export with read-back (`REPORT_READBACK_FAILED` on mismatch) is the baseline. The journey report extends it in Phase 5. | Baseline exists |
| D5 / Ref 201 | Firmware sanitize | **Keep Option A** (nwipe overwrite only). The Ref 201 evaluation is closed by `ssd-firmware-erase.md`. | Nothing to build |
| Ref 202 | Image size budget | **System image hard cap 2 GiB.** `build-usb-image.sh` already enforces it. 0.2.16: ISO 846,200,832 bytes, img.gz 957,144,137 bytes. OS downloads go in the Ref 185 cache, never the system image. | Cap exists |
| Ref 203 | QEMU harness for new journeys | **Extend `qemu-verify.sh` per journey, in the same PR as the journey.** A journey without its QEMU case does not merge. No separate harness project now. | **Yes**: the merge rule is in `docs/qemu-verify.md` |
| Ref 204 | Offline staged media | **Phase 2.** Staged media is verified against the same signed-catalog hashes as downloads (N1, L13). It is never installed unverified, and it never replaces the network path's checks. | No: blocked (below) |
| Ref 205 | Refurbisher workflow for many computers | **Reusable plan profiles that preselect choices and never authorize.** No secrets, identities or authorization in a profile; the whole profile is rejected on any doubt; every gate runs on every computer; a cached image is re-verified per computer; optional asset tags and a batch report on the separate report USB. D205-1..12 in [refurbisher-workflow.md](refurbisher-workflow.md). | No: design only; blocked (below) |
| D9 / Ref 206 | Self-update | **Signed and manual, never automatic, never during a journey (N5).** Until it is built, updating means re-flashing a verified release image and checking the stick (Ref 183). | No: Phase 2 |
| Ref 207 | `docs/claims.md` review | **Reviewed against 0.2.16.** No new feature claim (three modes are not built). One honesty line added: the unsigned launcher's unknown-publisher warning. | **Yes** |
| Ref 208 | Physical acceptance | **NOT TESTED / BLOCKED.** Jack's hands-on item, like Ref 116. This PC has no physical access. | No (Jack) |
| GTK fade gap | Restart the review countdown when the help popover's fade starts (`closed`) or ends (`hide`)? | **On `hide` only.** | **Yes** |
| Unsigned releases | Must a release refuse an unsigned launcher? | **No. Signing is optional, opt-in and never a release gate.** | **Yes** |

## Reasoning for each

### Ref 199, journey timeline

- **D199-1, per-step estimates.** A whole-journey total adds steps whose
  times are unknown (downloads over unknown links, install on unknown
  disks). It would invent precision. Per-step ranges plus an "about"
  total only when every remaining step has an estimate keeps the honesty
  rule (R3) that today's erase progress already follows.
- **D199-2, offer download pause.** Pausing a download destroys nothing.
  A verified download resumes with a re-check of the hash. Erase and
  install keep Stop only, because a paused overwrite or a half-written
  install is a state the owner cannot judge.
- **D199-3, sound only at the end or when needed.** A sound after every
  step teaches people to ignore it. The sound matters when the owner must
  act ("Remove the USB and restart") or the journey is over. Today's
  journey is one erase, so today's sound is unchanged.
- **D199-4, keep the screen awake for the whole journey.** A sleeping
  screen mid-journey looks like a crash. The release at the end or on
  Stop keeps today's erase inhibitor behaviour. The screen-awake probe
  (BW-168) already covers the erase part.

### Ref 200, report (D6, D10)

- **D6, keep `/tmp` plus a separate USB. This differs from the Ref 184
  recommendation.** The recommendation needs a writable state area on the
  Beamo USB. That needs the L3 amendment and the Ref 185 layout, and
  neither is approved or built. Writing to the boot USB also cuts into the
  Ref 183 stick check's "system partition is read-only" assumption. The
  separate-USB export works today and reads its file back. Revisit this
  only after Ref 185 ships.
- **D10, no telemetry.** It matches L14 and the "No account" claim, and it
  needs no network. Telemetry would add a data flow that the listing must
  then disclose.

### Ref 201 and D5, firmware sanitize

The owner chose Option A on 2026-11-10 (`ssd-firmware-erase.md` §12). The
"evaluate" scope of Ref 201 is what that record already did. Further work
needs a hardware lab with spare disks. This remote-only PC cannot do that,
and nothing changes until such a lab exists. The SSD honesty lines in
`docs/claims.md` stay.

### Ref 202, image size budget

The budget is the cap the build already enforces: a 2 GiB bounded USB
image (`scripts/build-usb-image.sh`). 0.2.16 uses well under half of it.
The three-mode design stores OS downloads in a separate cache (Ref 185).
Only the app and its runtime count against the system image, so no new cap
or check is needed now. A Phase 2 PR that grows the image re-checks the
cap in CI as today.

### Ref 203, QEMU harness

A harness built before its journey exists cannot be checked against real
behaviour. Making the QEMU case part of each journey's merge gate gives the
same coverage without guessing. That is how `qemu-verify.sh` grew for the
existing screens.

### Ref 204, offline staged media

This is the offline form of the Ref 188 downloader. N1 and L13 already
require signed hashes for anything installed, so staged media gets the same
verification. Nothing about it can be built before the catalog exists.

### Ref 205, refurbisher workflow

**Source.** Notion row
<https://app.notion.com/p/6860a633535c8256853b0159b3c99068>, "Add a
refurbisher workflow for many computers", Ref# 205, status "To do", last
edited 2026-11-17. The takeover parent read it on 2026-12-01 through its
Notion connector and relayed it. The goal is less repeated setup without
automating destructive authorization. It requires Refs 184, 188, 193 and
200, and its prompt says to stop at analysis and design while Ref 184 is
not approved.

**Correction.** Earlier in this record and the backlog, Ref 205's topic was
"unknown" (an earlier draft also marked it canceled). That came from the
implementation agent's missing Notion connector, not from a missing row.
The backlog keeps those notes as history.

**Decision.** A profile saves the plan, not the decision. It holds only an
allowlist of plan choices and preselects them on the plan screen. It never
holds secrets, disk or computer identities, asset tags or any
authorization, and it never skips a screen (L8). Any doubt rejects the
whole profile (N3). A choice that does not fit this computer is cleared
with a reason, never swapped. Profiles live only in the Ref 185 state area,
so no second writable medium sits beside the targets during discovery. A
cached image is re-verified against the signed catalog on every computer
before its final authorization (N1). Asset tags are optional, typed per
computer and kept with that computer's report. They are withheld from the
sharing copy like serials. The batch report is per-computer reports plus an
index on the separate report USB (D6), read back, with each exact result
and no combined "all erased".

**Why.** Each computer's erase decision concerns its own disks, so it is
made fresh each time. Leaving identity out of profiles means the disk list
always comes from discovery. Whole-profile rejection and per-computer
re-verification are the fail-closed choices. Full reasoning and the test
plan are in `refurbisher-workflow.md` §4 and §7.

**Built now: nothing.** The row's own gate applies: Ref 184 is a proposal.
Profiles need the L3 amendment and N3, cache reuse needs Ref 188, resume
needs Ref 193, and the batch report extends the Ref 200 journey report.
Adding an asset tag or a multi-report index to today's single-erase report
would build the feature ahead of its phase, so it was not done.

### Ref 206 and D9, self-update

Automatic updates on an erase tool add a network path that changes the
code which decides what to erase. That is the wrong trade. A signed,
manual update outside any journey keeps the owner in control and fits N5.
It needs the Ref 185 writable area and the Ref 186 network, so it is
Phase 2. Until then, re-flashing a verified image is the update path.

### Ref 207, claims review

Every allowed bullet was checked against 0.2.16:

- guided nwipe;
- x64 with a boot menu, no Apple Silicon or Chromebook;
- the Beamo USB is not selectable;
- the SSD limits;
- no account;
- the source on the USB.

All still hold. Nothing from Refs 184-206 is built, so no new claim is
added (§8 of the Ref 184 record: claims only after verification). One
honesty line is added so that listing copy can match the boot card: the
Windows program may show an unknown-publisher warning because it is
unsigned.

### Ref 208, physical acceptance

This needs real PCs and a person at them. This host forbids physical-device
work (`AGENTS.md`, unattended development host). It stays NOT TESTED /
BLOCKED and is Jack's, together with Ref 116.

### GTK fade gap: release on `hide`

GTK 3 emits `closed` when the popover's fade-out starts. The popover
still covers the review until `hide`. That took about 0.37 s in the
2026-11-26 review and 0.17 s in a 2026-12-01 Xvfb probe. Releasing on
`closed` started the fresh five-second countdown while part of the review
was still covered. A reopen during the fade emits no new `show`, so the
reopened menu could sit over a running countdown.

Releasing on `hide` only:

- matches the rule that the countdown runs on a fully visible review (L6);
- fixes the reopen case;
- errs on the fail-closed side (Erase now stays disabled slightly longer).

The rebuild, screen-change and `close()` paths still release explicitly,
so a hold cannot outlive its screen. Tk and the console already remove
their menus at once. Built as a `safety:` commit with runtime tests that
fail with the old wiring.

### Unsigned releases

Signing removes no warning on day one (SmartScreen reputation builds
slowly; see `docs/code-signing.md`), and it costs money and an Azure
identity. 0.2.15 and 0.2.16 already shipped unsigned launchers through
the full qualification. The planned rule "refuse an unsigned launcher once
enabled" (signing plan step 3) is dropped. Signing stays opt-in behind
`BEAMO_AUTHENTICODE_ENABLED`. While enabled, a failed signing step stops
only that run, so a half-signed launcher is never published. The release's
own protections are unchanged:

- the Ed25519 manifest and download signatures;
- the pinned key;
- the hashes;
- the QEMU qualification of exact image bytes.

`tests/test_unsigned_release_path.py` keeps it that way.

## Implementation status and blockers

A decision is not a feature. This table separates what was built and
tested from what is still waiting. "Jack" means a decision that was not
delegated: the delegation covers Refs 199-208 only. The phases and laws are
those of the Ref 184 record (`three-mode-architecture.md` §4, §6 and §7).

| Item | State | Exact prerequisite still missing | Remaining acceptance |
|---|---|---|---|
| GTK fade gap | **Built** (`safety:` commit, runtime tests) | none | The hosted gate on the final head |
| Unsigned releases | **Built** (docs and `test_unsigned_release_path.py`) | none | 0.2.17 published unsigned through `release.yml` and verified |
| Ref 207 | **Built** (one `claims.md` line) | none | none |
| Ref 203 | **Built** as a merge rule (`docs/qemu-verify.md`) | none for the rule. Each new journey's QEMU case waits for that journey | Each journey PR adds its `qemu-verify.sh` case |
| Ref 202 | **In force** (the 2 GiB cap in `build-usb-image.sh`) | none | A Phase 2 PR that grows the image passes the cap in CI |
| D5 / Ref 201 | **In force** (Option A, `ssd-firmware-erase.md` §12) | none. Any further evaluation needs a hardware lab with spare disks, which does not exist | none now |
| D6, D10 / Ref 200 | **In force** (`/tmp` plus a separate report USB with read-back; no telemetry) | The journey report waits for Phase 5 and the journeys it reports on | Journey report built in Phase 5 |
| D199-3, D199-4 | **Today's single-erase journey complies, and both are tested.** The finish sound plays once at the end (`test_finish_sound_133.py`). The screen-awake inhibitor is held while the engine runs and released at the end or on Stop. Two fake-engine tests added 2026-12-01 in `test_runner_inhibitor_identity_order.py` fail if the release is removed | A multi-step journey to apply them to | Applied and tested when Phase 3 builds the journey |
| D199-1 | **Decided, not built** | A multi-step journey (Ref 184 Phase 3: Refs 190 and 191). Ref 191 needs the **L6 amendment** and Ref 198 needs **N2** (Jack, Ref 184 §4) | Per-step estimates, plus an "about" total only when every step has one |
| D199-2 | **Decided, not built** | The downloader (Ref 188, Phase 2): the **L3 amendment** (Ref 185), **D1** and **D188-1..6** (Jack) | Pause offered for downloads only; erase and install keep Stop only |
| Ref 204 | **Decided, not built** | The signed catalog and downloader (Ref 188, Phase 2): the **L3 amendment**, **N1**, **D1** and **D188-1..6** (Jack) | Staged media verified against signed-catalog hashes and never installed unverified |
| D9 / Ref 206 | **Decided. The interim policy is in force; the update feature is not built.** `docs/manufacturing.md` (support) already says that sticks never update themselves and that the update path is a verified re-flash or a replacement | The writable area (Ref 185, the **L3 amendment**) and the network (Ref 186, **D186-1..6**) (Jack) | Signed manual update, never automatic and never during a journey (N5) |
| Ref 205 | **Decided (D205-1..12), design only, not built** | The **L3 amendment** (Ref 185 state area), **N1** and **N3** (Jack, Ref 184 §4); the Ref 188 verified cache (**D1**, **D188-1..6**); the Ref 193 journal (**D193-1..5**); the Ref 200 journey report (Phase 5) | Built after Ref 200 with the `refurbisher-workflow.md` §7 tests (foreign profiles, changed hardware, gates, cache tampering, mixed outcomes, privacy) and its QEMU case |
| Ref 208 | **NOT TESTED / BLOCKED** | Jack's physical authorization and real PCs. This host has no physical access | Physical acceptance run by a person on real hardware |

Building any of the blocked rows now would mean deciding the Ref 184 §4
amendments or the Refs 185-198 D-items. They change safety law (L3, L6,
N1-N5) and were not delegated. None of the blocked rows has a part that
stands alone and is not already in force.

**Update 2026-12-04.** Every prerequisite marked "(Jack)" above that is a
decision is now decided: Ref 184 §4 (L3, L6, N1-N5), D1, D186-1..6,
D188-1..6 and D193-1..5. See [refs-184-198-decisions.md](refs-184-198-decisions.md).
D188-2 embeds the catalog in each signed release, so Ref 204 staged media
is checked against the hashes in that catalog. The rows above are now
waiting only on their build phase, not on a decision. Ref 208 still needs
a person and real hardware.

## What changed in the repository

- `src/beamo_wipe/ui/accessible_wizard.py` and
  `tests/test_help_menu_175.py`: the fade gap (`safety:` commit).
- `docs/code-signing.md`, `docs/claims.md` and
  `tests/test_unsigned_release_path.py`: unsigned-release policy and the
  Ref 207 line.
- `docs/qemu-verify.md`: the Ref 203 merge rule for new journeys.
- `docs/decisions/refurbisher-workflow.md`: the Ref 205 design record.
- This record. The Ref 184 and Ref 199 records now point here.
