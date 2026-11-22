# Hybrid 32X target

Run `build32x.bat` from the project root to build `sonic-engine.32x`.
Python 3 and the bundled assemblers are sufficient. `build.bat` still builds
the standalone Mega Drive ROM, `s1built.bin`.

## Division of work

The 68000 retains gameplay, objects, collision, native graphics and input.
The Z80 retains the S3K sound driver. The master SH-2 renders Sonic, Tails
and his tails in all three zones, the gameplay HUD, and Techno Tower's background.
The slave SH-2 receives counter/object snapshots and renders rings, monitors,
rising monitor contents, spikes, shields, explosions and the Chaotix object bank.
Remaining Sonic 1 objects retain native rendering.
The background appears behind transparent native pixels, preserving the
existing level artwork and its priority rules. It is disabled outside Techno
Tower gameplay, including the title, menus, Green Hill and Botanic Base.

## Background assets

`tools/build_32x.py` generates a purple sky, stars and distant industrial
buildings. Edit its palette and drawing functions to change the artwork.
The generated preview is `generated/ttz-background-preview.png`.

SDRAM holds one 192-by-240-pixel period of the indexed texture. Both framebuffer
banks receive the repeated 512-by-240-pixel texture when entering Techno Tower.
The renderer updates their 224-line address tables and restores the previous
player drawing areas before drawing the next frame. Green Hill and Botanic Base use transparent
framebuffers with the players drawn over them.
Horizontal parallax uses one quarter of camera movement; vertical parallax
uses one 256th. The palette has 256 entries using the 32X's 15-bit RGB format.
The sky gradient occupies slots 1–63; common-object colors occupy slots 64–99.
Its priority bits place the new layer behind nontransparent Mega Drive pixels.

## Sonic artwork and rotation

Edit `artunc/Players/Sonic32X.png`, then run `build32x.bat`.
This separate indexed sheet has 16 columns by 4 rows of 64-pixel cells, with
the origin at (32,32). It contains 64 frames including the empty first frame
and six spindash frames. The 30 angled walk/run images are removed from this
sheet and from both SH-2 artwork and native fallback artwork in the 32X ROM.
`generated/sonic-frame-report.json` lists each cell's original animation ID.
Existing IDs stay reserved, keeping other scripts compatible.

The PNG may contain up to 64 palette entries, with index zero transparent.
These occupy 32X palette slots 160–223; the background uses separate entries.
RGB channels are converted directly to 5-bit color. The current sheet retains
the user's existing colors and pixels. The original `SonicSprite.png` remains
the source for the standard Mega Drive target, whose angled artwork and
16-color palette are unchanged. Continue-screen native fallback graphics use
the closest colors in that original palette.

Grounded walking, running and pushing use the full 256-step ground angle.
The SH-2 inverse-maps pixels using a Q8 sine table, with nearest-neighbor
sampling and horizontal mirroring applied in source space. Airborne and
special animations retain their intended poses. The source art must fit a
36-pixel radius around its origin. The renderer computes conservative bounds
for each actual angle and facing with a Q14 forward sine table. Rotated and flat drawing both resolve terrain
once per horizontal block span. Rotated spans keep crop metadata in registers.
When both sample endpoints are inside the crop, all samples between them can
skip their individual bounds checks.
There are no pre-rendered angle variants or native Sonic sprite pieces during
normal gameplay, and Sonic no longer requires native dynamic-art DMA.
Debug placement retains its native selected-object preview.

Generated masks preserve occlusion by nontransparent, high-priority foreground
terrain in Techno Tower and Green Hill, including flipped blocks. They are rebuilt from the current editable
terrain on each 32X build. High-priority Sonic (such as death animation) bypasses
these masks. Botanic Base follows Chaotix: native tile priority orders the MD
planes and does not occlude foreground 32X actors or objects. Explicit 32X
foreground walls still mask low-priority players, including their fade holes.
Wall overlap bounds use coherent world camera coordinates. Damage flashing, offscreen clipping and Tails-only selection are
supported. Exact sprite-to-sprite interleaving with native HUD/effects is still
a limitation: the 32X sprite pixels composite above the native display wherever
they are not masked by terrain.

## Tails artwork

The build reconstructs the imported Sonic 2 mapping and dynamic-art frames
from `artunc/Players`. The 32X rotates upright walk, run and sprint frames
through the full 256-step ground angle. The 42 angled gait frames are excluded
from the 32X atlas and the native pre-level graphics in the hybrid cartridge.
Separate tail effects and airborne poses retain their original frames and
flips. The atlas stores two pixels per byte. The renderer expands and caches
the active body and tail frames separately and uses palette entries 224–239.

## Rings, monitors, spikes and shared effects

Edit the original supplied PNGs in `artunc/Objects32X`, then run `build32x.bat`.
`tools/build_32x_objects.py` generates the shared palette and a small component
atlas. Colors stay independent of the native level palettes in every zone.
The original graphics remain available to the standalone Mega Drive target
and native debug-placement previews. Real level objects keep the 32X graphics
while debug placement is active.

`Rings.png` is an 80-by-16 strip: five turning views at X 0, 8, 16, 32 and 48,
followed by two sparkles at X 64 and 72. Mirrored return views form an eight-pose
turn, advancing every four gameplay updates. Collection still uses the original
four-stage sparkle lifetime, including reflected versions of both new sparkles.
Dropped rings use the same enhanced artwork.

`Monitors.png` is 64 by 112 pixels. The upper-left 32-pixel cell supplies the
casing, the upper-right supplies its broken state, and the three 16-pixel cells
at Y 32 supply static. Icons retain the existing item effects, including Recall
Tails, character change, Grow and Swap. Rising contents use the corresponding
new icon. `generated/object-frame-report.json` records the icon coordinates.
The monitor collision box and break/reward timing are unchanged. The screen
origin is now (-8,-11), two pixels above its previous position; a full-frame
comparison against `Monitor Reference.png` verifies the supplied alignment.

`Shield.png` is a six-frame 288-by-48 strip. Each 48-pixel frame advances every
two gameplay updates. The shield uses a separate foreground pass; actor writes
skip its opaque pixels so both processors can draw concurrently. Transparent
shield pixels retain the underlying character. Shield origins are corrected
to the final player position after solid objects have moved the player.

`Explosions.png` supplies eight variable-sized frames. Transparent borders are
cropped and each pose is centered on its opaque bounds. Both item/enemy and bomb
explosions use this atlas, high priority, and object priority 1, ahead of monitor
priority 3. Eight five-tick poses replace five eight-tick native poses, retaining
the 39 displayed-update lifetime. Native sound/reward/animal logic is retained.
The unused missile-dissolve effect keeps its original rendering.

`Spikes.png` is a repeating 32-by-32 strip. S1 spike groups retain their original
spacing and footprints; sideways groups rotate a source pike. Techno Tower uses
the whole strip, its ceiling reflection, and a diagonal conversion that fits
its existing trap footprint. Damage and movement remain native game logic.

Common objects enter a separate world-coordinate list from `DisplaySprite`.
Bit 6 of their render flags selects this routing; native sprite pieces are not
built for them. The list reuses the inactive Sonic DMA buffer at $C800–$CAFF
only in the hybrid target. A matching list is reused without another transfer;
ring phase travels with the existing HUD packet. Changed lists use acknowledged
12-byte batches ($6001/$6003), preceded by a reset ($6005). The master captures
the complete list with the player poses. Up to 128 records fit, with no smaller
sprite limit added by the port.

The slave restores the previous object rectangles while the master restores
players and HUD. It then draws in native object-priority order before players
and the HUD. Both processors cache foreground mask-pattern pointers by block
row; cache resets prevent stale masks after moving, flipping, changing zones,
or changing the player's size. Object drawing includes the texture-window
camera offset, so Techno Tower's parallax does not move the new sprites away
from their collision positions.

`python -B tools/test_32x_objects.py` compares the rendered pixels with the source
PNGs in all three zones, in NTSC and PAL. It checks all monitor frames, rising
icons, eight ring poses, sparkles, spike orientations/flips, clipping, buffer
restoration, native foreground masking, and the actual collection, monitor
reward, and spike-damage routines. The existing player/HUD and NTSC slope tests
remain applicable.

## Botanic Base objects, terrain and memory

`build_32x_bbz.py` retains 156 render poses and 62 distinct RGB555 colors.
Palette slots 1–63 belong to BBZ during its gameplay; one color is duplicated
in slot 63 so the lift's source color 112 can cycle without changing unrelated
red pixels. Four indicator slots follow the seven original lift color phases.
TTZ and BBZ share the texture/art bank, copied only at level transitions.
The 64,576-byte atlas is followed by two 3,072-byte current rotated-pose caches.
Common object/effect, HUD and player palette ranges remain separate.

Nine stage visibility banks cover TTZ, three GHZ acts and five BBZ levels.
A 22,528-byte resident bank holds raw 128-pixel chunk references, 16-bit block
indices and 32-byte visibility patterns. Live tile animation and passage
exchanges update resident masks; wall instances provide additional masks.
No SH-2 gameplay asset is fetched from cartridge ROM. Native VDP terrain and
animation DMA use ROM as before. Pre-expanded tile rows make native row/column
streaming inexpensive and preserve editable tile/block flips.

The 4 MB cartridge places the SH-2 payload at $A0000, later level resources
from $100000, the BBZ atlas at $160000, and visibility banks from $180000.
Native terrain row archives are packed into audited free ROM regions. Later
resident banks include AA at $F0000, SSZ at $3E0000 and MM at $1E5700. The
renderer payload remains limited to 258,048 bytes; every build checks it. Other caches include a 4,096-byte
mirrored primitive and 2,304-byte decoded shield pose. The slave builds sixteen
stable priority buckets once per snapshot instead of repeatedly scanning it.

After a bank swap, the master restores the hidden actor/object rectangles in every gameplay zone
while the 68000 starts the next update. Wide transparent rectangles may use
VDP auto-fill, waiting for FEN before every row and before framebuffer access;
the slave remains available for incoming packets. This follows the
[Sega 32X hardware manual](https://consolemods.org/wiki/images/e/e9/32X_Hardware_Manual_1994_Sega_text.pdf).
The final frame still must meet the native deadline; obsolete work is discarded.

Native scratch ownership: $A000/$A100 hold collision candidate lists, $A200
holds their position snapshots and $A208 their cursor, replacing unused hybrid
Tails DMA workspace. Candidates for the next update are prepared after the
current frame is published; teleports fall back to the full collision scan.
$CF80–$CFBF hold column DMA scratch, $CFD0–$CFD7 hold sticky dirty object-pair
bits, and $9F00–$9F1F hold BBZ placement activation bits in region padding.
Two-axis activation retains S1 collection/broken-monitor persistence.

`test_32x_bbz_art.py` checks 1,093,007 source pixels, all 156 poses, 193 tall-door
scales, ropes, mirroring, restoration, bank switching and shield overlap. Its
busy runs cover all five levels in NTSC/PAL with shields, enemies and repeated
explosions. Current NTSC results are 599-600 gameplay updates per 600 video
frames; Level 5 presents 597 frames, Level 1 presents 599, and Levels 2-4
present all 600. No case holds a rendered frame twice. PAL retains 599-600
updates and presentations. Existing timing thresholds remain unchanged.

The collapsing platform keeps its solid surface for its 60-update countdown,
then detaches both players and creates sixteen independent 16-by-18 debris
pieces. Their shapes and RGB555 colors are crops of the original Chaotix
platform. The outward velocities/gravity adapt the breakup to this engine.
The original SH-2 breakup effect is not represented by a checkerboard frame.
The placement owner remains until leaving the activation region; debris has
no persistence or collision ownership and expires independently.

Each fragment is a strided view into the intact platform's resident atlas
pixels, so the sixteen pieces add descriptors but no duplicated pixel data.
The existing BBZ palette and transition-loaded bank retain ownership. The atlas
plus two 3,072-byte player rotation caches occupies 70,720 bytes. No gameplay
art transfers or new palette bank were introduced.

Dense pose lists (16-128 records) use the 32X DREQ FIFO and the slave SH-2's
DMA channel 0. That channel is reserved for pose reception; DMA channel 1 is
unused. Packets contain only six-byte world poses, with padding to four FIFO
words. The receiver commits its actual record count after DMA completion.
Sparse lists keep the existing paired/delta COMM transfer. All waits remain
bounded; an aborted FIFO transfer clears the committed count and forces the
next complete list. $600B requests the transfer and $600D acknowledges
completion. ObjectCommitted/ObjectFrame remain uncached shared buffers;
ObjectWork is cached, private scratch for the slave's renderer.

Ring collection claims collision ownership before advancing its routine,
preventing Sonic and Tails from collecting the same ring twice in one update.
Bit 6 selects a secondary collision plane only for the two player slots;
32X-rendered rings and enemies continue using the primary terrain. Burst,
placed-ring and platform-fragment allocations scan the free pool forward once.
Small object drawing caches terrain-block pointers and skips unnecessary mask
work; clear actor rows and shield-only masks have dedicated paths. Early hidden
bank restoration invalidates any HUD labels touched by the old dirty boxes.

`test_ring_loss.py auto` and `pal` exercise actual damage with the maximum
32-ring burst in TTZ, GHZ and all five BBZ levels, plus simultaneous partner
pickup. `test_bbz_platforms.py` checks landing, all sixteen moving pieces and
cleanup in each BBZ level. Its combined 50-object ring/debris/enemy/explosion
case retains 180/180 gameplay updates and presentations in both regions.
`test_32x_object_transfer.py` checks sparse/dense boundaries, odd counts,
128-entry capacity, moving same-count records and return to an empty list.
The player, object, HUD, explosion and slope suites pass in NTSC/PAL.
`test_terrain.py tools/32x/picodrive_libretro.dll --reader-only` verifies all
16,384 live collision blocks for both players' loop planes and nonplayer
32X collision. The historical layout-fingerprint mode still detects existing
edited GHZ layout differences; this change does not replace those edits.

## Startup and communication

`boot.asm` supplies the MARS cartridge header and 68000 startup.
`vectors.asm` supplies the fixed six-byte BIOS exception jump slots.
`mars_init.bin` is the unmodified Sega bootstrap copied from the local
`chaotix-master/src/mars/mars_init.bin` reference.

The SH-2 payload is stored at ROM offset $A0000 and copied into SDRAM at boot.
Game code starts beyond the first $10000 bytes to avoid the boot BIOS overlay.
The 68000 sets RV=1 for native cartridge access. SH-2 execution, palette data
and texture reads remain in SDRAM during gameplay.

Gameplay reads the native sprite queue after the camera update and submits all
three poses together before building the native sprite table. The wait for a
completed buffer ends before the native VBlank deadline. An odd/even sequence
counter prevents partially updated commands. The native upload marks its pose
as consumed so late SH-2 work cannot accumulate a permanent frame of delay.

Edit \`artunc/HUD 32X.png\` for HUD labels, large digits, life digits and debug
digits, then rebuild. Every gameplay HUD pixel uses the sheet's colors rounded
to 32X 5-bit RGB. The 68000 packs the live counters into one eight-byte transfer
to the slave before publishing the actor packet. Normal mode packs the score
and timer together. Debug mode sends player coordinates and sprite count,
sharing camera coordinates with the coherent pose packet.
Transfer waits are bounded, and the master captures counters with the poses.
Gameplay VBlank updates the timer without uploading native counter tiles.
Stationary HUD labels share their existing background restoration, while digit
rectangles are cleared separately to handle changing widths and leading blanks.
Aligned, stationary labels also skip drawing when neither the old nor the new
actor rectangles touch them. Camera movement, warning changes, icon changes,
and overlapping actors refresh the affected artwork.

Each existing 64-byte framebuffer HUD record keeps its logical appearance at
byte 48 and a separate label-touch flag at byte 52. Actor/object restoration
sets the touch flag; repainting clears it. Overlaps repaint labels and counters
without unnecessarily erasing all three HUD strips. Changed counters retain
independent erase masks; debug Y-only changes erase and redraw the right-hand
hex words while preserving unchanged X words. Appearance, enabled state, icon,
debug mode or origin changes retain the full restoration fallback.

`build_32x_hud.py` compares the normal and warning label opacity masks separately
for Time and Rings. Only alpha-identical warnings may repaint colors without
clearing their strips; future sheet edits with different alpha automatically
clear the corresponding generated reuse bit. Colors and palette ownership are
unchanged. Both framebuffer banks are checked against the previous renderer
through warnings, overlaps, counter shrinking, debug/icon changes and title
transitions. The renderer payload with these changes is 257,820 bytes, within
the unchanged 258,048-byte limit; no additional SDRAM workspace is allocated.

| Register | Purpose |
| --- | --- |
| COMM0 | Sonic's angle, facing and frame |
| COMM2 | Startup/reset GO ($FFFF), then layout, player priorities and Tails' body pose |
| COMM4 / COMM6 | Sonic screen coordinates, tail pose and part of Tails X |
| COMM8 | HUD/object/stage transfer tags ($4001/$6001/$6003/$6005/$6009/$600B/$600D and odd indexed $68xx), then sequence, HUD flags, remaining player coordinate bits, native consumed flag and upper Tails pose bit |
| COMM10 | HUD transfer acknowledgement, then sequence and coordinate bits echoed when the frame swap is queued |
| COMM12 / COMM14 | Startup readiness ($3210/$51A7), then camera, Tails priority and remaining Tails Y bits |

The 68000 caches startup readiness before reusing its two communication words.
RAM $F586 is native layer-packing scratch, rather than an independent SH-2
mode readback: publication clears it before adding each actor's presence bit.
Tests latch it only outside publication/pose helpers and outside IRQ mask 6/7,
require at least 100 safe samples, and independently require decoded actor
visibility for at least 598 of 600 video frames. A hidden-actor control verifies
that this latch observes absent submissions and subsequent restoration.
$F584 stores the SH-2 acknowledgement. The master claims framebuffer
access, initializes both banks, and switches
display state during VBlank. Framebuffer restoration uses aligned longword
writes so transparent pixels erase the previous sprite. The screen-shift
register handles odd-pixel horizontal offsets. Restarting the native engine
reissues the startup command.

## Verification

Run `python tools/test_32x.py` after building both ROM targets.
The test checks cartridge headers, bootstrap and payload placement, unchanged
sound banks, startup, Sonic and Tails, audio, movement, spindash, all Green Hill
acts, background enable/disable and reset. It runs PicoDrive in NTSC and PAL
and compares Techno Tower screenshots with the native Mega Drive build.
The simultaneous-slope run rejects two consecutive held renderer frames and
checks that gameplay continues to update every frame.
Reports and captured images are written under `generated`.

Run `python tools/test_32x_sonic.py` for pixel comparisons of all 63 nonempty
retained frames, 32 sampled rotations in both facing directions, edge clipping,
buffer restoration, frame sync with a native sprite, terrain occlusion in both
zones, high priority, damage flashing, debug placement and Tails-only mode.
It also checks Tails' gait rotation and separate tail pixels against the
imported artwork.
Both NTSC and PAL are checked.

Run \`python tools/test_32x_hud.py\` to compare live score, time, rings, lives
and debug coordinates against the source sheet in NTSC and PAL. It exercises
camera alignments, leading blanks, zero padding and erasure of shrinking values.
It also moves Sonic across the cached labels and life counter to check their
priority and restoration.

The bundled PicoDrive core supplies its own boot emulation; no external BIOS
files are required. Each test scenario runs in a separate process because this
core's SH-2 JIT can fault during ctypes-driven unloading. Gameplay tests finish
before the process exits. Physical 32X hardware has not been tested.

Terrain masks now deduplicate whole chunk definitions per zone and store compact
layout rows. Each descriptor supplies its chunk and mask-pattern bases. This
keeps direct word lookups in the rendering loop while accommodating Botanic
Base within SDRAM, preserving the existing GHZ slope timing checks.

Terrain masks deduplicate whole chunk definitions per zone and store compact
layout rows. Each descriptor supplies its chunk and mask-pattern bases. This
keeps direct word lookups in the rendering loop while accommodating Botanic
Base within SDRAM, preserving the existing GHZ slope timing checks.

Object packets use packed six-byte records. Sparse same-count updates send only dirty
pairs using odd $6801–$687F tags; count changes send the full queue. Dirty bits
clear only after a completed transfer. The odd-tag test prevents confusion with
even frame sequence values. Master snapshot capture rechecks the sequence.

`test_collision_candidates.py` compares 512 dense native CPU cases with the
full scan and original general ring path, covering both players, 36 shapes,
ducking, growth-sized collision radii, invulnerability and teleport fallback.
`test_bbz_activation.py` exercises 30 vertical return visits and all five
results transitions in each region.

Botanic Base parallax uses the five original 128-pixel scripts (80 eight-line
bands), starting immediately at background Y=0. There is no leading stationary
128-pixel band. Fractional scroll registers start at zero at the source camera
X origins 80,80,48,128,48, matching InitStageCamera/sub_888254. The independent
`test_bbz_layers.py` decodes the original ROM's raster scripts rather than the
exported shift table; it compares 4,480 live scanlines and checks both players
over native high-priority tiles in all five levels, plus foreground wall fades.

## Shared Botanic Base terrain sources

Native foreground/background primary art is shared by all five levels; the
secondary sets follow Chaotix's 1/2, 3, 4 and 5 grouping. Ten Nemesis assets
contain 2,252 source tiles instead of five separately stored compact sets
(5,410 tiles). The shared compressed files occupy 60,676 bytes plus 12,334 bytes
of entry-only destination maps; the previous five compressed copies occupied
143,098 bytes. The cartridge embeds each shared source exactly once.

The stage-entry 68000 Nemesis writer filters unused tiles and writes the same
compact VRAM layout as before (1,022–1,157 tiles; maximum end $90A0, below
$9880 object art). It uses the existing Nemesis code-table workspace and no new
persistent RAM. It runs after fade-out with interrupts disabled, before the
regular gameplay PLCs and before the stage music starts. XOR streams maintain
their XOR accumulator across skipped rows. Gameplay DMA, tile rows, masks and
animation use the compiled IDs and retain their previous cost and residency.
No SH-2 palette or SDRAM allocation changes were needed. Current SonLVL layouts,
chunk flags and global collision shapes are preserved, including local edits.

The 68000/Z80 audio path now supplies Midnight Greenhouse using five FM tracks,
three PSG tracks, four imported PSG envelopes and a single DAC percussion track
mapped to original S1/S2 samples. The sixth FM echo is omitted. Music data and
samples stay in the existing sound cartridge banks; no SH-2 rendering work is
added. `test_bbz_music.py` checks repeated song loops, valid track pointers,
S1/S2 percussion, ring ownership and music restoration in NTSC/PAL.

## Tails-led pairing

OPTION / PLAYER includes TAILS & SONIC (mode 3). The native primary slot stays
the controlled character and the partner slot keeps its existing AI, collision
and controller-2 behavior. Character subtype chooses Sonic/Tails artwork and
standing radii. The packet publisher sends poses by character identity, so the
SH-2's existing Sonic, Tails body and tail channels need no additional bank or
per-frame artwork transfers. The HUD identifies Tails as leader; Grow targets
his body/tails and shields follow his primary-slot position. Separate tail
poses inherit the body's terrain priority, including tail-only frames.

No new palette, persistent RAM, SDRAM bank or DMA channel is allocated. Native
fallbacks reuse the existing distinct Sonic and Tails graphics buffers.
`test_tails_sonic.py auto` / `pal` checks the actual menu, follow/respawn, pad 2,
damage ownership, debug, solids, springs, nine stage entries, monitor effects,
results and both characters' rendered pixels. Append `md` to test the native
ROM. The curve and lift suites include mode 3; `test_ring_loss.py auto 3` and
`test_32x_bbz_art.py perf1-auto 3` (through perf5, also PAL) exercise its busy
frames with unchanged gameplay/presentation thresholds.


## Botanic Base time palette ownership

Time variants reuse the same 64,576-byte object atlas and 6,144-byte rotation
caches in BGTexture. No additional sprite art bank is allocated. Native terrain
owns all four Mega Drive CRAM lines; the selected 128-byte palette is loaded
into the fade target on stage entry. Player, HUD and common-object 32X palettes
retain their existing slots and colors.

The BBZ bank owns 32X palette slots 0-63. RGB555 colors are deduplicated by their
complete six-palette signature, so colors equal at one time cannot accidentally
be linked at another. Slot 63 remains the isolated lift lamp color. Six 128-byte
palettes and a 20-byte level/time lookup reside in the SH-2 payload. The historical
BBZBankPalette label is the Day palette. BBZActivePalette and BBZTimePaletteState
use eight bytes to track palette ownership. The lift's phase-zero restoration
reads its four colors from the selected resident palette; later cycling phases
remain the source colors. The payload is 255,824 bytes, below the unchanged
258,048-byte limit.

StageFrame bits 28-29 carry the time index. The existing act identity, tile
animation, passage mask and lift phase fields retain their ownership. Only an
entry/time change uploads 64 palette words from SDRAM to CRAM; the atlas is still
loaded only on a TTZ/BBZ bank transition. No per-frame cartridge transfers are
introduced. Native RAM $FF86-$FF87 holds the active 0/2/4/6 time; $FF88-$FF8C holds
five menu choices. Both survive level reloads and initialize to Day on reset.

The source snapshot used by the earlier art export captured Morning colors.
The renderer now chooses the actual original Day palette for Day, as well as
the other source palettes for their respective times. Sprite pixel geometry is
unchanged. The palette/pixel tests compare against the original Chaotix labels,
including the native palette fade, independently of the generated 32X tables.

## Speed Slider resident objects

Speed Slider uses the original Chaotix 32X sprite shapes and RGB555 colors.
`artunc/SSZ Chaotix/Source.json` is the local, editable source contract; normal
builds do not depend on neighboring reference projects or emulator captures.
`tools/build_32x_ssz.py --import` explicitly refreshes that contract from the
reference material. The generated bank contains 188 models, including 95 public
poses, original springs, and shared scale variants. Four bridge fragments retain
the original bridge pixels and anchors.

The fixed cartridge bank at $3E0000 occupies 64,576 bytes (52,668 bytes currently
used). A level transition copies it into BGTexture's first 64,576 bytes. Its
model tables, 20 palettes and lossless RLE artwork all remain in SDRAM during
play. BGTexture's final 6,144 bytes retain the existing actor rotation caches.
No gameplay-frame cartridge artwork transfers are introduced.

SSZ objects own 32X palette slots 0-95. Colors are deduplicated by their complete
20-palette RGB555 signature, preserving distinct colors that happen to match at
one time. StageFrame bits 28-29 carry time; its act byte selects one of five
stages. Only a selection change writes these 96 palette words. Common rings,
monitors, spikes, shields and explosions share immutable slots
96-99, 106-115, 124-127, 136-145 and 147-158. The build allocates their 40
colors after reserving actual HUD/player colors; palette indices can move if
those sheets gain colors. Sonic owns 160-175, Tails owns 224-239, and the HUD
currently owns 116-123 and 240-255. Generated object-frame-report.json records
the exact common allocation, and the builder rejects overlapping/low slots.
Native terrain continues to own Mega Drive CRAM. Original SSZ sprites draw in front of native terrain; the original arch bitmap conditionally covers actors only while its source overlap flag is active.

During SSZ, the inactive 22,528-byte native terrain-mask workspace and the
11,908 unused bytes following packed SSZ artwork form a 34,436-byte decoded-pose
cache. Up to 64 immutable source images coexist; a full cache wraps and
invalidates its entries. The generated bank layout tracks the free tail as art
changes; neither cache can reach the actor rotation area. This avoids decoding
every component again just because another small sprite was drawn. Entry to SSZ invalidates the
cache; returning to BBZ reloads its terrain mask. Scale variants share the same
raw image and sample source rows instead of storing enlarged images. Swinging
rods use 17 inverse-scale buckets with a maximum quantization of 8/256; position
and gameplay geometry retain their native values. Opening lift gates shrink
using the original gate state sequence.

`tools/test_ssz_32x.py auto` / `pal` compare all 188 models, four parent flips and
all 20 palettes against source pixels, plus spring selectors, bank round trips
and the SSZ/BBZ wall-mask namespace separation. `perf-auto ACT MODE 2` and
`perf-pal ACT MODE 2` add two camera-relative shapes and a maximum ring-loss burst
to the live level with Sonic/Tails physics running. `placed-auto ACT MODE` and
`placed-pal ACT MODE` load dense original placement clusters through the real
object handler, including their gameplay callbacks/children and a 32-ring burst.
`placed-live-auto` / `placed-live-pal` leave the camera and full native parallax
active; the plain placed test fixes the view to retain the selected source area.
`children-auto MODE` / `children-pal MODE` exercise the real collapsing bridge
callback, its four falling source fragments, a live ring parasite and 32 rings,
with the full camera/parallax and player physics enabled.
Eight independent large shapes are an explicit overload diagnostic that exceeds
the source layouts: source parent origins peak at four in a viewport, five with
128-pixel margins (including invisible controller anchors). All timing checks
retain the existing 598/600 gameplay and at-most-one renderer-hold thresholds.

The complete renderer payload is 257,724 bytes, below the unchanged 258,048-byte
limit. Final Speed Slider source and busy-scene verification, including the
shipping hash, is recorded in generated/ssz-final-verification.json.

Amazing Arena uses resident stage bank 3 at ROM $0F0000. Its 64,576-byte slot
contains 32,572 packed bytes, including its original polygon kernel and arch
alpha. The inactive native-mask workspace and free bank tail provide 54,532
bytes for immutable decoded poses. Neither code nor artwork reads cartridge
data during gameplay. Stage transitions reload the bank and purge the slave's
instruction/data cache before executing its resident polygon code.

All 94 bitmap models preserve their original shapes and RGB555 signatures over
20 act/time palettes. AA owns slots 0-95; common objects and actor/HUD slots
listed above remain separate. Its three original flat polygon resources use
all 256 source sine phases. The arch's original 128x64 alpha supplies conditional
player occlusion. Shrink affects the primary actor body and separate tail; the
monitor/popup use the original Chaotix shrink icon with the existing monitor body.

The lossless pixel stream begins with format 0 (byte RLE) or 1 (16-byte local
color table and nibble-pair RLE). A cache miss expands locally in SDRAM. AA and
SSZ source checks independently compare every decoded source pixel and palette;
GPU tests cover each model with four flips, original palettes and mesh phases.
`tools/test_aa_32x.py effects-auto MODE` checks shrink and conditional arch
occlusion. `busy-auto ACT MODE fade` uses original placement clusters, live
camera/parallax, actual callbacks/children and 32 rings during power restoration.
Timing limits remain 598/600 updates and at most one held renderer frame.

AA/SSZ native tile rows gather two 64-word strips in VBlank staging RAM
$FFC700-$FFC7FF, below the existing Sonic graphics buffer at $FFC800. DMA
splits only at the native 512-pixel row boundary, preserving current RAM layout
exchanges and tile flips. The same staging area's first 128 bytes remain the
sequential animation-upload workspace; no interrupt can interleave these
VBlank users. Source-row verification compares both planes and all five acts.

Amazing Arena's editable 512-pixel periodic backgrounds additionally compile
into complete 256-byte native name-table rows. Acts 1-3 share 95,744 bytes
including row pointers below ROM $160000; acts 4-5 share 66,560 bytes between
the scenery archive and $3E0000. Each row uploads once, independent of camera X.
Unsupported edited layout dimensions retain the general row streamer.

The 44-byte native ROM-DMA helper occupies $FF9C00-$FF9C2B inside a reserved
128-byte region, between the animation atlas and placement state. It executes
from RAM while temporarily selecting 32X RV, preserves the previous DREQ control
bits and interrupt mask, and restores both before returning. Initial drawing
can run with interrupts enabled, so the helper masks interrupts during the
mapping change. These are native tile-map transfers; all 32X sprite art and
polygon code remain resident in SDRAM. Independent boundary tests compare
30,720 native tile words over all five acts and four DREQ control states.

Partially clipped unmasked byte sprites clip source pointers and destination
bounds together before using the same blitters as visible sprites. Fully or
partially visible unmasked byte images use four-pixel longword copies when
source, destination, row stride and width are four-byte aligned, and width is a
multiple of eight. The original byte/word paths handle every other alignment.
Zero-byte overwrite behavior and source geometry remain identical; this path
adds no buffers or palette ownership.
Odd alignment uses byte copies, while masked and scaled paths retain their
existing readers. `tools/test_32x_clipped.py auto` / `pal` exercise 282 resident
models, four flips, ten screen-edge/corner positions and original source colors.

AA's primary-only-ring collision metadata owns one byte at $FFF5A8. It resets
on level entry and on every non-AA candidate rebuild. The existing valid-motion
checks still apply. The primary player executes before all dynamic objects;
when every cached primary candidate is a ring and pickup delay is at least 90,
the collision pass cannot affect gameplay. Every mixed list and every partner
pass keeps its original first-overlap order. This adds no render-bank memory
and does not skip object physics, animation or drawing.

Amazing Arena release verification is recorded in
`generated/test-aa-release2-renderer-attestation.json`: 130/130 cases pass on
ROM SHA256 `9d59e0050e2e0a5601930c8db3984c0ceae2625c3ab2edbd8a5cd768814f214e`.
This includes all 40 NTSC act/time/paired-order busy cases, all ten PAL Day
act/order cases, original source/GPU/mesh/arch/shrink checks, collapsing pieces,
full-background/RV boundaries and all 66 Speed Slider renderer regressions.
The 598/600 update and at-most-one-held-frame limits are unchanged.

## Marina Madness resident rendering

The physical MM bank at ROM $1E5700 contains 45,188 meaningful bytes. Logical
banks 4 (morning/day/evening) and 5 (night) select the same ROM source and reload
only when the background variant changes. Original foreground objects use
palette slots 1-63. Original source background colors 96-111 map to independent
hardware slots 64-79, with the original RGB555 values and low priority so native
terrain remains visible. Common objects, Sonic, Tails and HUD ownership is unchanged.

Original command-F bands and the four automatically created Obj0094 layers are
precomposed in source painter order. The background is fixed on screen in the
original game: the objects add fixed offsets to the same camera target that the
draw list subtracts. Both day and night use four layers; the apparent fifth
allocation follows an RTS and is unreachable. Special-scene Obj01C4 is not a
regular Marina Madness background. Captured original framebuffers independently
verify 137,404 unobscured background pixels with zero mismatches.

At entry, the active lossless RLE stream passes through the inactive 22,528-byte
mask workspace and overwrites discarded compressed variant data in the resident
bank. Morning/day/evening use 85 distinct nonuniform byte rows (27,200 bytes);
uniform two-pixel patterns stay in the row table. Night retains the original
35,840-byte four-bit image. The shared PIC kernel occupies 548 bytes in the bank.
The protected runtime prefixes are 51,232 bytes by day and 59,872 at night,
leaving respectively 35,872 and 27,232 bytes for decoded object poses across the
mask workspace and free bank tail. Day restoration copies aligned longwords;
night uses nibble lookup tables. Both retain uniform-row paths. All code and
source pixels stay in SDRAM, and full backgrounds initialize only on transitions.

The shared mirrored-sprite workspace remains 4,096 bytes. A 256-byte small
partition retains rings while a separate 3,840-byte partition retains larger
objects. Sources above 3,840 bytes can still use the complete original 4,096-byte
workspace; overlapping cache keys are invalidated before either partition is
reused. Decoded-pose and shield changes invalidate both source keys. This avoids
rebuilding a large mirrored enemy between adjacent rings. The 179-entry common
model table keeps every ID; 32 empty models share one identical header, saving
372 bytes without changing their logical records or artwork.

`tools/test_mm_32x.py auto` and `pal` compare all 77 models, four flips, 20 palettes,
24 spring poses, both background variants, clipped dirty restoration, poisoned
cache tails and invalid-frame rejection. `tools/test_mm_backdrop_source.py`
compares original reference output. Busy tests retain 598/600 updates and at most
one held frame; graphics proofs alone do not establish full-speed gameplay.

Native MM resources are derived into seven audited ROM gaps by
`tools/build_mm_archive_packing.py`. Its `--verify-rom PATH` mode independently
resolves every relocated pointer and compares all packed data bytes. The same
build emits meaningful AA/SSZ/MM bank prefixes; copied trailing ROM data is scratch,
not initialized graphics. Cache allocations overwrite every byte before use.


MM native collision uses the shared profile tables. The 13 newly required
profiles preserve all 121 profiles already used by earlier levels. Editor
chunks keep their original IDs; derived runtime chunks put primary-top-solid
chunks in IDs 128-255 so empty ring-floor queries can exit early. If edits need
more than 128 chunks in either class, the compiler falls back to ordinary IDs
for every MM variant. The runtime geometry and both layouts remain lossless.

Native RAM $FF9F50-$FF9FF7 caches the shared broad-phase sizes expanded by the
two current actor heights; $FF9FF8 holds its height key and $FF9FFA its valid
byte. Loading MM chunks invalidates the cache, and rolling or other height
changes rebuild it. The builder falls back to the ordinary implementation if
the shared table grows beyond 42 shapes. Candidate order and spike rules are
unchanged. This region follows the MM motion state at $FF9F20-$FF9F4F and is
outside the resident animation atlas and placement flags.

The MM floor/wall sensors read the original S3K block flips and select each
actor's primary or secondary shared index once per query. Both foreground and
translated ship/background collision remain active. Lost rings have a separate
fixed-radius distance reader; its adjacent-tile query reuses the first chunk
lookup only while remaining within that chunk. Native equivalence checks cover
all shared shapes, flips, negative coordinates, background boundaries and ship
translations; no gameplay update or collision sample is omitted.

The MM candidate builder also maintains the existing primary-only-ring byte at
$FFF5A8. Like AA, a primary pass containing only rings is inert during the
90-update pickup delay. Mixed lists retain their exact first-overlap order,
and the partner and movement invalidation paths remain unchanged. The native
reference comparison checks pickup boundaries, mixed monitors/enemies/hazards,
teleports and both actors against the same pass with this shortcut disabled.

MM's display tails use a dedicated native pose queue with the same clipping,
priority bits, render flags, count limits and dirty-pair semantics as the shared
queue. It preserves A0/D7 and may clobber other scratch registers; only MM's
tail display functions and its projectile's final visibility check use it.
The native comparison exercises 512 edge, priority, model and dirty-state cases
against the retained general queue. No sprite pixels or physics are skipped.

For the supplied MM geometry, runtime chunks end below $FF6400. The optional
ring height-offset cache owns $FF6400-$FF6BFF: 1,024 primary shared indices
expanded to their 16-byte height-row offsets once during loading. It stores
no alternate collision shapes. If edits use chunk ID 200 or above, the build
disables this cache and keeps the original index lookup; chunk RAM retains
priority. The native floor oracle verifies the resident table against every
active stage's primary index and compares all signed distances afterward.

MM source lifetime checks use the original point rectangles, independently of
sprite visibility: normal bounds retain flyers if their origin or current point
is inside, other enemies use the current point, and gates use the larger outer
rectangle. The normal rectangle is cached at $FF9F41-$FF9F4D with a camera key;
$FF9F40 remains the trip sentinel. The 48-byte MM motion clear invalidates it.
The MM placement frontier uses a 64-pixel grid and filters unique enemies and
gates against their source spawn rectangle. Other tall levels keep their
128-pixel grid and the same per-frame mask cost. The mask occupies the tall
loader's unused v_opl_data+8 word; the S1 loader retains its separate use there.

The MM placement scan searches the sorted source X coordinates before checking
individual entries. It preserves source order, remembered-state bits, wrapped
intervals, and allocation failure/retry behavior. Its cached count owns the
unused tall-loader word v_opl_data+$A; no new global RAM is reserved. The
executor and MM candidate builder process four consecutive slots per loop
branch. Every object still executes once in order, with its original D7 slot
counter; frozen-player execution retains the original 32/96 split.

Normal builds audit all MM placements, debug objects and native oscillator
dependencies before omitting the unused S1 platform oscillator update in MM.
A new or changed object binding, debug reader, dynamic event or oscillator
reference conservatively restores that update. Other levels retain it. The
policy owns no runtime RAM and skips no player, object, physics or level timer
update. The controlled native comparison checks all gameplay RAM separately
from the unused oscillator buffer and renderer acknowledgements.

During simultaneous pickup protection, MM builds only non-ring broad-phase
information and marks both lists with the deferred count $FFFF. A primary
all-ring pass remains inert under the existing pickup-delay rule. Mixed lists,
timer expiry/clearing, or a partner needing contact processing use the original
complete exact scan; ordinary movement retains the original bounds and order.
AA retains its conservative visible-ring lists during the same protected case.
This adds no RAM, assets, hardware transfers, or skipped physics updates.

Marina Madness backdrop priority uses an explicit bit-15 XOR. Original Chaotix
runs its indexed bitmap in VDP mode `$81` (global priority inverted); the engine
uses `$01`. Source palette slots 96–111 map to hardware slots 64–79 with RGB555
unchanged and priority flipped, preserving the original native/32X composition.
`test_mm_backdrop_priority.py` compares complete original captured Day/Night
scenes, including native low/high-priority terrain. Copying the original high
bit unchanged would hide native terrain behind the sea and sky.

MM unique terrain art begins at VRAM $4460 after 547 shared tiles. The locVRAM
argument is explicitly grouped: asm68k binds its masks before an ungrouped
multiplication, which otherwise produces a CRAM command at this boundary.
`test_mm_vram_art.py` checks the emitted control command and every static tile
actually loaded into native VRAM, both on entry and after gameplay, across all
20 variants in NTSC/PAL. Animated slots remain covered by the scenery oracle.

MM234 keeps shared S3K metadata intact during partner pull. Its private X delta
uses $34.long only after origin coordinates stop being live; the Y delta uses
$32.word/$48.word. Subtype $2C, collision/status $28-$2B, and placement identity
$47 remain reserved. Live route tests check all eight original room copies,
including wrapped row aliases, completion masks and continued palette cycling.

## Checkpoints on the 32X

`artunc/Objects32X/Checkpoint.png` retains the supplied 32x48 sheet and alpha.
The 16x48 pole starts at Y-28 and ends at Y+20; a 16x16 orb starts at Y-44.
No pixels are stretched. Existing checkpoint activation, respawn identity,
32-tick twirl and save/restore logic remain native. Blue marks inactive posts;
the twirling child alternates red/yellow and settles red. The hybrid renderer
uses reserved common model IDs 13-17. Its larger render-only culling width
keeps the upper orb visible at the viewport edge without changing touch bounds.

The checkpoint views occupy 1,536 persistent raw bytes in boot-loaded
common SDRAM artwork. The blue orb and pole form one 16x64 primitive, so an
inactive post needs one component. The pole-only view aliases that same image
at byte offset 256; red and yellow orbs remain separate 16x16 images. No pixels
are duplicated for this optimization. These assets require no gameplay
cartridge reads or decode cache.
Common artwork now uses 46 RGB555 colors: the checkpoint adds slots 159 and
176-180 to existing common ownership for the supplied player/HUD palettes.
Bank colors 0-95, Sonic's allocated colors starting at 160, Tails 224-239 and
the actual HUD color slots remain reserved by their owners. The build allocator
recomputes ownership when those sheets change and rejects palette collisions.

To stay within the unchanged 258,048-byte renderer limit, the final four
explosion images (models 146-149) use the existing lossless resident RLE codec.
Their 6,082 raw bytes occupy a 1,684-byte aligned encoded range. All four
original images remain pixel-identical. `CommonRLEStart..CommonRLEEnd` bounds
their immutable encoded sources. `CommonRLEPixels` owns a separate 1,560-byte
resident decode buffer and one source key; generation rejects larger images.
The existing 2,304-byte `ShieldPixels` buffer keeps its own source key. Shield
animation and common effects never invalidate or overwrite each other's cache.
A new common decoded image still invalidates mirrored-image keys, because its
workspace address is reused for the next pose. Checkpoint artwork stays raw
and independent of both transient decoded-image workspaces.

Shield overlap masks retain their existing 384-byte aligned-row cache, keyed by the
source alpha and horizontal alignment. Two generated 96-byte row-bound tables
describe the supplied alternating opaque runs; generation checks every alpha
pixel before enabling this shortcut. Edited arbitrary alpha uses the original
mask reader instead. These tables and the mask cache remain inside the
unchanged 258,048-byte resident renderer budget; they perform no cartridge
reads during gameplay.

`test_checkpoint_32x.py` verifies the supplied colors and shapes in all six
zones, four flips, clipped orb/pole bounds, and shield/explosion isolation.
Its stress fixture adds a real visible checkpoint to original dense MM objects
and a real 32-ring burst; packet and native visibility coverage are asserted.
An optional final busy-test argument of 1 also starts a normal monitor
ExplosionItem animation and requires all eight submitted poses, including
resident RLE frames 143-149. Existing timing limits apply to that case too.
`test_checkpoint_32x_gameplay.py` independently checks activation, twirling,
checkpoint identities, respawn data and reactivation in either direction.


## Chaotix Techno Tower

The original Chaotix attraction uses zone 6 and resident object bank 6. The
Crackers stage remains zone 0 as Legacy Tower. See [CTTZ.md](CTTZ.md) for
native scenery, original RGB555 palette ownership, transition pointer ABI,
62,472-byte bank, 24,632-byte decoded cache, continuous platform scaling and
validation. Stage selection transfers the bank's linked cartridge pointer
through COMM4/COMM6 only before gameplay publication; ordinary frame packets
resume ownership of those words immediately afterwards. All gameplay image
reads are from SDRAM. The current full renderer payload is 257,808/258,048 bytes.


## World Entrance

World Entrance uses zone 8 and resident object bank 8. See [WORLD.md](WORLD.md)
for roulette progression, palette and SDRAM ownership, native scenery, and
lossless ROM packing. Sonic & Tails remains the startup default.


## Spring-pose rendering

Spring gameplay retains the native Legacy Tower/GHZ/Botanic artwork and the
207 original 32X spring selectors in the later attractions. The new render
fast paths do not alter their shapes, colors, map identities or source
subtypes. Player spring poses also retain every original opaque pixel.

The reserved final longword (+12) of the SH2 player-frame descriptor now
points to resident row views only for Sonic frame 64 and Tails frames 89/90.
All other frames retain zero. Each row has destination-left, signed source
delta and count bytes; normal and mirrored views are consecutive. Fully
transparent rows retain their original full-width zero draw, avoiding a
per-row empty test. Rows omit only transparent outside margins, preserving
interior holes and the original full dirty bounds.

Only fully visible, upright, ordinary-size, non-vertically-flipped images
use these views. Original nonzero angles explicitly fall back, including
BBZ cached rotations which subsequently enter the flat blitter. The old
DrawWork+12 source-U value is consumed at flat entry and reused as the row
cursor. It is reloaded each row because checker spans use r12 as scratch.
No global workspace or decoded player-cache allocation is added.

Unmasked mirrored flat spans copy reverse source word pairs, with a carried
byte for even source pointers. The overwrite window preserves transparent
bytes. TTZ texture restoration separately recognizes rectangles that stay
within the same 192-byte horizontal period on every row; those rectangles
use a regular 16-byte copy plus a word tail. Wrapped rectangles retain the
periodic path. Source row stride is 192 and framebuffer row stride is 512.

Lossless RLE for common explosion frames 143-149 funds these resident tables
and code. The dedicated CommonRLEPixels allocation remains 1,560 bytes; the
maximum decoded image and palette ownership are unchanged. No gameplay
cartridge image transfers or new RAM buffers are introduced. The assembled
renderer remains checked against the original 258,048-byte cap.

The spring row-view proof compares the complete displayed indexed frame
and all palette words against the unchanged shader for both leaders, all
four flips, clipping, cached rotations, and decoded half/double-size modes.
The TTZ rectangle unit checks both wrapped and non-wrapped copies, negative
coordinates, edge clipping and untouched pixels. Supplied-PNG explosion
checks cover all eight images, flips, alignments and clipping. Busy tests
retain real callbacks, visible paired actors, four springs and 32 lost rings
with the unchanged 598/600 and single-held-frame timing limits.

Spring launch busy fixtures keep the first 32 ring-burst frames neutral.
They then apply normal Right input for frames 32-91 and release it, so the
follower can leave the four spring heads with its normal AI. Isolated Island
remains neutral throughout: its opening route otherwise separates the
companion offscreen. Resident fixtures are neutral. All 600 measured frames
retain normal physics, AI and scrolling; both submitted and decoded bodies
must remain visible for at least 598 frames. Left-facing Legacy cases also
verify both H-flipped body packets throughout the first 16 burst frames.
