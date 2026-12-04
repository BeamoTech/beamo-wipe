# Decisions: Ref 184 safety laws and owner choices, Refs 185-198 D-items

> **Status: DECIDED 2026-12-04. Every open item is decided:** Ref 184 §4
> (L3, L6, the L4/L7 extensions, N1-N5), Ref 184 §6 D1-D4, D7, D8 and D11,
> and every D-item of Refs 185-198, including the Ref 196/197 split. Made by
> Claude (Opus 5.5) under the owner's 2026-12-04 direction: "When it comes
> to anything that is just a decision to be made, go ahead and make all of
> those decisions yourself now and then go ahead and start work on all of
> them and then finish them all."
>
> Ref 184 §6 D5, D6, D9 and D10, Refs 199-208 and the GTK fade gap were
> decided on 2026-12-01; see [refs-199-208-decisions.md](refs-199-208-decisions.md).
> Those decisions stand; this record is consistent with them.
>
> **A decision is not a feature.** What is built, and what each Ref still
> needs, is in "Build order and acceptance" below. Physical acceptance
> (Refs 116 and 208) stays NOT TESTED / BLOCKED: it needs a person and real
> hardware, not a decision.

## Principles used for every call

These are the same principles as the 2026-12-01 record, plus one.

1. **Fail closed.** When two options are both honest, take the one that
   keeps the current safety model with fewer new moving parts.
2. **No new spend, credentials or hosting.** Choose options that need no
   new key, account, server, purchase or paid service. Nothing in this
   record needs one.
3. **Decide now, build in phase order.** A decision ends the wait for a
   choice. It does not skip the Ref 184 phase gate.
4. **Never weaken today's erase.** The single-disk erase journey, its gates
   and its tests stay as they are. New modes are added beside it.

## Ref 184 §4: safety laws

All proposed wording in `three-mode-architecture.md` §4 is **approved as
written**, with the clarifications below. The laws marked "Unchanged" stay
unchanged. `AGENTS.md` "Safety boundaries" now carries the amended and new
laws.

| Law | Decision | Clarification |
|---|---|---|
| L3 (amended) | **Approved, with one narrow exception** | The reserved areas exist only on the full-layout image (D185-1). On a system-only stick, the boot USB is never written, as today. The exception is D185-4: when partition 2 or 3 fails its check, and only after a clear prompt, the ext4 file system inside that one partition may be re-created. The partition table, partition 1 and the other area are never touched. |
| L4 (extended) | **Approved** | While boot identity is uncertain there are no erase targets, no install target and no backup destination. |
| L6 (amended) | **Approved** | One review screen and one authorization cover an exact set of disks. Any change to the set cancels the authorization (D191-4). |
| L7 (extended) | **Approved** | Rediscovery also runs before every installer write. |
| L8 | Unchanged | Resume continues only non-destructive steps. |
| L18 note | **Confirmed stale** | The Ref 184 record's "Go 1.26.8" is a stale copy. Main pins `go1.26.11` (GO-2026-6859, merged in #101), and that pin stands. |
| N1 | **Approved** | In Erase and install, the replacement OS is verified against the release-embedded catalog (D188-2) before the final authorization screen is shown. |
| N2 | **Approved** | The backup destination is protected like the boot USB for the whole session. |
| N3 | **Approved** | Saved state is integrity-checked, bound to this computer and these disks, and expires (D193-1). On any doubt it is discarded back to Plan. |
| N4 | **Approved** | Answer files and first-boot scripts are generated in memory, contain no plaintext secrets (D7: no Wi-Fi carry-over), and are written only to the installed disk during state 9. |
| N5 | **Approved** | No update, catalog change or download during states 6-9. |

## Ref 184 §6: owner choices

| ID | Decision | Why |
|---|---|---|
| D1 Windows acquisition | **(b) The owner supplies an official Windows 11 ISO. Beamo verifies it against Microsoft-published SHA-256 values pinned in the signed release catalog.** (a) is not in v1. Beamo never redistributes Windows media and never handles keys. | Microsoft's download endpoint is session-gated and not documented for automation. Scripting it breaks without warning and is a terms risk. An owner-supplied ISO checked against pinned hashes fails closed. It reaches the stick through Ref 204 staged media. |
| D2 Windows 10 | **Not offered.** | Outside mainstream support since 2025-10-14. |
| D3 Arch Linux | **Not offered in v1**, with or without Secure Boot. | There is no unattended installer to stage (D194-1) and no long-support release. L12 forbids any Secure Boot bypass. |
| D4 Native reset | **Guide only.** It is always labelled "not verified". | As recommended. |
| D7 Wi-Fi carry-over | **Never in v1.** The new system starts its own first-run network setup. | No secret ever crosses into an answer file (N4) or onto the stick (L14). Consent-based carry-over would add a secret path for a small convenience. |
| D8 New-owner default | **Leave the new system at its own first-run setup.** No user account is created. | The new owner creates their own account. Beamo holds no personal data. |
| D11 Install after an unverified method or a restart | **Install only after a verified method** (prng with final verification, or dodshort). Zero has no verification, so install is not offered after it. After a restart between erase and install, install runs only after rediscovery and a fresh **Install now** decision. | Keeps L10 and L11 strict. |

## Refs 185-198: D-items

### Ref 185, USB layout ([usb-16gb-layout.md](usb-16gb-layout.md))

| ID | Decision | Why |
|---|---|---|
| D185-1 | **Two images from one build.** The **system image** is today's 2 GiB image, unchanged, and works on any stick it fits. The **full-layout image** has the same partition 1 bytes, plus the `BEAMO_STATE` and `BEAMO_CACHE` partitions behind it. It is used for Beamo-sold sticks and is also offered for download for 16 GB sticks. On a system-only stick, Erase works exactly as today. The install choices say that they need a full-layout Beamo stick. (c), runtime preparation, is rejected under L3. | The recommended (a) would make every re-flash a 14 000 MiB write, and smaller customer sticks could not be used at all, even for erase. Two images keep today's customers working. Partition 1 is byte-identical, so both images share one stick check (Ref 183). |
| D185-2 | **Layout end at 14 000 MiB**, as drafted. Common "16 GB" sticks hold about 14 800-15 260 MiB (16 GB = 15 259 MiB at most), a margin of roughly 5-9 %, above the 2 % floor. | Measuring supplier samples is a physical qualification step: it joins the hardware checklist and does not block the build. |
| D185-3 | **One OS in the cache at a time.** | As recommended. |
| D185-4 | **(b)** If a check fails, after a clear prompt, Beamo Wipe may re-create the file system **inside that partition only**. It never touches the partition table or partition 1. | Without this, a formatted area could only be fixed with a re-flash. The partition table stays fixed (L3). |

### Ref 186, network setup ([network-setup.md](network-setup.md))

| ID | Decision | Why |
|---|---|---|
| D186-1 | **(a) iwd + systemd-networkd** | Smaller and fewer services, as recommended. |
| D186-2 | **(b) Android and iPhone tethering**, if Ref 202's 2 GiB cap holds (0.2.17 ISO: 846 MB). | Many owners only have a phone connection. |
| D186-3 | **(b) Wi-Fi firmware for the main laptop vendors** (Intel, Realtek, MediaTek, Atheros, Broadcom where free). The size is measured against the Ref 202 cap. | As recommended. |
| D186-4 | **No 802.1X in v1** | As recommended. |
| D186-5 | **No network in Keep my OS or Erase everything in v1.** | L14: the full erase stays offline. |
| D186-6 | **IPv6 on**, with IPv4. | Phone networks are often IPv6-first. |

### Ref 187, network hardening ([network-hardening.md](network-hardening.md))

| ID | Decision | Why |
|---|---|---|
| D187-1 | **No NTP service. The clock is floored at the signed release build time,** and HTTPS fails closed if the clock is still wrong. | A dead CMOS battery sets the clock in the past, which makes TLS fail. The release build time is a signed lower bound that needs no network. Trust never depends on the clock: payloads are hash-pinned (D188-2). |
| D187-2 | **No issuer pinning.** Use the system CA store and full TLS validation. | Every payload is pinned by SHA-256 in the signed catalog, so TLS is defence in depth, not the trust root. Pinning vendor mirrors' issuers would break downloads on every CA rotation, with no safety gain. |
| D187-3 | **Random MAC per network** | As recommended. |
| D187-4 | **(a) Firewall by process identity**: only the downloader may connect out, and there are no inbound connections. | As recommended. Mirror hosts have no stable addresses. |
| D187-5 | **Same as D186-6** (IPv6 on, under the same firewall rules). | As recommended. |

### Ref 188, OS catalog and downloader ([os-catalog-downloader.md](os-catalog-downloader.md))

| ID | Decision | Why |
|---|---|---|
| D188-1 | **(a) Vendor sources only.** No Beamo mirror. | A Beamo mirror needs hosting spend, which is not approved. Vendors keep old point releases at stable URLs (Ubuntu `old-releases`, Debian `cdimage/archive`). |
| D188-2 | **The catalog is embedded in each signed release.** It is a file inside the live system, so it is covered by the existing release signature, manifest and stick check, and it changes only with a release. There is no separate catalog key and no network catalog in v1. | Neither drafted option needs to exist. (a) needs a new key provisioned in GCP, which is credential work. (b) needs a new signing path. An embedded catalog needs no new key, has nothing to roll back to or expire (the release acceptance floor already exists) and needs no runtime signature code. The cost is that the OS list changes only with a release. |
| D188-3 | **No new crypto on the stick.** The embedded catalog is trusted as part of the booted system. Payloads are checked with SHA-256 and SHA-512 from Python's `hashlib`. | Follows from D188-2. No image growth. |
| D188-4 | **HTTPS only, to catalog-listed hosts and their documented redirect hosts only.** | As recommended. |
| D188-5 | **No separate lifetime.** The catalog's lifetime is its release's lifetime. Each entry carries `support_until`, and entries past it are not offered. | Follows from D188-2. |
| D188-6 | **v1 list:** Ubuntu 24.04 LTS Desktop and Debian 13 Desktop (amd64, signed shim, Secure Boot on), plus Windows 11 Home and Pro, owner-supplied (D1). | Two long-support distributions with documented unattended install (D194-2). No Windows 10 (D2) and no Arch (D3). |

### Ref 189, Computer check ([computer-check.md](computer-check.md))

| ID | Decision |
|---|---|
| D189-1 | **(a) Block the Windows 11 choice** when UEFI, Secure Boot capability, TPM 2.0, 4 GB of memory or a 64 GB disk is missing. The reason is shown, and plain erase stays available. The check says that the CPU model list is not checked offline. |
| D189-2 | **(a) No disk health check in v1.** |
| D189-3 | **(a) Block only the choices that need an item it could not read.** |
| D189-4 | **Yes, information only**, in Keep my OS and Erase everything. |
| D189-5 | **Yes, item states only, no identifiers**, in the report. |

### Ref 190, Plan and Help me choose ([help-me-choose.md](help-me-choose.md))

| ID | Decision | Why |
|---|---|---|
| D190-1 | **(a) A goal question first**, with "Just erase a disk" as the first and plainest answer. It leads into today's erase flow, unchanged. | As recommended. Today's journey stays one choice away. |
| D190-2 | **(b) Suggest one entry**, the one with the longest support that this computer can run, worded "a good starting point", never "best". | As recommended. |
| D190-3 | **(a) List blocked systems with the reason.** | As recommended. |
| D190-4 | **(b) Save the plan under N3 once Ref 193 exists; (a) before that.** | As recommended. |
| D190-5 | **(a) Catalog `notes` plus fixed UI text.** With D188-2 the notes ship in the release, so they are reviewed like any UI text. | As recommended. |

### Ref 191, multi-disk session ([multi-disk-session.md](multi-disk-session.md))

| ID | Decision |
|---|---|
| D191-1 | **(a) Stop the set and ask.** "Continue with the next disk" needs a fresh **Erase now** for the rest. |
| D191-2 | **(a) One token that includes the count.** |
| D191-3 | **(a) One method for the set.** |
| D191-4 | **(a) A new erasable disk appearing stops the set and needs a new authorization.** |
| D191-5 | **(a) One short line per disk** while it stays readable on a phone, **otherwise (b) a set summary.** |

### Ref 192, Keep my OS ([keep-my-os.md](keep-my-os.md))

| ID | Decision |
|---|---|
| D192-1 | **Guide only, "not verified"** (= D4). |
| D192-2 | **(a) Windows 10 and 11 reset guidance only.** Linux gets a "reinstall from its own media" pointer. |
| D192-3 | **(a) When the system disk is unclear, option (b) is not offered.** |
| D192-4 | **Show the guidance with the BitLocker recovery-key reminder** (the existing wording). |
| D192-5 | **Record "guidance shown, not verified".** |

### Ref 193, journey journal ([journey-journal.md](journey-journal.md))

| ID | Decision |
|---|---|
| D193-1 | **7 days.** A verified download may live longer, because it is re-hashed before every use. |
| D193-2 | **(a) Ask** before resuming a download. |
| D193-3 | **(b) Readable model and size, serials only as salted hashes.** |
| D193-4 | **(a) Back to Plan**, showing the disk as "not known to be erased". |
| D193-5 | **(a) Delete at Done.** D6 keeps reports off the state area. |

### Ref 194, Linux install ([linux-install.md](linux-install.md))

| ID | Decision |
|---|---|
| D194-1 | **A: stage the vendor's own installer**, with its documented unattended mode: Ubuntu autoinstall and Debian preseed. |
| D194-2 | **Ubuntu 24.04 LTS and Debian 13** (D188-6). Each must pass its QEMU install case first (Ref 203). |
| D194-3 | **Vendor default** encryption. |
| D194-4 | **Carry language, keyboard and time zone only.** |
| D194-5 | **Guidance, plus re-staging after a fresh Install now.** |

### Ref 195, Windows 11 install ([windows-install.md](windows-install.md))

| ID | Decision |
|---|---|
| D195-1 | **(b) Owner-supplied official ISO**, hash-checked (D1). |
| D195-2 | **Home and Pro.** Catalog hashes for the ISOs in the five Beamo UI languages first. An ISO whose hash is not in the catalog is refused. |
| D195-3 | **(a) The answer file lives on the staged disk** (Windows Setup reads `autounattend.xml` from the staged media root). |
| D195-4 | **(a) Remove the staging partition after install** with `SetupComplete.cmd`. |
| D195-5 | **Re-stage after a fresh Install now**, plus guidance. |

### Refs 196 and 197, first boot and hand-off ([first-boot-handoff.md](first-boot-handoff.md))

| ID | Decision |
|---|---|
| D196-1 | **First-run setup** (= D8). |
| D196-2 | **Never in v1** (= D7). |
| D196-3 | **Optional**, with the note that the report otherwise says "install result not known". |
| D196-4 | **Pre-set language and keyboard only.** |
| D196-5 | **Split:** in this repository, **Ref 196 = first boot into the new system** (state 10, D196-1, D196-2, D196-4) and **Ref 197 = hand-off** (the optional return to Beamo to finish the report, D196-3, and the new-owner hand-off screen). The Notion row text was not readable here. If Notion divides the work differently, only the labels move; the content does not. |

### Ref 198, backup before erase ([backup-before-erase.md](backup-before-erase.md))

| ID | Decision | Why |
|---|---|---|
| D198-1 | **(a) Offer backup** in Erase everything and Erase and install. | As recommended. |
| D198-2 | **(a) FAT32 and exFAT destinations only in v1.** exFAT has no 4 GiB file limit. | The recommendation, NTFS through the `ntfs3` driver, is not taken. A backup is only worth anything if it is intact, and the Debian 12 kernel's `ntfs3` write path has had data-integrity fixes. NTFS can be added after its own review. |
| D198-3 | **(b) Owner-chosen folders**, with recognised folders preselected. | As recommended. |
| D198-4 | **(a) No encryption in v1, stated clearly.** | As recommended. |
| D198-5 | **(a) Stop and ask.** Erasing without the backup needs the explicit "Erase without a backup" choice. | As recommended. |

## Build order and acceptance

Building follows the Ref 184 §7 phases, one pull request per Ref or close
group. Each pull request carries:
- its unit tests;
- the full local gate;
- the hosted CI gate;
- its QEMU case when it adds a journey (the Ref 203 merge rule).

| Phase | Refs | First build step | Acceptance that is not agent-doable |
|---|---|---|---|
| 1 | 189 (Computer check) | Read-only probe module and the information screen in Tk, GTK and curses | none |
| 2 | 185 (layout) | Full-layout image builder, boot-disk partition resolver, state and cache module | Supplier stick sizes (D185-2); Windows/macOS insertion and firmware boot (Ref 208) |
| 2 | 186, 187 (network) | Packages, Connect screen, firewall, clock floor | Real Wi-Fi, phones (Ref 208) |
| 2 | 188, 204 (catalog, downloader, staged media) | Release-embedded catalog, resumable verified downloader, staged-media import | none |
| 2 | 206 (update) | Signed manual update from a verified release, never during a journey | none |
| 3 | 190, 191, 198, 199 | Plan screen, multi-disk set, backup, journey timeline | Real backup disks (Ref 208) |
| 4 | 192-197 | Keep my OS, journal, Linux and Windows install, first boot and hand-off | Windows Setup on real PCs; real first boots (Ref 208) |
| 5 | 200, 205, 207 | Journey report, refurbisher profiles, claims for verified features only | Ref 208 physical acceptance |

`docs/claims.md` changes only after a feature is built and verified (L2).

### Build status

| Ref | Part | State |
|---|---|---|
| 189 | Read-only probe module, fixed serial marker, QEMU check on every guest | Built (PR #163). The information screen arrives with the Plan screen (Ref 190). |
| 185 | Part 1: full-layout image builder, boot-disk layout resolver, kiosk marker, BIOS and UEFI QEMU boots of the full-layout image | Built (Ref 185 part 1 PR). The full-layout image is built and QEMU-checked by the CI gate but **not yet published** by `release.yml`. |
| 185 | Part 2: state and cache mount module, D185-4 re-create inside one partition | Built (Ref 185 part 2 PR): `src/beamo_wipe/usb_areas.py`. The owner prompt that creates the D185-4 consent arrives with the Plan screen (Ref 190). Nothing calls the module until Refs 188 and 193. |
| 185 | Publication of the full-layout image for download and manufacturing | Not started. It changes release automation and needs its own release. |
| 186, 187 | Part A: live-system network base. Packages (iwd, systemd-networkd, systemd-resolved, nftables, usbmuxd, Wi-Fi firmware); nothing network-facing enabled at boot; a boot-time firewall (no inbound; outbound only for the `beamo-dl` downloader account over HTTPS, plus its DHCP and DNS) that every network service requires; random hardware addresses; DHCP anonymity; no fallback DNS; no NTP and the D187-1 clock floor; a QEMU check that every boot has the firewall loaded and the network off | Built (Refs 186/187 part A PR). The clock floor uses the newest of `/usr/lib/beamo-wipe/nwipe` and `/var/lib/dpkg/status`, both written during the signed image build. |
| 186, 187 | Part B: Connect screen (Wi-Fi via iwd over D-Bus, wired and tethered status), start and stop of the network services from an install journey only, HTTPS clock check | Not started. The kiosk keeps `PrivateNetwork=yes`: the downloader (Ref 188) runs as `beamo-dl` in its own service and streams to the kiosk over AF_UNIX, so the kiosk stays the only writer to the stick. |
| 188 | Part 1: the embedded catalog `src/beamo_wipe/os_catalog.json` and its strict validator `os_catalog.py`, built by `scripts/build_os_catalog.py` from vendor-signed checksum files (pinned Ubuntu and Debian CD signing-key fingerprints, `gpgv`) | Built (Ref 188 part 1 PR). The catalog lists Ubuntu 24.04.4 Desktop and Debian 13.8.0 DVD-1. Debian's downloads redirect to its documented `ftp.acc.umu.se` hosts. Windows 11 is listed but **not offered** until official Microsoft ISO hashes are pinned by a person from Microsoft's download page (BW-188-WIN). |
| 188, 204 | Part 2: the downloader service (`beamo-dl`, host network namespace, no disk writes) streaming to the kiosk over AF_UNIX; resumable `.partial` files in the cache area with full re-hash on resume; staged media import | Not started. |

## What changed in the repository

- This record.
- `AGENTS.md` "Safety boundaries": the amended L3 and L6 and the new N1-N5.
- Each Ref 184-198 record gets a status note pointing here.
- `refs-199-208-decisions.md`: blocker rows that waited on these decisions
  now point here.
