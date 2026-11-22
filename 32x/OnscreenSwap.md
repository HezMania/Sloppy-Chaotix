# Manual swaps require an on-screen follower

`Players_CheckLeaderSwap` now rejects A-button swaps when the follower's center
is outside the current 320×224 viewport. The allowed offsets are X 0–319 and
Y 0–223 relative to the current camera. This uses current coordinates rather
than the previous frame's render visibility flag or its off-screen culling margin.

The condition is in the manual input path, after the existing availability and
capture checks. The shared role-exchange routine is unchanged. In paired mode,
an unavailable swap still consumes A; it does not turn into a jump.

No rendering, palette, artwork, SDRAM or per-frame transfer changes were made.

## User-selected tests

Only groups 1 and 2 were selected and run:

- Native assembly passed with zero errors; the existing empty Island raster
  warning remains. The 4MB ROM checksum passed. Resident SH2 renderer bytes
  match the previous published ROM.
- 168 real-68000 functional cases passed in PicoDrive, covering Sonic/Tails,
  Tails/Sonic, Knuckles/Tails and all four placeholder follower selections.
  Each pairing checks three camera positions, including large coordinates;
  visible corners/center; positions just beyond all four edges; a distant
  follower; and successful swapping after the follower returns to the viewport.

Evidence: `generated/swap-onscreen-verification.json`.
Fixture: `tools/test_swap_onscreen.py`.

Interaction regression group 3 and NTSC busy/HUD/slope timing group 4 were not
selected and remain unverified for this revision. Interactive Fusion/ares and
physical hardware were not checked.
