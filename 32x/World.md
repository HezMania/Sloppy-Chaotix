# World Entrance

World Entrance occupies engine zone 8. The original Crackers stage remains
Legacy Tower in zone 0; all other existing level slots retain their numbers.
The level select provides Morning, Day, Evening and Night. Sonic & Tails
remains the startup character setting; the Combi Catcher is decorative.
Like the original hub, World Entrance has no in-stage HUD or timed-stage
limit. The ordinary attractions retain their HUD and timers.

The roulette follows the original attraction order: Botanic Base, Speed
Slider, Amazing Arena, Techno Tower and Marina Madness. Five persistent bytes
at FFFFFFC8 hold each attraction's next stage (1–5, or 6 when complete).
Only visits entered through the hub advance these bytes. Clearing a visited
stage advances time and returns to a fresh hub start. Completing all five
attractions reopens them for replay because the separate final stage is not
part of this port. Direct level selection retains the existing progression.
Destination changes are deferred until GM_Level starts, preventing a frame
from using the destination's scrolling with the hub's old terrain buffers.

## Rendering and ownership

Native Mega Drive terrain and decorations retain their original tile shapes
and palette words. Static art ends at AF40; the B000 font area is untouched.
The source hub has no tile animation program. Native palette animation,
regional palette changes, shadow/highlight and parallax use the source
programs. The prototype's palette-transition A0/A6 pointer bug is corrected:
changing programs resets controller clocks without clearing unrelated colors.

Original 32X objects use resident object bank 8. Its linked cartridge address
is sent only on a level transition; models, texture data and executable
helpers are copied into SDRAM before gameplay. Model decoding and palette
updates read that resident bank. The existing shared decoded-pose cache is
reused; no per-frame cartridge texture transfers are introduced.

World colors retain RGB555 and original per-pixel priority. The bank may borrow
otherwise unused common-object palette slots while the hub is active. Sonic
160–175, Tails 224–239, HUD 116–123 and 240–255, and ring slots
96–99/106–107 remain protected. Every object-bank transition restores the
full 256-word common palette before the destination installs its own colors.
Botanic Base then replaces its first 64 words through its existing time
palette updater.

StageFrame's low byte contains the camera palette region (bits 0–2) and
the five effective attraction palette flags (bits 3–7). Native roulette logic
preserves their original cumulative selection history. Bits 8–10 and 11–14
carry the two cabinet palette phases; bit 15 records whether that helper is
present. Changing a cabinet phase updates four palette words, without
reloading the bank. Paused clocks retain their last colors.

## ROM packing

The image remains 4 MB. World row pairs and collision tables occupy a
23,040-byte low archive; compressed native art, maps and the resident object
bank use transition-data space. New global collision profiles occupy only
previously unreferenced indices 192 and 193; existing indices remain intact.

Botanic Base's five canonical Tile Rows files remain editable. Their runtime
archive now shares exact 64-byte top/bottom row pairs, saving 92,340 bytes.
The shared pair pool is aligned to 64 bytes so a native row DMA cannot cross
a 128 KB source boundary. Native rows keep direct ROM-to-VRAM DMA; columns use the existing staging
areas. Stage 1 stores compact byte offsets to avoid per-cell index conversion;
other stages use pair indices. Its layouts and
region maps decompress only during transitions, with unused layout tails
explicitly zero-filled. These changes do not add runtime decompression to
the native tile streamer.

Validation must cover actual native and 32X output, palette ownership on
transitions, roulette inputs and progression, both actors with ring bursts,
and existing player/object/HUD/slope checks. Timing requirements remain at
least 598 gameplay updates and presented frames per 600 video frames, with
no more than one consecutive held presentation.

Scripted hub pans use scroll mode 2; mode 0 remains normal scrolling and
mode 1 freezes it. This keeps the existing levels on their original scrolling
path. The World capture guard runs only when the debug button is pressed,
keeping the ordinary character update path free of hub-specific work.

## Resident World rendering details

The World bank uses 51,916 meaningful bytes of the existing 64,576-byte
BGTexture allocation. Its executable helpers and immutable images stay in
that prefix; 35,188 bytes of the shared decoded-pose allocation remain
available. No new permanent SDRAM allocation or per-frame cartridge art
reads are required. The permanent renderer remains below 258,048 bytes.

Five original attraction canvases are resident at 72 by 40 pixels. The
selected-thumbnail pop retains all 34 original inverse scales, 190 through
256 in steps of two. Bank-local code samples the original Q16 texture axes
directly into the framebuffer, including the source's distinct vertical
flip sampling phase. This avoids expanding five new scaled bitmaps into the
pose cache every animation tick. Full original bounding rectangles are
recorded for restoration; clipped and transparent pixels retain the normal
32X overwrite semantics. Unscaled public views use the existing decoder.

The palette allocator owns 187 distinct complete color signatures. It keeps
source bit 15 through the engine's XOR-8000 priority normalization. Body
colors 108�110 follow their independent 16-phase source program; the
body object's native phase selects its bank-local palette helper. The
16-byte palette workspace contains two mutable four-byte keys separated
by two immutable program pointers. Camera or effective-selection changes
invalidate the body key. Cabinet phases update only their four source
colors. These animated slots never alias otherwise equal static colors.

Original procedural panels clear to transparent palette index zero; they
are not gray sprite replacements. The source roulette announcement draws
palette index five for its single visible callback. Both retain full dirty
rectangles so the following presented frame restores the scene. Source
painter order places the cabinet body, cord, claw and procedural panels
after actors; the five attraction thumbnails retain their original earlier
pass.

The UV test checks all original scale/flip images and seeded nonzero
framebuffers, then perturbs source alpha to exercise transparent byte pairs,
odd X positions and all clipped edges. Cold physical roulette activation
and the live roulette with both actors and 32 lost rings are separate timing
checks; their thresholds are unchanged.

Normal horizontal sampling uses a resident 3,400-byte table: each of the
34 exact source phases has a 100-byte U-coordinate row, including unused
padding. Values are verified against the original SH2 texel axes before
packing. The normal pair loop consumes two byte coordinates directly;
horizontal flips retain the original affine path. Vertical sampling and
clipping remain exact. This removes repeated fixed-point coordinate shifts
from every visible pixel without adding a cache or changing painter order.

The original World Entrance displays no score, timer, rings or lives HUD.
The engine follows that presentation and treats the hub as untimed. Other
levels retain their HUD and normal stage timer. The original full-screen
roulette flash consequently covers the entire World framebuffer.
## Background sections and roulette music

World Entrance maintains a complete 512 by 256 native plane-B cache. The
source parallax can sample columns outside the 320-pixel view, so both
horizontal directions stream full-height source columns as well as vertical
rows. This advances the outdoor, catcher-room and roulette-room sections
through their original background art, instead of retaining the opening city.

Large camera jumps repair the cache one 16-pixel row per VBlank (at most
256 bytes of tilemap uploads per blank). Roulette preparation overlaps the
existing curtain animation. The controller waits for outstanding rows before
panning, without adding a loading pause to the normal route. Shadow/highlight
is disabled behind the closed curtains, matching original `sub_88912C`.

The remaining scenery state owns these fields within the existing
`FFFF9F20..9F9F` allocation:

| Address | Owner |
| --- | --- |
| 9F62..9F63 | Last streamed background X |
| 9F64 | Cache initialized flag |
| 9F66..9F67 | Pending background repair rows |
| 9F68 | Roulette shadow/highlight override |

Native tile art and all 32X art remain resident in their existing VRAM/SDRAM
allocations. Row/column transfers reuse the established C700/C780 native DMA
staging buffers. This change adds no 32X bank, texture transfers, palette
slots or SDRAM allocation.

The original roulette plays **Chaotic World** (`MUSIC_1B`) when free spinning,
then **Decision 2nd** (`MUSIC_29`) after closing. The port uses S3K music IDs
98/99 for these cues and restores the selected time-of-day theme after the
result pause. Original FM1..5/PSG1..3 are retained with S1/S2 DAC percussion,
consistent with the existing Chaotix arrangements. The result cue stops once;
it is not compiled as a looping score.

Decision 2nd occupies spare music-bank space after Evening Star, ending below
88000; Chaotic World follows Moonrise below 90000. Reserved CTTZ transition art
is untouched. Music dispatch includes both IDs. One unchanged S1 PSG envelope
moves into existing Z80 code/table padding to keep the fixed voice bank and
track RAM addresses intact.

`test_world_background_route.py` checks all 2,048 plane words in each indoor
room, hardware shadow/highlight and actual Z80 track addresses during the
physical roulette route. `test_world_roulette_music.py` checks complete DAC
loops, ring-sound coexistence and the finite result cue. The ordinary busy
roulette checks and background-repair-plus-32-ring tests retain their original
NTSC/PAL update and presentation limits.

## Continuous roulette icon lighting correction

Published ROM SHA-256: `0677d07b408fcbbc2af513e3c451d37e894aa2203de3d76c578efa2ef9295047`. The previous build advanced the native selection index but sent scenery region3 to the palette kernel. That region intentionally starts with all attractions dark; reapplying it on each mask change overrode the original clear-old/light-new palette writes. The one-time thumbnail pop remained visible, making the selection appear to stop.

The native packet now uses palette mode5 when region3's roulette-active flag is set. The World bank applies the existing five attraction masks in that mode, with the mask initialized to all-dark when spinning begins. Each AdvanceIndex then lights only its selected attraction. Source timing/direction (including evening randomness), one-time pop geometry, completed-attraction skipping and slowdown are unchanged. Ordinary region3 remains dark before activation; other scenery regions retain their prior behavior.

World resident bank is51,904 bytes, decoded-pose cache35,200 bytes; existing palette owners/slots are unchanged. This adds4 bytes of resident kernel code and no artwork, palette colors or per-frame cartridge transfers. Palette mode5 is a packet state, not a new memory owner.

All four user-selected test groups passed. The new physical free-spin visual fixture fails on the previous production ROM (zone3 instead of active lighting) and passes in morning/day/evening/night, checking308,380 source RGB555 values and multiple visits to every attraction. Native contracts, physical stopping/departure, actual progression/hub returns, cabinet backtracking and HUD restoration passed. Nine NTSC busy windows (cabinet/roulette across all times, with32 lost rings, plus Tails-leading night roulette) each recorded600 native updates and600 presented frames over600 video frames, with no renderer holds. Existing thresholds were not changed. Tests used PicoDrive; interactive Fusion/ares, physical hardware, PAL and unrelated-level slopes were not checked. Detailed results: `generated/world-roulette-lights-verification.json`.

## Repeating icon expansion � current revision

ROM SHA-256: `eb4f0a1d4f6c71268c6ca900e0922816543562a8b01762c710c51fe4f669effd`. The native thumbnail sequence previously parked in state2 after its four reversals, so every icon expanded/contracted only once. Completion now returns to ready state0, allowing a later selection to start another sequence. An active sequence completes before being rearmed; repeated visits do not interrupt it. The separate completed-attraction state3 is unchanged.

This intentionally repeats the source burst as requested; the original sub_8A831E reference certifies the burst itself, not the new repeat trigger. Each burst retains its exact132 inverse-scale steps (190..256), source artwork and RGB555 colors. Resident World bank51,904 bytes, decoded cache35,200 bytes and palette ownership are unchanged; no renderer, artwork transfer or memory allocation was added.

Only build and visual groups1/2 were selected. The regression fixture shows exactly one sequence per icon on the previous ROM. The updated physical roulette executes4�7 complete bursts per icon over1,000 observed frames in each time-of-day mode, with every completed burst matching the original scale sequence. Continuous highlight checks still pass in all four times. Actual32X output passed1,357 cases/3,102,296 opaque pixel checks, including680 independent original thumbnail/scale/flip cases. Assembly/checksum and resource checks passed. Selection/stop/completed-icon behavior and NTSC busy timing were not rerun; earlier timing results describe the prior revision only. Detailed results: `generated/world-roulette-repeat-verification.json`.

## Combi Catcher

Solo Sonic is now the default. The first functional catcher supports six named prizes with existing Sonic previews, original 32X claw art and transition-loaded delivered partners. See `CombiCatcher.md` for controls, palette/memory ownership, selected tests, measured NTSC results and verification limits. Current World bank: 53,616 bytes; decoded cache: 33,488 bytes.

## Highlight-synchronized expansion — current revision

ROM SHA-256: `782948f98700218374ac1b50e97cbff50d8a4fb7ff858a846fddc71e837949ca`, checksum `$5E0B`.

This supersedes the independent repeating-pop behavior above. A thumbnail starts its original expansion sequence only when its attraction is selected and its actual palette highlight is on. Leaving the highlight immediately restores inverse scale256 and rearms it for the next visit. Completing the sequence while the highlight remains held enters state2; it cannot restart until the highlight has left. The original source scale steps remain unchanged during a continuous highlight. A short highlight intentionally interrupts that sequence when the light moves away. The existing completed-attraction path is retained.

The small native thumbnail leaf now occupies the existing extension gap beside the hub helpers, reached through a far jump. This avoids overflowing the fixed pre-sound core boundary. Sound banks, SH2 payload, artwork banks, palette ownership and SDRAM allocations are unchanged.

Only groups1/2 were selected. Native assembly passed with zero errors (the existing empty Island_RasterFine4 include warning remains). ROM size/checksum, unchanged sound/SH2 bytes, aligned Combi metadata and extension/archive boundaries passed. The previous production ROM reproduces an unlit icon at inverse scale252 while another icon is selected. The new visual fixture passes in all four times of day, across repeated visits to every icon, with14,048 unlit normal-size/state checks. Twenty held-highlight cases complete once and remain still for at least59 frames; returning to a later highlight rearms the animation. Original icon lighting passed308,380 RGB555 checks. Displayed32X graphics passed1,387 cases/3,118,846 opaque pixel checks, including680 independent original thumbnail scale/flip cases and cache-canary tests.

Tests used NTSC PicoDrive. Selection/stopping/completed-icon gameplay and NTSC busy/slope timing were not selected and were not rerun; prior performance results refer to earlier revisions. Interactive Fusion/ares, hardware and PAL were not verified. Structured evidence: `generated/world-highlight-sync-verification.json`. Fixture: `tools/test_world_highlight_pop.py` (also used by the updated legacy repeat-test entry point).
