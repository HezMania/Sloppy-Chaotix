# Floating giant-ring rewards

Only Chaotix's floating bonus entrances (source object kind $30) become Sonic 1
special-stage rings. Source goal objects remain signposts, with the existing
stage progression. The conversion covers 268 placements across the five stages
and four times of day of Botanic Base, Speed Slider, Amazing Arena, Marina
Madness and Techno Tower (100 layouts). Existing locally moved placements are
preserved. Isolated Island's opening and World Entrance use separate object
lists and have no corresponding floating bonus entrances.

Object $7A, `GiantReward`, always spawns regardless of emeralds or ring count.
Either active player can collect it. It awards 50 rings through the normal
ring/life counter logic, plays the giant-ring sound and remembers collection
for that placement. It does not set a checkpoint or request a stage change.

## Artwork and ownership

`tools/import_giant_ring.py` explicitly imports the original Sonic 1 art and
mappings into `artunc/Objects32X/Giant Ring`. Normal builds use those local
files. All four original 64x64 turning shapes, including their native mapping
components, are retained. Colors use the nearest existing common ring palette
entries; no additional CLUT slots are reserved. SonLVL uses the same art and
palette. The native Mega Drive fallback uses existing ordinary-ring tiles.

All gameplay source images live in SDRAM. There are no per-frame cartridge
reads for this object. The common atlas's first 6,656 bytes retain the existing
ordinary-ring and monitor layout, including the underwater translated bank.
Other common images use lossless RLE. Shield images own a separate 2,304-byte
resident decode buffer and tagged source key; other common images use the
stage's decoded-pose cache. Legacy Tower and GHZ use their own separate
2,304-byte common-image buffer. This prevents shield/common-image aliasing.

Botanic Base retains its original 70,720-byte resident allocation: a 39,184-byte
compressed prefix, 25,392-byte decoded-pose cache and the existing 6,144-byte
actor rotation workspace. Strided/scaled parents and the collapsing-platform
views retain their original raw pixels and offsets into their owning parent.
No native terrain-mask or actor-rotation memory is borrowed.

For MM2 water, compressed common images cache distinct dry/submerged-row
variants. Source-key tags encode the first wet row and vertical flip. The
resident wet map is applied only when decoding a new variant. Shield keys are
also invalidated when the underwater palette plan changes. Those common colors
are wet-map fixed points, so overlapping remaining compositor work cannot tint
them twice. Native MM object rendering is otherwise unchanged.

The conservative oscillator-dependency audit recognizes $7A's reviewed
`GiantReward` handler. It reaches no oscillator consumers; unknown IDs, changed
bindings and real platform consumers still restore the original updater.


## Validation

Use immutable ENGINE_TEST_ROM, ENGINE_TEST_LISTING and ENGINE_TEST_SH2_LISTING
paths. `test_giant_placements.py` checks every converted layout and the compiled
object dispatch. `test_giant_release.py` checks 168 reward cases per region,
original source pixels in seven banks, and paired-character busy scenes with a
32-ring burst, shield and explosion in all five zones, plus MM2. It also runs
the full Botanic Base original-art checks. `test_water_object_pixels.py` now
includes every giant-ring frame and both flips across the waterline.

Run the unchanged shared player/object/HUD/slope/ring-loss suite, full water
suite, reversible water suite and Knuckles-and-Tails release suite. Strict
limits remain >=598 gameplay updates and >=598 presented frames per 600 video
frames, with maximum renderer hold <=1. Native on-screen flags may be sampled
between their clear and callback; artwork is separately pixel-verified.

An exploratory stress setup artificially placed an additional giant ring deep
under MM2's waterline while spawning a shield, explosion and 32 lost rings
simultaneously. That overload missed presentation limits, including when the
giant ring was removed. It is not the placement workload certified here: MM2's
actual giant-ring locations are Y=$170 and $570, above its Y=$72E waterline.
The existing underwater gameplay stress checks remain required and unchanged.

The verified release records its exact ROM and report hashes in
`32x/generated/giant-ring-release-verification.json`. Results: 100 compiled
layout variants, 98 native-loader spawn checks, 336 NTSC/PAL reward cases,
179,592 original opaque pixels, 36 paired busy cases, 31 shared regressions,
216 water checks, 48 reversible water cases, 73 Knuckles-and-Tails checks,
168 native-build reward cases, and 15 conservative dependency fallback checks.
The verified SH2 payload is 257,168 bytes of the 258,048-byte allocation.
