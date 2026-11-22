# Amazing Arena initial background rendering

AA's gameplay row streaming uses its packed native row archive and complete
512-pixel background strips. Startup DrawChunks still selected the legacy
block-RAM tile reader for AA, while selecting the packed initial draw only for
MM and later zones. That reader could not reconstruct AA's full background
from its collision-oriented block RAM, leaving blank/incorrect tiles until
movement streamed the affected rows and columns.

Startup now selects the existing packed initial-draw routine for AA as well.
Both initial planes use the same archive path as normal AA streaming. All
background rows are written before the level starts; no movement is required.
Artwork, palette programs, parallax logic and per-gameplay-update streaming
are unchanged. No render bank, palette allocation or SDRAM asset is added.

## User-selected tests 1 and 2

- Reproduced before the fix: Act1 morning's initial background differed from
  its reference in4086 of4096 native nametable bytes, without player input.
- The 32X candidate assembled successfully.
- All60 controlled NTSC entry cases passed: five acts, four time settings,
  and three entry paths (initial level entry, actual Lamp_StoreInfo checkpoint
  save/retry, and World_RequestAttraction's hub destination transaction).
- Each check compared the complete4096-byte Plane B nametable against rows
  independently compiled from the editable Full blocks/chunks and layout,
  using the active background Y position. No movement input was used.
- The hub check covers the real destination request and level-load transaction;
  it does not exercise the roulette animation or selection choreography.

Test script: `tools/test_aa_background_entry.py`.
Report: `32x/generated/test-aa-background-entry.json`.
Tested ROM SHA256:
73c8d939dcb90703e7f35b2780cb6a5098e74fce2e9f0513b5683c41dcaf4f62.

NTSC timing, PAL, scrolling stress and broader regression suites were not
selected and were not run. These entry checks do not certify gameplay speed.
The native Mega Drive ROM was not rebuilt in this request.
