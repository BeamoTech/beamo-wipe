# Decisions: Notion Refs 199-208, the GTK fade gap and unsigned releases

> **Status: DECIDED 2026-12-01.** Made by Claude (Opus 5.5, high effort)
> under Jack's 2026-11-30 directive. The directive was relayed on 2026-12-01
> and delegates "ALL D-decisions BW-199 through BW-208" and the GTK
> fade-gap call to the agent. It also says that releases must not need the
> Azure signing certificate.
>
> **Scope.** "BW-199 through BW-208" means Notion Refs 199-208, the
> repository's only matching packet. It lists those Refs with their
> D-items: `.ai/memory/unfinished-work.md`, BW-NOTION-REFS-184-208-20261124.
> That covers D199-1..4 and the Ref 184 items those Refs own: D5 (Ref 201),
> D6 and D10 (Ref 200) and D9 (Ref 206).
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
| Ref 203 | QEMU harness for new journeys | **Extend `qemu-verify.sh` per journey, in the same PR as the journey.** A journey without its QEMU case does not merge. No separate harness project now. | No journeys yet |
| Ref 204 | Offline staged media | **Phase 2.** Staged media is verified against the same signed-catalog hashes as downloads (N1, L13). It is never installed unverified, and it never replaces the network path's checks. | No: Phase 2 |
| Ref 205 | Unknown | **Canceled.** No scope exists in any record available to the agent. Reopen it only with the Notion row text. | Nothing |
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

### Ref 205, unknown

No record names a topic for Ref 205: the repository, the backlog and the
reachable T3 threads. Inventing a scope would be worse than canceling. It
reopens if Jack supplies the Notion text.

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

## What changed in the repository

- `src/beamo_wipe/ui/accessible_wizard.py` and
  `tests/test_help_menu_175.py`: the fade gap (`safety:` commit).
- `docs/code-signing.md`, `docs/claims.md` and
  `tests/test_unsigned_release_path.py`: unsigned-release policy and the
  Ref 207 line.
- This record. The Ref 184 and Ref 199 records now point here.
