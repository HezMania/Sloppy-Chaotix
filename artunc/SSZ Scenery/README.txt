Speed Slider native scenery
==========================

source.json and Sine.bin retain the original Chaotix stage/time raster programs,
fixed point scroll coefficients, sine table, height palettes, palette cycles and
animated-tile frames. Normal builds compile these editable local files; they do
not need the reference ROM. import_ssz_scenery.py is the explicit source importer.

Native terrain occupies VRAM $0000..$AFBF at most (1398 tiles). Foreground block
RAM contains only the collision-relevant definitions; Full block/chunk files are
the editor source and compile both foreground and background tile rows in ROM.
The background can therefore keep all original height/threshold states without
exceeding the native block RAM limit. Dynamic background maps are four cells wide.

Native CRAM colors 0..31 follow original height/state regions. Original palette
programs also own native offsets $4C..$56. These never change the 32X RGB555 object
bank. SSZ private scroll state uses $FFFF9F20..$FFFF9FFF; clocks and state use
$FFFFFFA0..$FFFFFFBF. The first 32 region bytes remain placement activation flags.

Tile animations update native VRAM during VBlank through the SSZ-only RAM DMA
scratch buffer $FFFFC700..$FFFFC77F, in contiguous runs of up to 128 bytes,
avoiding the Mega Drive DMA 2 MB ROM window. Native SSZ foreground block data
is limited to 736 blocks, reserving this scratch area. Other stages retain their
existing block capacity and DMA buffers.

SSZ exclusively owns the existing 48-byte palette-cycle buffer at $FFFFF650:
six primary word cursors ($00..$0B), ten secondary word cursors ($0C..$1F),
and their separate elapsed-clock snapshots ($20..$27), with eight bytes reserved.
Scenery initialization clears all 48 bytes. Original area and height transitions
reset only their own cursors. Incremental cursors preserve exact cyclic timing
without division; primary/secondary writes retain original ordering and overlaps.
No SH-2 per-frame cartridge texture transfer is added. All 32X sprite assets
remain in the resident level bank, with its own documented palette ownership.

Native animation timing was isolated with in-memory-only diagnostic patches:
SSZ4/5 original placements with 32 scattered rings produced 587/592 updates per
600 NTSC frames; bypassing animation alone produced 600/600 in both. Replacing
only the scratch-copy DBF loop with a computed entry into 32 consecutive MOVE.L
instructions produced 600/600 gameplay and presentation updates in levels 4/5,
for Sonic & Tails and Tails & Sonic. The copy handles multiples of four bytes,
up to 128, without changing source pixels, transfer sizes, or animation timing.
The permanent isolation report is 32x/generated/test-ssz-native-profile.json.

Live-camera isolation also retained original scenery and palette work. On C566,
SSZ4/5 measured 596/595 native updates in 600 frames. Removing redundant register
saves in memory gave Sonic & Tails 600/598 and Tails & Sonic 600/599 updates.
PaletteCycle is a leaf of the main level loop with no register preservation
contract. SSZ_AnimateEarly is inside VBlank's complete interrupt register save;
its following CRAM macro reloads A5 and LoadTilesAsYouMove reloads both A5/A6.
The animation DMA inner loop preserves only its live A5 cursor because the helper
clobbers D0-D3/A5, preserves A0/A1, and leaves D6-D7/A4/A6 intact.

Raster generation splits the viewport's first/last partial eight-line bands from
27 or 28 complete bands. The common band loop performs one source-accumulator
lookup and eight writes, retaining per-line fine-band scripts and exact wave
arithmetic. This removes repeated edge tests and saves approximately 1,400 native
CPU cycles per raster. An in-memory diagnostic passed all twenty NTSC/PAL source
scenery comparisons and all ten live original-placement/order timing fixtures;
it also passed the real bridge-collapse/parasite/32-ring fixture in both orders.
