# Other Chaotix background startup audit

User authorized all four proposed groups: initial rendering, entry variations,
scroll/return consistency, and NTSC timing. The tested ROM remains unchanged:
73c8d939dcb90703e7f35b2780cb6a5098e74fce2e9f0513b5683c41dcaf4f62.

No additional occurrence of Amazing Arena's initial background bug was found.
Botanic Base and Speed Slider can correctly populate their initial backgrounds
through their loaded native block data. Marina Madness, Techno Tower,
Isolated Island and World Entrance already select the packed initial draw.

## Passed checks

- 258 entry cases:89 initial configurations,89 retries/checkpoint retries and
  80 production hub destination transactions. Coverage is the20 stages of BBZ,
  SSZ, MM and CTTZ at four times each; five opening sections of Isolated Island;
  and World Entrance at four times. Real checkpoint store routines and real
  hub destination requests were used where applicable. This does not test
  roulette selection choreography.
- 267 scroll/return comparisons: three controlled one-pixel-per-update pans
  per configuration, using normal scenery/redraw routines. The probes suppress
  player/enemy interactions to isolate background drawing.
- 10 existing source-scenery/streaming suites covering parallax, palette/native
  VRAM output, row/column streaming and wrap behavior.
- 172 NTSC busy cases: BBZ40, SSZ10, MM40, CTTZ40, Island10 and World32.
  BBZ/MM/CTTZ cover all five stages and four times with both paired leaders;
  SSZ covers all five stages with both leaders at its fixture's daytime setting.
  Island covers all five sections; World covers four sites and four times.
  Every case met >=598 gameplay updates and >=598 presented frames over600
  video frames, with maximum renderer hold<=1. Thresholds were unchanged.
- 31 shared player/object/HUD/slope and related regressions, including the
  existing NTSC/PAL baseline checks.

## Reference and fixture corrections

The visible background tile words were checked against editable blocks/chunks
and the active layout, with runtime tile/chunk translations applied. MM's ship
layout exchange redraws only the active viewport; old off-screen padding was
recorded but is not evidence of a missing visible startup background.

Initial diagnostic MM mismatches included incorrect editor/runtime chunk
identity assumptions. The oracle was corrected to decode the runtime chunk
map. A direct32px SSZ camera teleport also skipped ordinary row notifications;
its replacement uses a gradual pan. Two Island jobs initially requested section5,
although the fixture uses indices0..4; corrected section0 jobs passed. These
were test setup corrections, not engine fixes or relaxed timing thresholds.

Machine-readable verification, individual report hashes and the exact ROM
hash are in `32x/generated/chaotix-background-audit-verification.json`.
No build or ROM replacement was needed for this audit. These checks do not
certify every possible object combination or all rendering behavior.
