# Beamo Wipe 0.2.17

This release makes one safety fix in the GTK (screen reader) view. Opening
Help & settings over the last-chance review pauses its five-second countdown.
Before this release, the countdown restarted when the menu began to fade out,
while it still covered part of the review. It also failed to pause again if
the menu was reopened during that fade. The pause now ends only when the menu
is fully hidden, so the fresh five-second countdown always runs on a fully
visible review. Erase now may stay unavailable a fraction of a second longer.
The console and Tk views already behaved this way.

The Windows program on the USB, `Start Beamo Wipe.exe`, remains unsigned, as
in earlier releases. Windows may warn that its publisher is unknown. The PC's
boot menu starts the USB without it. Authenticode signing is optional and
never holds a release (see
[code signing](https://github.com/BeamoTech/beamo-wipe/blob/v0.2.17/docs/code-signing.md)).
The release's own signatures are unchanged: the signed manifest, download
inventory and offline stick check.

Notion Refs 199-208 are decided and recorded in
[the decision record](https://github.com/BeamoTech/beamo-wipe/blob/v0.2.17/docs/decisions/refs-199-208-decisions.md).
They cover the journey timeline, report storage, no telemetry, the SSD
firmware erase choice, the image size budget, the QEMU harness approach,
offline media, a refurbisher workflow for many computers (saved plans that
never authorize an erase), self-update, the claims review and physical
acceptance. These are decisions, not features. The three-mode design (download, install and
Keep my OS) is still neither built nor enabled in this image. Physical
acceptance is still not tested.

The engine remains pinned to nwipe 0.42. The ownership checkbox, exact
confirmation token, five-second review and separate Erase now action remain
required. Hardware support and product claims remain those in
[claims](https://github.com/BeamoTech/beamo-wipe/blob/v0.2.17/docs/claims.md) and the
[compatibility matrix](https://github.com/BeamoTech/beamo-wipe/blob/v0.2.17/docs/compatibility-matrix.md).

Release qualification requires the exact-source Blacksmith Linux, ISO,
isolated KVM/QEMU and native Windows gates. The signed manifest and download
inventory identify the actual published source, artifacts and measured checks.
These checks do not establish physical-machine compatibility or physical USB
reconnect/readback. The designated signed v0.2.11 rollback target and its
recorded identity are unchanged. Existing published releases are not replaced.
