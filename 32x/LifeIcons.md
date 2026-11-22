# Supplied placeholder life icons

Mighty, Vector, Charmy and Espio use the supplied 64×16 PNG portraits and names
in `artunc/Players/LifeIcons`. Alpha is preserved, including opaque black
outlines. RGB888 source colors are rounded to RGB555. No artwork, lettering or
character poses were generated. Their playable sprites remain palette-swapped
Sonic placeholders.

The HUD follows the physical leader's renderer channel. A-button swaps and
death takeover select that channel's portrait/name without fetching artwork
from cartridge. Life numbers retain the existing small digits and formatting.
The full 64px strip is supported; the last name cell is no longer clipped at
56px. The life HUD's cleanup rectangle also covers the longer names.

## Palette and memory ownership

The party profile loads the first 40 pixels into the existing two-alignment
resident life label and the remaining three 8px name cells into resident HUD
glyphs. The first two name cells reuse their previous allocation. Two additional
64-byte cells, one per renderer channel, add 128 resident asset bytes. Normal
Sonic/Knuckles bank restoration clears both extra cells. Secondary bank changes
restore the appropriate Sonic or Tails name cells too.

The renderer image is 258,552 bytes, within the unchanged 258,560-byte limit.
The existing 24-byte HUD decimal-power table occupies audited boot padding at
`$060007E8..$06000800`. Stack addresses and actor/object caches are unchanged.

Profiles reuse immutable common HUD/object colors and reserve additional life
colors in otherwise unowned upper CLUT entries. Signpost-only entries are
excluded from life-color aliases. World Entrance may own these extra entries
while its HUD is hidden, so playable actor mappings never alias its dynamic
scenery colors. Profile installation explicitly restores active HUD colors,
including when a legacy solo signpost bank preceded it.

The underwater planner keeps the active life strips and common HUD colors dry.
As previously approved, some submerged placeholder sprite colors use existing
approximate shades when exact shades exceed the CLUT. Supplied life-icon colors
and above-water playable colors remain exact RGB555.

Cartridge metadata uses the two existing palette holes and unused cartridge
cache padding reported by `knuckles-bank.json`. Four obsolete solo water-plan
copies were removed: the immediately following party profile already installs
the correct plan before gameplay. The allocator checks these ROM records
against older bank allocations. Actual HUD pixels remain resident during play;
there are no per-frame HUD artwork transfers.

## Selected verification

The latest user selection authorized groups 1, 2 and 3. NTSC performance tests
were not selected. All listed checks passed on the published 4MB ROM, checksum
`$96BF`, SHA-256
`f8b9df8352910dac3d9c318c08ad6463fa6a06f1d2caffa02ade352b8b579961`.
Native and SH2 assembly passed; the pre-existing empty Island raster include
warning remains. All 501 packed native resources were verified. Final structured
results are in:

- `generated/life-icon-resource-verification.json`: all 44 party profiles,
  122,880 source-pixel comparisons, alpha, full names and resource boundaries.
- `generated/clone-palette-resource-verification.json`: 176 water plans and
  3,120 playable-color comparisons; maximum water reference depth 11, below
  the unchanged limit of 16.
- `generated/life-icons-visual-gameplay-matrix.json`: 16 live party cases,
  supplied icon/name pixels, counts 3/12/99/2, actual A swaps, underwater HUD
  colors and death takeover.
- `generated/life-icons-water-visual-matrix.json`: 12 dry/partial-submersion
  sprite comparisons, including Knuckles pairings and legacy solo selections.
- `generated/life-icon-life-awards-verification.json`: actual ring-100 and
  monitor extra-life awards, survivor identity and final-character life loss
  for all four placeholders.
- `generated/launch-spin-palettes-matrix.json`: 64 launch-pad and destination
  cases, including resident life artwork before and after stage entry.

Tests use PicoDrive. Interactive Fusion/ares, physical hardware, PAL and
current-build NTSC busy/HUD/slope timing are unverified. Earlier NTSC results
document earlier ROM revisions and are not evidence for this revision.
