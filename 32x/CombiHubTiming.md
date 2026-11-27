# World Entrance raster reuse and Combi delivery timing

The native 68000 World Entrance raster builder used to regenerate all 224
scanline pairs each update, even with an unchanged camera. Busy post-catcher
ring bursts, especially at night, exceeded the existing NTSC deadline.

World_FillRaster now retains the prior table while the source layout, camera
X, partial-row phase and relevant integer auto-scroll position are unchanged.
The original fixed-point scroll accumulators still advance every update.
Retail Raster13 uses accumulator40 (the independent quarter-pixel clock);
Raster14/15/16 do not, so that clock does not invalidate their cached output.
Palette cycling, native decorations, 32X objects, player logic and ring physics
continue at their original update frequency. The fine-row loop also avoids
clearing the same zero upper index byte before every byte load.

The cache keys own 9F6A..9F75 within the existing 9F20..9F9F scenery block:
valid at9F6A, camera at9F6C, auto-scroll integer at9F6E, source pointer at9F70,
and partial-row phase at9F74. World_Deform initialization clears the full block,
invalidating the cache on entry/retry. No new SDRAM bank, art, palette slots,
cartridge artwork transfers, or per-frame bank changes were added.

A faster return exposed an existing catcher arithmetic assumption: DIVU uses
all32 bits, whereas the slot coordinates were loaded only into the low word.
World_CombiChoose now explicitly zeros D0 and D1 before those coordinate loads.
This prevents inherited upper words from selecting the wrong prize/grid stop.

The snapshot-free timing fixture presses the real stop button four motion
steps before the requested grid crossing, allowing for input polling during
a held video frame. It still asserts the intended delivered identity. Its
598/600 update/presentation minimum and one-frame maximum hold are unchanged.
No emulator snapshots are taken during measurement, and live bank loading is
included. Diagnostic GUI copies automate menu input, initial player placement
and three ordinary Down/C catch sequences; they are not performance evidence.

Results and exact ROM identity are recorded in
TEMPfolder/combi-hub-ntsc-results.md and combi-hub-ntsc-matrix.json.
