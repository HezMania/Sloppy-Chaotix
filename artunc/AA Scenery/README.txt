Amazing Arena native scenery and music
=====================================

source.json is the editable, extracted original Chaotix data for all five levels
and four times. Normal builds compile these local assets without the reference
ROM. import_aa_scenery.py is the explicit source extraction command.

The original background converges toward half the camera target, limited to
16 pixels per gameplay update on each axis. Background cells repeat in a four
by sixteen chunk grid. All three native tile animation groups show their first
pose while power is off and advance only after the original clock puzzle sets
power. They update 4/8/8 tiles at source offsets $5500/$5580/$5680 with 4/5/4-tick
pose durations. Compact native tile IDs are compiled from the terrain manifest;
no artwork, shape or palette approximation is involved.

Power activation selects New Moon after Labyrinth and fades all 64 native CRAM
colors toward the original level/time powered palette. Each RGB channel moves
one native intensity level every eight gameplay updates, including the source's
final all-equal confirmation. Palette cycles pause during this fade. Powered
normal and electrical-area scripts retain the original three-byte clocks,
ping-pong ends, write order, area bounds and partial ten-byte clock resets.
Time wheels retain the original single-step 0..7 time word; table selectors use
bits 1/2, and artwork is shared by all times. The native powered target updates
through the selected source record without forcing another palette fade.

Memory ownership: v_aa_scenery aliases the mutually exclusive SSZ state at
$FFFFFFA0..$FFFFFFBF. Existing palette-cycle RAM $FFFFF650..$FFFFF67F holds nine
original three-byte palette clocks; v_lani0..2 own tile pose/timer pairs. The current-level native animation atlas loads once at transition into
$FFFF9000..$FFFF9BFF (at most 2816 bytes used). AA never reads GHZ loop metadata;
placement activation bits at $FFFF9F00 remain intact. Atlas readiness is owned by
$FFFFFF9F and is cleared at the beginning of level initialization. The loader resets
the three source animation clocks before setting readiness, preventing a title
VBlank from retaining the prior stage atlas pose. Animation DMA reads resident
RAM directly, with no per-frame cartridge fetch or scratch copy. Background-row
DMA uses the separate $FFFFC700..$FFFFC7FF buffer for coalesced top/bottom
name-table rows. AA complete background rows use a 256-byte native ROM DMA
through the RAM routine at $FFFF9C00..$FFFF9C7F; it preserves DREQ control while
switching cartridge visibility, following the original Chaotix mechanism.
No SH-2 per-frame sprite-asset cartridge transfers are added. Original 32X
object RGB555 palettes remain owned by the resident AA render bank.

The S3K arrangements retain five FM parts, three PSG parts and S1/S2-only DAC
percussion. Labyrinth omits its delayed FM6 echo of FM2. New Moon retains FM6's
independent part and omits FM4's layered shadow part. The original four PWM
percussion streams are merged with exact attack timestamps and complete source
loop phases. New Moon's 3840/4608-tick PWM periods require a 23040-tick combined
loop; eleven reusable 96-tick DAC patterns keep it compact. PSG envelopes 7/9
are original, with space recovered by byte-identical stock-envelope aliases;
all public IDs, driver RAM boundaries and timing thresholds remain unchanged.

Final source-equivalence evidence is recorded in
32x/generated/test-aa-scenery-proof.json. Native hot-path isolation, ring state
and floor-sensor comparisons remain in the associated generated proof reports.
Timing thresholds remain unchanged; full NTSC presentation and gameplay checks
are recorded separately by the level/player/object/HUD regression suites.

The palette fade steps all three native channels with guarded nibble arithmetic.
All 262144 canonical color pairs match the original scalar 68000 routine, and
all twenty NTSC/PAL runtime variants preserve the original clocks and pixels.
No lookup table or additional palette/RAM allocation is required.
