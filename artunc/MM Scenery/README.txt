Marina Madness native scenery ownership
=======================================

The original attraction is table index4 (offset E0), using loc888AC8 /
loc888AF6 and the ship script sub888BA8. All five stages and all four times
use their original native palettes, camera bounds, ship scripts, palette
program and animated pixel data. The Mega Drive background uses the original
full-plane horizontal scrolling mode (VDP8B00), with one four-byte scroll pair.
Foreground camera coordinates remain world coordinates; room travel changes
only the original manual background targets.

Resident animation art occupies 5952bytes: FF9000..FF9BFF (3072) and
FFB000..FFBB3F (2880). Marina Madness does not load a native16x16block RAM
buffer; compiled tile rows and collision-index tables serve those functions.
The original ROM-DMA transfer stub occupies FF9C00..FF9C7F, copied at level
entry. Placement bits FF9F00..FF9F1F are preserved. MM motion uses FF9F20..4F;
private scenery state uses FFFFFFA0..BF, and the ready flag is FFFFFF9F.
The atlas is loaded only during transitions, before the ready flag permits
animation. Normal animated uploads read resident RAM, never cartridge pixels.
The six animation pose/hold pairs occupy FFF7B0..BB. Palette program clocks
reuse FFF650..7F exclusively while this zone is active. Native DMA staging
FFC700..C7FF remains owned by the shared row streamer.

Mutable source tiles928..961,965,968..980 have48 private runtime slots1..48.
Runtime tile0 is transparent; static shared art begins49 and cannot alias an
animated slot. The source contains25 animation poses (fivegroups in act1,
six in acts2..5). Local source data and first poses remain editable and are
consumed by normal builds without rereading the reference disassembly.

The normal stage palette controller is the source Obj3_0004 subtype8, selected
by attraction4*2 in loc_8AAE78. Its loc_8B1302 handler uses off_9B9D22:
CRAM3 ping-pongs and CRAM29/30/31 cycle tube lighting. Four independent
three-byte clocks use F650..F65B. Stage flagD bit3 pauses these clocks; room
bit4 does not delete the normal stage controller.

The source global Obj3_0058 state4C transition creates subtype14 at
loc_8ACDEA (not MM234 room movement). This temporary
controller uses off_9B92D2 (CRAM17,444 for5ticks/888 for2ticks), with a separate
clock at F65C..F65E. MM_StartTransferPalette resets this clock and activates
its isolated transition effect. That global transition is outside the current
MM level paths; no MM234 or level-placement hook starts it. Stage flagD bit3
pauses it; bit4 deletes only
this temporary controller. It is not the ordinary level palette cycle.

The32X gradient/backdrop and original object palettes are owned by the32X
Marina bank, documented separately by its renderer. Native scenery does not
replace or recolor those RGB555 assets.

Checkpoint storage uses the original saved BG coordinates FE44/46, script
positions FE48/4C, timer/index FE50/52, room mask FE55, time FE56 and saved
ship positions FFFFFFC4/C6. Retry restores time before selecting graphics,
preserves the saved background during early deformation, then restores ship
and room state after all layout/atlas RAM writes. Completed-room copies are
replayed before gameplay resumes.

Music89 is Seascape. Five independent FM channels and the original PSG parts
use the S3K driver; the doubled/detuned FM6 lead is omitted to reserve DAC.
The converted composite percussion retains both complete3456tick loops and
uses Sonic1/2 DAC samples. Music/invincibility/shoes/one-up restore paths use
this stage's original song. No additional driver RAM or envelopes are needed.

Verification tools: test_mm_scenery.py, test_mm_music.py and
test_mm_checkpoint_scenery.py. Scenery checks compare original ship movement,
background targets/bounds, exact palette clocks, all25 animated poses,
resident bytes and hardware scroll words, with pending room redraws active.
Performance and source object/32X scene checks are recorded separately.

MM-only native row/column streaming coalesces chunk stripes in the same
FFC700..C7FF staging buffer. The shared staged-strip DMA leaf uses invariant
source high registers E3/7F and a zero length high register for this256-byte
window. It preserves its input length, destination, source and total count,
removing per-run register saves. Full nativeVRAM oracle checks cover both
planes, all five acts, all legal strip lengths and both wrap directions.

Empty native SAT optimization
============================
During Marina Madness gameplay, scenery state byteFFFF:FFBD caches that the
empty native sprite-table terminator has already been uploaded. It is unused
by the MM scenery records (the last animation frame occupies FFA0+1A/1B).
MM_LoadAnimationAtlas clears all32scenery bytes during every entry/retry.
Any nonempty native sprite submission, or MM loading/title mode, invalidates
the flag and follows the original upload. The first subsequent empty table
still uploads its original eight bytes. Other zones never access this alias.
Skipping an unchanged empty table does not request/release the Z80 bus; the
outer VBlank bus window remains owned exactly as before.

ActualVDP proof covers18transitions including counts0,1,2,5,80, native
hide/reappear, loading invalidation and the first gameplay empty clear. Every
active SAT byte matches the original payload; BUSACK ownership is unchanged
with either held or released entry bus state.

On immutable16strict fixtures the prototype improved act1Day594→595native /
presented andact2Morning597→598native,594→596presented. Full-speed completion
still depends on the combined engine/renderer checks; thresholds are intact.

PAL active-level VBlank scheduling
=================================
Marina Madness uses full-plane native scrolling (VDP8B00) and disables H-int
(VDP8004). Its active PAL gameplay bypasses the original $700-iteration DBF
alignment delay, which consumed roughly17934native cycles inside the longer
PAL vertical blank. Loading/title modes and every other level retain that
original delay. NTSC takes the original PAL-bit branch, without executing any
new comparison or branch. No renderer packet, native update, music tick,
controller sample or source animation clock is skipped or duplicated.

Immutable26 in-memory proof, MM1Day both orders,600PALframes:600native,
600presented,hold0,first64=64,32rings and600visible actor packets. Actual
ReadJoypads/UpdateMusic hooks also confirm600samples/calls in600frames and
same-frame right-button held/press edges. Exactall20 native scenery, all25
animation poses, original palettes/RGB555pixels, two complete Seascape DAC
loops and actual checkpoint retry proofs pass. VRAM transfers happen earlier
inside PAL blanking; native palette/Hscroll and every checked pixel remain
identical. The 50Hz update rate is retained. This does not change NTSC timing.

Sorted MM placement activation
==============================
MM keeps its original64px scan frontier and all source point/lifetime tests.
Only the search through the sorted six-byte placement list changes. Two
unsigned lower_bound searches select the existing768px X interval; Y480px,
active identity, remembered-state and type-specific point filters are intact.
Duplicate X entries keep their original source order. The normal builder
checks sorted order, the six-byte sentinel and the255-entry cap.

F77A..F77B (OPL buffer+A) stores the count initialized once per MM entry. Other
zones do not use this field. Outside loaded flags are cleared with aligned
AND.L7F7F7F7F plus byte edges, preserving every lower state bit. Prefix clears
happen before inside processing, suffix clears only after successful inside
allocations. Word-wrapped intervals process the low range, clear the middle,
then process the high range. Failure stops at the identical original entry
and never clears any later flags.

Within a selected range, the free-slot cursor only moves upward. This pass
allocates records but executes no object callbacks, and VBlank performs no
object allocation/deletion. It reuses the original OPL_FillItem body. An ID0
record leaves the same slot free for the next allocation, exactly as before.
No new global memory or sprite assets are allocated.

Native equivalence:2048cases across all20real lists plus synthetic0..255
entry lists, duplicate/high-X points, wrapped intervals, loaded/active flags,
fragmented/full allocation pools and ID0 reuse. Every byte in all96object
records and all258valid placement/header bytes plus62following canaries is
compared. FD40..FDFF is native return-stack space, not valid placement state;
its popped return addresses are not gameplay fields. Source bounds and retry
flags match. Native frontier/lifetime tests pass NTSC/PAL unchanged.

Immutable27strict act1Day:594→596native/presented withhold2 remaining. This is
an optimization proof, not a completed full-speed timing attestation.
