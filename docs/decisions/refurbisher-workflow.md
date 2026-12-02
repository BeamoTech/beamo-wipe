# Decision record: refurbisher workflow for many computers (Notion Ref 205)

> **Status: DECIDED 2026-12-01 (design). Not built: blocked on named
> prerequisites (§9).** Made by Claude (Opus 5.5, high effort) under
> Jack's delegated authority for Refs 199-208 (see
> [refs-199-208-decisions.md](refs-199-208-decisions.md)). The decision ends
> the wait for the product choices. It does not approve Ref 184 or any
> safety-law change, and it does not jump the phase gate.
>
> **Numbering.** "Ref N" and "#N" in the source are Notion rows, not
> repository issue numbers.

## 1. Source

- Notion row: <https://app.notion.com/p/6860a633535c8256853b0159b3c99068>
- Title: "Add a refurbisher workflow for many computers". Ref# 205. Status
  "To do". Last edited 2026-11-17.
- Read on 2026-12-01 by the takeover parent through its Notion connector
  and relayed to this agent. This agent had no Notion connector, so the
  text below is the relayed text, not a direct read.
- Goal: reduce repeated setup without automating destructive
  authorization.
- Requires Ref 184 (architecture), Ref 188 (verified caching), Ref 193
  (journey recovery) and Ref 200 (reporting).
- Acceptance in the row:
  1. Save reusable plan profiles **without** secrets, computer identities
     or authorization. Validate every choice on each machine.
  2. Reuse a cached image only after re-verification.
  3. Optional asset tags and a batch report export, under approved privacy
     and storage rules.
  4. Fresh discovery, a full review and every erase gate on every computer.
  5. Tests: foreign profiles, changed hardware, cache tampering, mixed
     outcomes.
- The row's copyable prompt: inspect the approved Ref 184; if it is not
  approved, stop at dependent analysis and design. Profiles never
  authorize. No safety or claims changes, nwipe stays pinned, and no
  physical-host modification.

**Earlier records.** Until this record, the repository said Ref 205's topic
was unknown (first "canceled", then "OPEN"). That was a gap in the agent's
tools, not a missing row. Those notes stay in the backlog as history.

## 2. Today (facts from main `6f3d907e` and PR #156)

- One erase per boot. Discovery, the boot-USB exclusion, the owner box,
  the exact token, the five-second review and **Erase now** run every time.
  Nothing is remembered between boots.
- The Beamo USB is never written at runtime (L3, unamended).
- The report goes to `/tmp` and, if the owner chooses, to a separate report
  USB with read-back (D6). The full report has the serial; the sharing copy
  withholds serials, hardware IDs and device paths. No telemetry (D10).
- Ref 184 is a **PROPOSAL**: no §4 amendment (L3, L6, N1-N5) and none of
  D1-D4, D7, D8 or D11 is adopted. Refs 188 and 193 are design records,
  not built. The Ref 200 journey report is Phase 5, not built.

So the row's own gate applies: Ref 184 is not approved, and the work stops
at analysis and design. This record is that design.

## 3. Decisions

| ID | Question | Decision |
|---|---|---|
| D205-1 | What a profile may hold | **An allowlist of plan choices only:** the mode, the erase method, the replacement OS as a signed-catalog entry ID, whether to ask for an asset tag, and whether to offer a report export. Nothing else. |
| D205-2 | What a profile must never hold | **No secrets, identities or authorization:** no Wi-Fi or account passwords, licence keys or answer-file secrets (L14, N4); no serial, model, WWN, size, device path, MAC, hostname or asset tag; no owner box, token, countdown or "already reviewed" state; no disk selection. |
| D205-3 | What a profile does | **Preselects choices on the plan screen. Never authorizes (L8).** The owner sees each preselected choice and can change it. A profile cannot skip, shorten or pre-answer any screen. There is no "apply to all" and no unattended batch run. |
| D205-4 | Checks on every computer | **All of today's gates, unchanged, every time:** fresh discovery, the boot-USB exclusion (L3, L4), no target when boot identity is uncertain, the full review with the owner box, exact token, five-second countdown and separate **Erase now** (L6), rediscovery before every write (L7), and **Install now** where install exists (D11). |
| D205-5 | Validating a profile | **Untrusted input (N3).** It must parse under a strict schema with a version number. An unknown field, an unknown version, a bad checksum or a value outside the allowlist rejects the **whole** profile: the owner starts from a blank plan and is told why. A profile is never partly applied. |
| D205-6 | A choice that does not fit this computer | **Cleared and shown, never swapped.** If a method, mode or OS is not available here (for example firmware mode, Secure Boot or Windows 11 requirements, with no bypass, L12), that choice is left empty with a plain reason. Beamo never picks a substitute. |
| D205-7 | Where profiles live | **Only in the Beamo USB's reserved state area (Ref 185).** Never on a separate USB, because any other medium present during discovery could become an erase target. So profiles need the L3 amendment. |
| D205-8 | Reusing a cached OS image | **Only through the Ref 188 verified cache, re-verified on every computer.** The full hash is checked against the signed catalog before that computer's final authorization screen (N1). A mismatch, a missing file or a revoked catalog entry discards the cached copy and stops the install choice. A previous computer's check is never reused. |
| D205-9 | Asset tags | **Optional, typed per computer, never in the profile.** Short printable text. Written only to that computer's full report and the batch index on the report USB. Withheld from the sharing copy, like a serial. Never on the Beamo USB, never sent anywhere (D10, L14), never in a support token (L15). The screen asks the owner not to type personal data. |
| D205-10 | Batch report export | **One report per computer, plus an index file, on the separate report USB (D6).** Each file is read back (`REPORT_READBACK_FAILED` on mismatch). The index lists each computer's exact result. It never says "all erased" unless every listed computer passed verification. Nothing is uploaded. |
| D205-11 | Resume and mixed outcomes | **Per computer.** The Ref 193 journal may resume only non-destructive steps (L8). A failed, stopped or unverified computer is reported as such and never blocks or alters the next computer's gates. |
| D205-12 | Phase | **After Ref 200 (Phase 5).** Ref 205 is not in the Ref 184 phase table. It needs Refs 185, 188, 193 and 200 first. |

## 4. Reasoning

- **Profiles save typing, not decisions.** A refurbisher repeats the same
  plan many times. Saving that plan removes repeated setup. The decision
  to destroy data is about one computer and its disks, so it is made fresh
  each time. That is the row's goal and L8.
- **No identities.** A profile that names a disk or computer could match the
  wrong one on the next machine. Leaving identity out means every disk
  choice comes from fresh discovery, the only source the safety model
  trusts.
- **Whole-profile rejection.** Applying the valid half of a bad profile
  produces a plan nobody chose. Rejecting it all is the fail-closed choice,
  and N3 already says "on any doubt, discard back to Plan".
- **No silent substitutes.** "Clear and say why" keeps the owner in charge
  when hardware differs from the last computer.
- **State area, not a second USB.** A second writable USB during discovery
  would need new protection rules like N2. The boot USB's state area is
  already excluded from every target list. Using it adds no new protected
  medium, so it is the option with fewer moving parts.
- **Re-verify each time.** A cache is files on a writable area that can be
  changed between computers. A hash check per computer costs minutes and
  closes the tampering path. Trusting an earlier check would not.
- **Asset tags with serials, not with profiles.** A tag identifies a machine.
  It belongs to that machine's report and follows the same withholding
  rule as serials in the sharing copy.

## 5. Safety laws used

L3, L4, L6, L7, L8, L11, L12, L14, L15 and the proposed N1, N3, N4 and N5
of `three-mode-architecture.md` §4. This record **adds no law and amends
none**. Where it relies on a proposed law (L3 amendment, N1, N3), the
feature waits for Jack to approve that law.

## 6. Claims

No change to `docs/claims.md`. No "batch", "fleet", "unattended" or
"many computers at once" claim is allowed until the feature is built and
verified. Even then a claim may not suggest that erasing is automatic.

## 7. Tests (when built)

Each test fails if the rule it covers is removed.

- **Foreign profiles:** an unknown schema version, an unknown field, a
  wrong checksum, a value outside the allowlist, and a profile that tries to
  hold a serial, a path, a token or a password are each rejected whole.
- **Changed hardware:** the same profile on fake computers with a different
  disk count, firmware mode, Secure Boot state and missing OS requirement.
  The disk list always comes from discovery, and unfit choices are cleared
  with a reason.
- **Gates:** with a profile loaded, every gate still appears and still
  blocks: the owner box, the token, the countdown, **Erase now**, and the
  boot-USB exclusion.
- **Cache tampering:** a changed byte, a truncated file, a swapped file and
  a revoked catalog entry each discard the cache and block install before
  the final authorization screen.
- **Mixed outcomes:** a batch with verified, failed, stopped and unverified
  computers produces an index with each exact result, never a combined
  "all erased", and a read-back failure is reported.
- **Privacy:** the sharing copy withholds the asset tag; nothing is written
  to the Beamo USB outside its state area.
- **QEMU:** a profile case in `qemu-verify.sh` in the same PR (Ref 203 rule).
- **Parity:** Tk, GTK/Orca and the console show the same profile screens
  (L16).

## 8. Not done here

- No code. The row's own prompt stops at design while Ref 184 is not
  approved, and the parts that need no approval (an asset tag field or a
  multi-report index on today's single-erase report) would build a new
  feature ahead of its phase.
- No Notion edit.
- No hardware or physical-device work. Ref 116 and Ref 208 stay NOT
  TESTED / BLOCKED.

## 9. Prerequisites still missing

| Needed | Why | Owner |
|---|---|---|
| Ref 184 §4: the **L3 amendment** (Ref 185 state area) | Somewhere safe to keep profiles (D205-7) | Jack |
| Ref 184 §4: **N1** and **N3** | Re-verify before authorization; profiles as untrusted input | Jack |
| Ref 188 downloader and verified cache, with **D1** and **D188-1..6** | Cache reuse (D205-8) | Jack, then build |
| Ref 193 journal, with **D193-1..5** | Per-computer resume (D205-11) | Jack, then build |
| Ref 200 journey report (Phase 5) | The per-computer report that the batch index lists | Build after Phases 2-4 |

When these exist, build D205-1..12 with the §7 tests, in one PR with its
QEMU case.
