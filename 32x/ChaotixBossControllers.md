# Native Chaotix boss controllers

The four zone controllers retain the original source state tables, animations,
compound descriptions, collision calls and timings. Original 64-byte records
occupy +8 within ordinary 74-byte native object slots. The native source pool
keeps original next/previous links; deletion unlinks records before a slot can
be reused by a native explosion. Original source explosions and freed animals
reuse existing engine equivalents.

Metal Sonic Kai uses its separate original controller beginning at $8937F4,
not the weaponized selector's $8BA896 table. The standalone encounter starts
at the original main fight after its introductory cutscene. Its three-stage
attacks, multipart vulnerable/harmful hitboxes, source particles, health, and
original defeat state machine remain source code. Its original square-corner, plane and camera calculations
remain source code; native player containment and landing adapt that geometry
to this engine's controls. Held actors bypass containment during the escape.

Kai has two cameras: the source MD foreground camera remains in
CB_CameraProxy, while source cam_x_target/cam_y_target use the native player
camera. Synchronization deliberately preserves the separate MD position for
Kai. The source field renderer uses specialized SH2 mode $0B; its faithful
rendering is a separate rendering requirement, and native containment tests do
not establish that requirement.

## RAM ownership

All addresses are encounter-exclusive during gameplay:

- $9E80–$9EFF: original boss work. Kai's corners/angle/planes use offsets
  $00–$17, RAM compound pointer $62, and field actor pointer $64.
- $A240–$A25F: native player pointers, source flags, list heads/tail,
  original MD fade state, bridge counter and raster callback.
- $A260–$A270: integration-owned independent Kai MD foreground tracking.
- $A280–$A2FF: original-layout player and partner proxies.
- $A340–$A37F and $A380–$A3BF: original-layout foreground/background cameras.
- $6000–$7B7F: writable original-ID chunks for selector/Kai scenery queries.
  Native compact collision chunks remain a distinct representation. Source
  edits update both representations using explicit block/chunk remap tables.

Renderer palette, geometry and SDRAM ownership are documented by the renderer.
Source chunk decompression occurs at transition/construction time. It is not a
per-frame cartridge-art transfer.

## Checks recorded

`test_chaotix_boss_native.py` passed against candidate SHA256
`d77bc17dee8932ede81079a2f535745fa5f673266ac5ef25e19d23564ce7756f`:
96 native actor import/commit cases, six camera field round trips, two exact
source chunk decompressions, and 512 coupled source/native chunk edits.
Transition-only Kosinski decompression waits for completion independently of
the unchanged gameplay timing thresholds.

`test_chaotix_kai_containment.py` passed 18 native containment/landing cases:
both actor slots, four boundaries, held/disabled actors, and three rotated
floor angles. It executes the implementation verbatim in test RAM against the
candidate's real sine/player/landing routines. It caught and corrected the
original field angle's word/low-byte offset. These are functional adapter
checks; they do not establish integrated fight correctness, visuals, or NTSC
speed. Integrated gameplay, visual and timing reports are separate.


## Original specialized SH2 effects

Kai mode $0B uses the original command $16 sector/quad/depth tables and Q8
projection, resident in the Kai bank. An instrumented original SH2 raster
callback captured 1,280 quads across eight angles/anchor/scale cases; all colors
and integer vertices matched the port. Report: kai-field-original-projection.json.
This proves geometry arithmetic, not integrated raster layering or timing.

Mode5 is original pixel debris, not an invented visibility mask. Its compact
2,048-entry pool preserves origin, color, angle, lifetime, acceleration and age;
the original derived B coefficient removes redundant storage. Stable compaction
preserves particle birth/draw order. The slave owns RNG/spawn/update and renders
the full-screen front overlay after the master object barrier. Pool ownership
reserves 16 KiB of the transition-mask workspace only while particles live;
decoded-pose cache controls switch to the remaining 6 KiB plus resident bank tail.
No frame-time cartridge artwork transfers are added.

Build check: standalone dissolve pipeline/helpers assemble with zero errors.
Functional checks: exact original RNG initial 224 bytes and 32 outputs; 99/99
captured source B coefficients; 2,048 packed-state round trips; actual SH2 native
position helper 144/144 integer results. The exploratory original particle
raster-capture fixture did not reach either logger and remains unresolved; it
is not counted as passing. Integrated debris visuals/gameplay and NTSC timing
must be reported separately by the bank/integration checks.


## Integrated gameplay findings

On candidate22209bbea16652f7c7c7140cb304d7a46cf2664ab8bc0ba15d10f8ca2fd042e9:
- BBZ: eight actual damage events, source defeat and hub return. The captured
  partner releases before the transition; native control locks are clear.
  Capture is original behavior and can put the follower above the camera.
- Selector: five original placed attraction icons are required. Their source
  kind110/class0400..0408 records and embedded RAM-pointer table are relocated;
  exact existing World native MD maps render their original MD art. Actual
  roulette contacts clear all five original pointers and request Kai.
- Kai: all three original bodies reach negative health through real player
  collision windows, then original defeat returns to the hub. Negative source
  hitbox lifetime is active; positive values are cooldown. The guided fixture
  observes both without editing boss health, phases or cooldowns.

Source camera bounds commit both native target/current limits. Otherwise native
DynamicLevelEvents undoes CTTZ's original camera-limit movement and permanently
blocks its damage gate. CTTZ's eight-hit defeat passed after this correction.

Specialized render hooks must recover the saved framebuffer origin from KState0;
EggSpecial has already repurposed live R3 before dispatch. Final integrated field
pixels and busy NTSC evidence remain separate from these gameplay findings.

## Character and busy-case validation update

Candidate1294fd9cfb21178183e8efb8e2a5aedb64ea94983b6972cb01d77a88d6b605c7
passes guided BBZ fights for modes0,1,2,3,4,5, including eight original hits,
partner capture/release where applicable, and cleared control locks. Solo BBZ
uses an empty failed grab to advance the original attack cycle when there is
no partner; paired behavior is unchanged. The separate b11d character matrix
passes the other26 cases: AA's legacy modes and four placeholder identities,
Kai's six legacy modes, selector solo/swapped leaders, Tails/Knuckles solo SSZ
and CTTZ, and actual AA contact death/retry or partner takeover. These fixtures
move player representations coherently but never edit boss health/phases.

SSZ's original conveyor can carry a player two pixels past the native right
boundary, repeatedly erasing inward acceleration on the next native update.
The encounter-specific carry clamp retains velocity/inertia and original CCR.
Actual600-frame right/left controls pass for modes1 and3 (X392 to112); the
144-case actual-CPU carry contract check also passes.

Full-speed acceptance is still failing and must not be inferred from those
functional passes. Busy AA and Kai cases on b11d, and selector on1294fd9, have
real32-ring bursts and excessive presentation holds. Selector records3302
video frames,3201 updates,2967 presentations,335 held frames, longest hold86.
Its ordinary roulette phases remain one-to-one, while burst and defeat phases
fail. Thresholds were not relaxed. Exact Kai field projection is proven for
1280 source quads; the integrated field raster still differs on291 original
opaque edge pixels and is not an exact visual pass.


## Exact Kai field raster

The resident field now runs relocated original SH2 Q8 edge walking and viewport
clipping, with original reciprocal values. Only the span output maps the original
color to its resident CLUT slot and divides rows between the two CPUs. The source
flag$10 backface test is preserved correctly: modeB flag$02 skips that rejection.
The871731 visual candidate passed12596 original opaque pixels and48844 original
transparent pixels, with zero color differences or extra opaque pixels. The older
291-edge mismatch above describes the superseded generic Q16 raster.

Palette updates now coalesce until CB_EndFrame, which flushes after camera/player
commits. The start-of-pass overflow flush remains. QueuePalette's old fallthrough
repeated a160-entry pending scan after every original source palette call; removing
that fallthrough retains the final original colors in the same frame. Busy timing
must be repeated on the snapshot containing this change and corrected CPU clipping.

## Exact boss ring floor fast path

Boss encounters2..7 use a fixed-radius primary-plane floor solver derived from
the existing MM ring solver. It retains native chunk words, primary collision
indices, H/V flips, signed heights, adjacent-block rules and AA's extended Y rows.
Nonplayer rings always use the primary plane in the original native solver;
player primary/secondary selection is unchanged. No new RAM or art bank is used.
On fdec0030 the actual68000 parity fixture passed114688 comparisons:8192 world
coordinates in each of six arenas plus65536 synthetic shape/flip/column/height
phase cases. D7/A5/A6 remain unchanged. This parity proof is independent from
performance acceptance, which still fails in the recorded busy AA/selector cases.

## Debris loop optimization

The Tick loop now holds its exact four dirty extrema in registers and writes the
header once after the stable particle pass. Its inline integer position math
reuses the already decoded packed state. Source capacity2048, RNG, birth order,
trajectory, lifetime, viewport culling and particle draw order remain unchanged.
The independent actualSH2 trajectory oracle passes144 cases and verifies all four
persistent extrema registers. Integrated pixel and busy timing checks must use
the rebuilt banks before claiming acceptance.

## Hurt adapter contract

Rejected contacts retain the original immediate commits of both pending player
proxies, but save only A1 while checking inactive actors, existing hurt/death,
flashing and invincibility. The full register save remains for real damage.
On137d7f74, an independently assembled pre-optimization adapter and the new entry
produced identical native RAM, all15 registers and CCR in14 actual68000 cases.
The comparison excludes only caller stack bytes and the explicit oracle selector.
Both proxies cover inactive/hurt/dying/flashing/invincible actors, real damage and
zero rings. A primary real hit allocated RingLoss; its zero-ring case entered
native death. This contract test does not prove busy NTSC timing, which still
fails in the separately recorded137d7f74 AA/selector fights.

## Unambiguous mesh wire proof

On28ef6ac5, the actual two-CPU fixture compares the new C201 color metadata /
C42A mesh selector against an independently assembled legacy C001 / C700 packet
sender. All13 original CTTZ and5 selector catalogs pass11 poses each, including
XYZ rotations,180-degree mirrors and all viewport edges. Colors2/3/34/255 cover
792 cases and56770560 framebuffer comparisons, with complete CLUT equality and
visible support in both CPU bands. Color34 draws its original black through an
explicit mesh selector rather than being mistaken for a viewport command.

Source color255 is naturally unmapped/transparent. Its full-byte wire test uses
an in-memory ROM-only map entry to the existing visible color3, making geometry
comparisons nonvacuous; this changes no shipping asset or palette. Six additional
unmodified-map cases match legacy transparent color0. The fixture disables frame
discard only for stationary pixels and does not establish a timing pass.

## Native palette and transfer investigations (2026-11-21)

The sparse `CB_FlushPalette` scan preserves ascending source-color records and pending-bit ownership while skipping empty pending bytes. The actual68000 oracle compares the previous full160-index scan with the optimized implementation: **1,464 cases passed** on immutable `boss-guard-oddx` (SHA256 `20e461f7192cb51ee83036e4f068d14e7dcacb866de9cc9ea87c104cd6f51cb6`). Coverage includes all160 valid source indices in all6 banks, random pending masks, and starting capacities0/1/64/120/126/127/128. It compares palette/pending bytes, object packets, dirty-pair bits, counts, registers and CCR. The oracle caught an early-capacity-return X-flag difference; the production fix retains the original LSR on set bits. Report: `32x/generated/test-boss-sparse-palette.json`.

Isolated HV measurements show a one-color flush ending at VC$05 rather than$1B from the same start (~1.4ms saved); a dense52-color example saved about12 scanlines. This function measurement does not establish full-scene NTSC performance.

Transfer diagnostics leave shipping boss policy on acknowledged pairs. Separate ROM-only variants exercised indexed pairs and DMA/FIFO; **64 successful randomized transactions per variant** matched all active six-byte `ObjectCommitted` records, zero pair padding, and the renderer's filtered `ObjectFrame` snapshot. Tests include zero/odd/count-changing packets and real completed-frame handoffs. However, a deliberately incomplete DMA/FIFO transaction (128 advertised records, four words sent, then abort) did **not** reach its terminal acknowledgement. Adding one, then two separated read-only COMM polling addresses did not repair the observed stall. Partial-abort and subsequent recovery therefore remain failed/unverified, and FIFO is not approved for use.

Current upstream PicoDrive additionally returns the FIFO EMPTY bit set on every SH2 DREQ-control read (`pico/32x/memory.c`, case06), so that bit cannot support a meaningful manual-drain diagnostic in this core without another availability mechanism. This is an emulator observation, not a claim about hardware. DMA control, partial-transfer cancellation and the possibility of a DMA-induced CPU sleep remain under investigation.

Live SSZ transfer-only experiments also failed the unchanged timing thresholds: indexed delta349 updates/250 presentations and FIFO558/42 across600 video frames. The current boss dirty recorder marks all pair bits, so the indexed experiment has no static-pair savings. The frame scheduler and full-scene synchronization remain independent blockers; successful packet transfer does not demonstrate full-speed gameplay.

## RAM-resident native queue diagnostic

`tools/hot_boss_queue.py` reassembles1,008 bytes of selected native queue code into live-only `FF7C00..FF7FEF`. The four source sections are first reassembled at their original pinned ROM addresses and compared byte-for-byte before relocation. External far branches use equivalent jumps/calls. A guarded entry preserves CCR and the displaced original instruction; the fixture installs the blob only after120 settled live frames, then writes its activation magic at `FF7BF8` last. The normal release does not install or execute this overlay.

On immutable20e461f7, actual68000 parity passed **520 SSZ +440 CTTZ cases** using real actor records, original polygon topology, sprite flips/scales, visible/hidden flags and capacities0/120/127/128. Packet bytes, geometry scratch effects, dirty state, all GPRs and CCR matched the ROM path. Live600-frame tests also confirmed that the installed code remained intact.

The hoped-for emulator speed gain did not occur: every one of960 same-state comparisons had equal old/hot vertical-counter duration. Strict SSZ remained345 updates/255 presentations and CTTZ587/9; the overlay is **not adopted**. Reports are `32x/generated/test-boss-hot-queue-3.json`, `test-boss-hot-queue-5.json`, and the clearly marked `TEMPfolder/boss-hot-queue-live-*-20e.json` diagnostics. The compact hot HV probe uses only `FF7B80..FF7BDF`; the older7C00 history buffer must never be combined with the overlay.

## Ordinary BBZ synchronization and emulator idle rewriting

The full unchanged player regression failed BBZ with both source objects present: GiantReward and BBZFadeWall. Removing either one independently made all five zones and201,672 pixel checks pass, but object removal was localization only and is not a proposed fix. A state save alone also made the next motion check pass. Upstream [PicoDrive state saving](https://github.com/libretro/picodrive/blob/master/pico/state.c) removes and reinitializes68000 idle-detection patches; [SekInitIdleDet](https://github.com/libretro/picodrive/blob/master/pico/sek.c) restarts a360-frame detection grace period. Consequently save/load-based instrumentation could mask this fault.

A one-shot **native68000 read** observed the live cartridge words without any state save or load: WaitForVBla's branch had changed from`66FA` to Pico's`71FA` pseudo-opcode; WaitForZ80 remained unchanged. The full two-object scene still failed during this observation.

Matched ROM-only controls then redirected the same public WaitForVBla entry to otherwise identical routines in unused ROM padding, with correctly regenerated checksums. The short-branch control was again observed changing`66FA→71FA` and failed the original phase assertion. The word-branch control remained`6600` and passed the full five-zone regression and201,672 source-pixel checks with both objects retained. Neither control disabled global idle detection, removed rendering work, saved/loaded state, or relaxed an assertion. Reports: `TEMPfolder/player-sync-vblank-short.json` and`player-sync-vblank-word.json`.

The production source now uses`bne.w` in WaitForVBla to retain real flag polling and prevent this specific short-loop rewrite. The unsuccessful shared MasterReadCommand polling experiment was removed. Source-built verification is tracked separately from the matched diagnostic evidence above; no diagnostic wrapper is intended to ship.

Source-built verification completed on `boss-vblank-word` SHA256`eab6893ec63ed9af6be0b5026ac5893a06b59a856beace47b8fc6a70417c021b`: the full five-zone source-pixel regression passed, and BBZ's exact Sonic/Tails/native-marker phase and alternation assertions passed for **1,200 continuous video frames** with both objects retained. This long window makes no state saves/loads or WDT injections and exceeds the360-frame idle-detection grace. The other four zones' ordinary motion checks and201,672 static source-pixel checks also passed. Report: `TEMPfolder/test-bbz-long-motion-eab.json`. Boss busy-case performance remains a separate required result.
