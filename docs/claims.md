# Amazon / pack copy (allowed language only)

Use this file as listing copy. Do not add claims that are not written here.

## Allowed title shape

Beamo Wipe — Bootable nwipe Drive Eraser USB for x64 PCs (UEFI & Legacy), Dual USB-A/C — Not for Apple Silicon

## Allowed bullets

- Guided screens on top of nwipe (open source). You pay for the flashed stick and the guide, not a secret algorithm.
- For x64 PCs that can boot from USB. You will use the PC’s boot menu (F12 / Esc / F9). Not Apple Silicon. Not Chromebooks.
- Choose the disk by size and serial. The Beamo USB cannot be selected.
- HDD overwrite via nwipe. SSD results depend on the drive’s controller. Not a formal erasure certificate.
- No subscription. Reusable. No account.
- Source and license on GitHub and on the USB.

## Forbidden bullets

Do not write any of these:

- plug and play
- no technical skills
- any laptop / any computer / any Mac
- military certified / DoD certified / NSA / NIST compliant (as a badge)
- works on Mac (unless you only say Intel best-effort and Apple Silicon no)
- impossible to recover
- we invented this wipe technology
- Blancco replacement
- any comparison with a named competitor's product, certificate, or trademark

## Honesty lines you may add

- This uses nwipe (open source). GPL-3.0-or-later for the wrapper; nwipe is GPL-2.0.
- There is no warranty.
- If the USB does not appear, try another port on the PC itself or the Windows
  "Use a device" restart. Some PCs list USB only after USB boot is allowed in
  firmware settings; if you will use that Windows again, find its BitLocker
  recovery key before changing firmware.
- After the erase, the result screen shows a code you can photograph with a
  phone camera for a short summary: the result as the screen states it, the
  disk and its serial number, the method and the time. It is a summary, not a
  certificate, and needs no second USB, app or internet.
- A full wipe report is optional. Saving one needs a second, separate USB stick
  formatted FAT32 or exFAT, which is not included. Many sticks over 32 GB come
  formatted as exFAT. NTFS, FAT12 and FAT16 sticks are refused. Beamo Wipe does
  not format the report stick. Plug it in only when the result screen asks.
- On SSD and NVMe drives, Beamo Wipe overwrites the storage the drive exposes.
  It does not send the drive's built-in sanitize or secure-erase command.
- Secure Boot: this USB uses Debian's signed boot files. Whether a PC accepts
  them depends on its firmware trust settings and revocation updates. We do
  not ship circumvention tools. Older sticks may differ; read START-HERE.html
  on the USB you are holding.
- Windows may warn that **Start Beamo Wipe.exe** has an unknown publisher,
  because it is not code-signed. You do not need it: the PC's boot menu
  starts the USB without it.
- Overwrite is not a formal certificate. On an SSD the drive's controller decides
  what remains — see `docs/storage-and-controller-limits.md` for wear-leveling,
  hidden areas, encryption, RAID, and when to use the vendor's secure-erase
  tool or physical destruction instead.
