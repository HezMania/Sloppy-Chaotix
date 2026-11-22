# Combi Catcher first playable pass

The default is now solo Sonic. In World Entrance, stand under the catcher and press Down. Left/Right selects Tails, Knuckles, Mighty, Vector, Charmy or Espio; B or C confirms and A cancels. The selected name uses the existing Crackers menu font. All six prizes use the existing Sonic artwork inside the machine. The original Chaotix machine/claw sprites and RGB555 palette programs remain on the 32X.

The claw aligns with the selected prize, lowers, closes, lifts, travels to Sonic and sets down the partner. Delivery uses the ordinary hub reload to install the resident actor bank, then resumes at the delivery position. Tails and Knuckles are their existing playable implementations. The other four retain their selected identity in persistent state and use Sonic physics/artwork. A transfers control between partners without teleporting them. The current first pass acquires a partner for solo Sonic; it does not replace an already accompanying partner.

## Palette and memory ownership

No new per-frame artwork transfers were added. Normal 68000 pose-ID lookups are small ROM tables; all sprite pixels and render palettes used during gameplay reside in SDRAM.

* World bank: 53,616 resident bytes, 187 original Chaotix palette signatures, 79 public models and a 33,488-byte decoded cache. The Sonic prize and existing-font labels use protected actor/HUD palette indices. Transparent padding makes the 29-pixel-wide Sonic preview a 30-pixel source without altering any visible pixels.
* Additional cartridge-only party metadata: 11,060 bytes, within the native code/archive gap before $15B100. Secondary Sonic reuses the immutable 23,738-byte Sonic compressed stream; transition loading copies it into the existing 26,387-byte Tails pixel region. No additional SDRAM is allocated.
* Secondary descriptors use the existing 139-entry table. The clone pose-cache buckets require 7,992 of the existing 10,400 bytes. The separate Tails tail-effect lookup is zeroed for clone banks, preventing those full-size poses from entering the small tail-effect cache. Normal/real-Tails loading restores the original descriptors, pixels, offsets, tail lookup and life art.
* With a caught Knuckles, the primary bank contains Knuckles and the secondary bank contains Sonic. Their physical renderer tags remain stable throughout actor callbacks. Real-Tails tests at the shared movement/animation boundary are separate from renderer identity; no temporary global player-mode or object-tag mutations are needed.
* Knuckles/Sonic share exact matching stable colors; otherwise unused Tails CLUT entries hold missing Sonic colors. Protected common-object and supplied Knuckles HUD colors remain owned by their existing users. The secondary life art and signpost portrait are the existing Sonic defaults. MM2 has an exact combined dry/wet plan, with fixed actor/HUD/native terrain colors; other dry indices may be relocated through its existing lookup. Stable wet colors are allocated before colors that do not require reversible cache tinting. No quantization is used.
* Shared SH2 payload: 258,032 bytes of the existing 258,048-byte budget. Tails unpacking rounds odd pixel counts up, matching the Sonic stream format. Marina Madness's resident cartridge bank moves from $1E5700 to $1E5D00 to accommodate the larger World bank; packing retains 562 free bytes and verifies its owner file.

## Selected tests and results

All four groups were authorized. Final ROM SHA-256: `bf4b5ffe72feb9800b10c9cb67ba9de006e67907ff09b31ee37f7fd4394c73b3`; checksum `$45BE`.

1. **Build/resources:** full `build32x.bat`, native assembly (zero errors), independent ROM size/checksum, aligned transition lists, actor-cache capacities, exact palette plans and World/MM archive boundaries. The existing zero-length Island_RasterFine4 include warning remains.
2. **Visuals:** all six named Sonic previews, original claw stages and delivery captures; actual displayed 32X World output across 1,387 cases and 3,118,846 opaque pixel checks, including 680 independent original thumbnail scale/flip cases and decoded-source/cache-canary checks. Live HUD checks covered 123,904 pixels. Combined Sonic/Knuckles sprites matched all 1,282 original opaque source pixels dry/wet and 10,256 moving-waterline pixel checks in each of four MM2 times of day.
3. **Gameplay:** fresh boot/reset solo start; cancellation/re-entry; selecting and delivering each of six partners; all seven delivery states; both directions of leader swap; following and stage transitions; 25 hub attraction/act round trips and progression isolation; 50 existing native leader-swap/interaction cases; ordinary stage HUD/timer restoration. These are targeted checks, not every existing object in every ported stage.
4. **NTSC:** each caught pairing ran a 600-frame GHZ movement window at 600 native updates/600 presentations/no holds. Caught Knuckles and a clone also traversed real CTTZ curves with either leader: four 600/600 windows, zero holds, 433–518 grounded curve frames each. The catcher with six prizes and 32 scattered rings measured 599/600 updates and presentations with one single-frame hold. The ordinary two-player hub plus 32 lost rings measured 600/600, zero holds, with synchronized submissions and decoded visibility in every sample. Existing >=598 update/presentation and <=1 hold thresholds were not changed; no two-frame hold was observed in these cases.

Initial integration failures (actor identity conflated with renderer tags, a stale tail-effect lookup, and odd-width preview alignment) were corrected before the final runs. The progression probe was moved into an always-executed system slot so it can inspect transactions during frozen frames. The water oracle now compares original opaque sprite pixels, rather than background changes inside a sprite's dirty rectangle; all source-color assertions remain exact.

Tests used PicoDrive libretro in NTSC mode. Interactive Fusion/ares, physical hardware and PAL were not verified. Structured evidence is in `generated/combi-catcher-verification.json`; repeatable fixtures are `tools/test_combi_catcher.py`, `tools/test_combi_water.py` and `tools/verify_combi_release.py`.

## Original-style catcher sweep, randomization and music — current revision

The catcher now sweeps automatically at the original four pixels per update, reversing at the ends of its six-slot tray. Hold Left/Right to steer its direction. B/C requests a grab; it stops at the next aligned prize position before lowering and closing. A cancels. Each entry/re-entry shuffles the six supported partner identities without duplicates, using the existing PRNG mixed with entry timing. The displayed existing-font name identifies the Sonic placeholder under the claw. Delivery uses that slot's shuffled identity, rather than its old fixed slot number. Tails and Knuckles remain their real playable versions after delivery; the other four remain Sonic clones.

The original seven cord images were already resident. The cord now selects those original inverse-scale images using the source Y thresholds `$4C,$5C,$7C,$90,$A0,$BC`; the grab/delivery motion traverses the first four phases instead of leaving the idle 16px cord disconnected from a lowered claw. The original topmount remains stationary as in its source handler. Existing claw and preview shapes/RGB555 colors are unchanged.

The music is Chaotix's **Nice Meeting You**, the `MUSIC_1D` cue called by the original catcher controller at `loc_8A931A`. The earlier investigation initially identified Combination, but that is a separate selection-screen cue and is not the track in this build. Nice Meeting You plays while this engine's catcher is active; cancellation and the delivery reload restore the correct World Entrance time-of-day theme. This earlier cue start is an adaptation to the engine's shorter six-prize sequence, not a claim of exact original cinematic timing.

The source FM1–5/PSG1–3 streams and voices are retained in the existing S3K arrangement. FM6 is omitted to retain the established DAC percussion channel; PWM attacks are mapped to original Sonic1/2 drum samples (this score uses Sonic2 kick/snare/high-clap/low-clap). A source PWM channel intentionally stops; the converter now computes the loop period from looping channels so that a silent/finished channel cannot incorrectly stop the other drums. The percussion has a120-tick prefix and a768-tick repeating sequence.

The source reference is `chaotix-master/src/main.asm`: claw movement/alignment `sub_8A8B5C`, original random two-prize swaps `loc_8A93C0`, cord phase selection `loc_8A8860`, and music `loc_8A931A`; the imported score is byte-identical to `src/sound/music/nice_meeting_you.asm`. This port uses a shuffled six-partner tray and the existing short delivery/reload. The original nine-slot roster, complete camera/curtain cinematic and every original sound effect are not implemented by this revision.

### Memory ownership

World-local `$FFFF9FB4..$FFFF9FB9` stores six shuffled identity bytes; `$FFFF9FBA..$FFFF9FBB` stores sweep velocity; `$FFFF9FBC..$FFFF9FBD` stores the pending grab flag. These bytes are inside the existing cleared World machine-state range. No additional SDRAM, graphics, palette ownership, decoded-cache capacity or per-frame artwork transfers were added. Native behavior helpers occupy the existing extension gap, and the Combi actor metadata remains aligned before the MM archive.

Music slot `$9B` occupies `$964B5..$96805` (848 bytes) after the existing Egg Barrier track, before the fixed SEGA PCM bank. Existing music data, DAC samples, Egg Barrier music and SEGA PCM are byte-unchanged. The Z80 music end marker, bank/pointer lists and 68000 command map include the new slot. Music restoration recognizes only a valid, aligned, active catcher object; stale machine-state bytes from another zone cannot be dereferenced as an odd pointer during entry.

### Selected tests

Only groups1/2/3 were selected. Native assembly passed with zero errors; the existing empty Island_RasterFine4 include warning remains. Sound build, independent ROM size/checksum, exact source-score copy, music/sample boundaries, unchanged existing sound data/32X assets/SH2 payload, aligned resident actor metadata and extension/archive boundaries passed.

Six live gameplay cases delivered all six identities through controller-timed grabs, using multiple shuffled permutations. Cases span all four times of day and verify automatic four-pixel movement, both boundary reversals, held steering, slot alignment, four original cord phases, all seven subsequent grab/delivery states, cancellation/re-entry, the actual Tails/Knuckles or clone bank, leader swap, stage transition and correct hub-theme restoration. Captured claw/cord/prize images were reviewed against the source artwork and source movement/phase constants.

The real S3K Z80 music check observed two complete768-tick percussion loops,49 melody stream positions, audible PCM output and only the four expected original Sonic2 drum samples. Twenty ring-sound requests preserved the protected melody channels and music continued afterward. The sound diagnostic uses checked unused native padding at `$9FF00` only in its temporary instrumented image; the published ROM is uninstrumented.

NTSC busy/player/object/HUD/ring-loss/slope timing was **not selected and was not run**. The sound-effect interruption check is an audio check, not a gameplay timing benchmark. Tests used NTSC PicoDrive; interactive Fusion/ares, hardware and PAL remain unverified. Current evidence: `generated/combi-original-verification.json`; fixtures: `tools/test_combi_original.py` and `tools/test_combi_original_music.py`. The earlier fixed-menu/timing results above describe older revisions.

ROM SHA-256: `59700d847fcf27b8868e2f749eb0b997c7579fdd5bc88a3680fdf4a0383657e7`; checksum `$9EFD`.

The unchanged World graphics bank is now located at `$1D8AB0` (previously `$1D8AB8`) because native code preceding it became eight bytes shorter. Its assembler-resolved references, four-byte alignment and boundary before the fixed MM bank were verified; all graphics bytes match the previous bank exactly.

## Follower replacement and lower prize bay — current revision

The catcher now accepts a healthy grounded leader with or without a follower. Down activates it near the machine. The active leader is retained, including after an A-button leader swap or surviving-partner takeover. The six shuffled prizes exclude that leader's identity. Sonic can be caught when another character leads. Tails and Knuckles use their existing playable implementations; Mighty, Vector, Charmy and Espio remain Sonic clones. Cancelling while choosing preserves the existing pair. Once a grab is committed, the previous follower leaves and the delivered character becomes the new follower on the normal hub reload.

The scripted camera pans down 144 pixels. Prize centers are at Y341 (feet Y360); the claw sweeps at Y192, descends to Y306 to grab, lifts to Y192, then returns with the camera before delivery. The original seven cord phases remain resident. Character-name objects are no longer spawned; the unused existing font assets remain in the bank to preserve its model numbering. This is a six-prize adaptation; it does not reproduce the original nine-character tray, pedestal staging, curtains or every retail cinematic/sound effect.

### Palette and memory ownership

Persistent `$FFFFFFE3` (`v_combi_leader`, formerly an unused credits-cheat byte) stores the configured leader species plus one; zero preserves legacy options-menu pairings. `$FFFFFFF6` still stores the follower identity, with 7 representing Sonic. Actual renderer tags distinguish physical actors from leader/follower roles. World-local `$FFFF9FC0..$FFFF9FC3` holds the parked follower coordinates and `$FFFF9FC4` the active leader species. All remain inside existing cleared state ranges.

Sonic preview pixels use stable World CLUT slots 220–223 for four blue shades and the existing shared Sonic/Tails red shades at 234–235. Six constant palette records preserve the exact existing RGB555 colors even when Knuckles owns the primary actor bank. World bank size is 53,676 bytes, leaving 33,428 bytes of combined decode cache. The secondary clone cache remains 7,992 bytes; its transition metadata remains 11,060 bytes. No per-frame artwork transfers or new SDRAM allocation were introduced.

A character-bank transition now invalidates the resident level-art palette owner once, allowing the normal transition path to reload its palette program and hardware CLUT. This fixes stale Sonic colors when acquiring/starting with Knuckles in the same hub. The secondary transition lists also restore Knuckles' compressed pose overflow after their cache clear. Runtime graphics remain resident throughout the catcher animation and normal gameplay.

### Selected checks

Only test groups 1, 2 and 3 were selected. The final evidence is `generated/combi-replacement-verification.json`. Build/resource checks include native and SH2 assembly, ROM checksum, exact stable preview colors, actor cache and World/MM boundaries, and unchanged music/sample regions. The existing zero-length Island_RasterFine4 include warning remains.

Live PicoDrive cases cover 24 solo acquisitions (six outcomes across all four times of day), 42 ordered leader/follower combinations, and six manually swapped leaders. They check cancellation preserves the existing pair, shuffled eligibility excludes the leader, automatic sweep/reversals, controller-timed stops, all grab/delivery stages, seven cord phases, camera return, leader swap after delivery, stage transitions and music restoration. Visual captures were reviewed against the attached video for the lower bay, claw travel, cord, delivery, absence of names and Knuckles/preview colors. The original Nice Meeting You track was checked over two complete 768-tick percussion loops and 20 ring-sound interruptions, using Sonic 1/2 drum samples.

NTSC busy-scene/player/object/HUD/ring-loss/slope timing was not selected and was not run. These checks do not establish full-speed gameplay. Interactive Fusion/ares, physical hardware and PAL remain unverified.

Current ROM SHA-256: `bc57fb72dd6302bb510540c4d07f0ee0276e0184c8d9e02295d078f11eba17ec`; checksum `$BCD1`.

## NTSC catcher and follower-replacement timing � 2026-11-20

The user selected the previously omitted NTSC timing checks. The published ROM was unchanged (SHA-256 `bc57fb72dd6302bb510540c4d07f0ee0276e0184c8d9e02295d078f11eba17ec`). No assembly/build checks were rerun because no game code or assets changed.

29 isolated PicoDrive NTSC cases covered all six solo outcomes, all six follower replacements with Sonic leading, all four times of day, Tails/Knuckles/clone leaders, catching Sonic under another leader, and six manually swapped leaders. Each case measured entry/pan, the lowered six-prize catcher with a real 32-ring burst, another burst during grab/lift/return/delivery, the delivered pair in the busy hub, ordinary flat movement, and a real CTTZ curve with either leader. Actor records/physics and the normal renderer remained active; only fixture placement, controller inputs and invulnerability were supplied. The original hub intentionally hides the HUD; the flat/slope windows required the stage HUD submission flag and checked the HUD timeout counter. Busy hub windows verified coherent native submissions and decoded visibility for both actors when a follower was present.

Results: 145 fixed 600-frame windows, minimum 600 gameplay updates and 600 presentations, maximum steady-window hold 0. Across 203 measured phases (97,661 video frames), the longest hold was 1 frame; no two-frame hold occurred. HUD submission failures: 0. Both leader roles were verified on the real curve, with at least 436 grounded curved-surface frames per window. All cases passed.

Thresholds remain at least 598 updates and 598 presentations per 600 frames and at most one consecutive held frame. Short phases use the same two-frame allowance, and loading/bank replacement is excluded from active gameplay measurements. A single hold can occur at the delivery/restart boundary. These results support full-speed NTSC gameplay in the tested emulator scenes; physical hardware, interactive Fusion/ares and every stage/object remain unverified.

Evidence: `generated/combi-ntsc-verification.json`. Repeatable fixtures: `tools/test_combi_ntsc.py`, `tools/test_combi_ntsc_matrix.py`, `tools/summarize_combi_ntsc.py`.

## Fixed camera and in-place delivery — current revision

The catcher now pans horizontally to Chaotix's camera X `$610` (1552) before lowering the camera to Y144. The leader occupies the original left capsule at X `$640` (1600); the existing/new partner is staged at X `$680` (1664). The grab cannot start until the horizontal and vertical camera targets are reached. Cancellation raises the claw and pans back before releasing control.

Delivery no longer requests `f_restart`, a fade or a World Entrance reload. It installs the new follower and renderer tags directly while retaining the current leader, score, rings, running objects, collectibles and hub state. It initializes only the new follower/tail/dust records and follower history. The catcher returns to its idle state and the normal hub theme resumes, allowing repeated catches without restarting the level.

The existing actor-bank loader now has a one-shot live handoff (`COMM2=-2`): it parks the renderer without disabling the current bitmap. Primary/secondary graphics are copied at that bank transaction, then remain resident in SDRAM. The old picture retains its old palette until the replacement buffer is displayed. The live refresh invalidates actor decode/rotation caches, but retains World artwork and object caches. Its deferred palette commit restores the World-owned palette program without restarting native scenery clocks. Ordinary level loading retains its existing blanked-bank path.

### Updated memory ownership

`PlayerBankLive` and `PlayerPalettePending` are two additional 32-bit state values used only by this transaction. The SH2 image is 258,200 bytes, ending at `$0603F098`; the slave stack begins at `$0603FE00`, leaving a 3,432-byte gap. The private boot/command code ends at `$060007F8`, with its exception handler below `$06000800`. The first MM ROM resource hole now begins at `$DF200` instead of `$DF000`; one 512-byte slice was repacked into the other audited gaps. All 501 MM atoms were verified against the rebuilt ROM. No terrain art or layout contents changed. World graphics/cache and actor-cache capacities are unchanged.

### Selected checks

Groups 1, 2 and 3 were selected. Full renderer/native builds pass with zero errors; the existing empty Island_RasterFine4 warning remains. Resource checks cover the ROM checksum, SH2/private-code/stack boundaries, exact actor palette plans, unchanged World graphics, resident bank lists and all 501 relocated MM resource atoms.

The combined build passed 72 live cases: 24 solo catches across all four times of day, 42 ordered pair configurations and six swapped leaders. Tests enter with the camera on either side, require camera X1552 and the correct capsule position, exercise cancellation/re-entry, and check follower delivery, subsequent leader swapping and a stage transition. A running sentinel object plus unrelated state, score and rings must survive every delivery frame; `f_restart` must remain zero. Displayed claw pixels remain visible through the bank handoff. Two additional sessions completed nine consecutive acquisitions in total, alternating real Tails, Knuckles and clones, without resetting hub state or losing music restoration. Captures were reviewed against the original sequence for framing and delivery. The source bank's original colors were checked with the two actors separated to avoid mistaking overlapping idle sprites for a palette fault.

Catcher music passed two complete 768-tick DAC loops and 20 ring-sound interruptions on the final combined build. Evidence is `generated/combi-seamless-matrix.json`, `generated/combi-seamless-music-resources.json`, the repeated-catch reports and `generated/test-combi-original-music.json`.

NTSC timing was not selected for this revision and was not rerun. The preceding 29-case NTSC record applies to the older ROM, not this new live bank-handoff path. Interactive Fusion/ares, hardware and PAL remain unverified.

Combined camera/music release: SHA-256 `2096fd63565d3522bf262ccfb4a74b4d603c5ade55e0b54d568317c1734cdb63`; checksum `$A08C`. Final summary: `generated/combi-camera-scratch-verification.json`.

## Paired claw animation and repeated-catch cleanup — current revision

The companion jaw previously stayed on raw bank91 frame2 while the root advanced through its four compound frames. It now derives raw frame2..5 from the root's animation phase, retaining the original Chaotix art, mirrored shapes and RGB555 colors. Delivery reopens the claw through phases3,2,1,0 instead of snapping directly to the open frame.

A live actor-bank handoff now retires both bitmap keys and the shared object-decode/mirror views. The existing PrepareBuffer path completely clears each bank while it is hidden, then redraws it before presentation. The current front picture stays visible until its replacement is ready. World object caches are rebuilt from the existing resident bank; native level objects, camera state, score and rings are retained. No level restart, new graphics bank or per-frame cartridge artwork streaming was introduced.

### Selected checks

Groups 1/2/3 were selected; NTSC timing was not selected. Full SH2/native assembly passes with zero errors and the existing empty Island_RasterFine4 warning. The SH2 image is 258,276 bytes; private code stays below `$06000800`, and the slave stack gap is 3,356 bytes. The World art bank remains 53,676 bytes with 33,428 bytes of shared decode cache; the clone cache remains 7,992 bytes. Original World shapes/palette data, music, DAC samples and the Z80 driver are byte-unchanged. All 501 relocated MM resource atoms were verified against the ROM.

A stale-framebuffer stress probe deliberately places residue outside ordinary dirty rectangles before each handoff. The prior ROM fails: both jaws differ for sustained samples, reopening skips its intermediate phases, and 16 stale pixels remain after each of nine handoffs. The revised ROM clears all seeded pixels from both banks, and both jaws traverse the full closing/opening phases. Native tile graphics remain byte-identical across each handoff. Sampling permits only a single in-flight native object-update transition, with catch-up required on the next sample; the old fixed jaw still fails this oracle.

The revised build passed 72 acquisition/replacement cases covering solo entry, all ordered pair types, swapped leaders, all times of day, both horizontal entry directions, cancellation and stage transitions. Four additional stress sessions completed 25 repeated handoffs across Sonic, Tails, Knuckles and a clone-led party, with zero stale pixels, complete jaw animations, preserved hub state and unchanged native tile art. Captures after repeated catches were reviewed against the supplied screenshots.

The user's exact Fusion artifact was not reproduced naturally in PicoDrive; the forced-residue probe demonstrates the old cleanup failure and its correction. Fusion was launched, but its window capture timed out and its modal/input path was unreliable; direct Fusion confirmation could not be completed. Physical hardware, PAL and NTSC busy/player/object/HUD/slope timings remain unverified for this revision. Earlier timing results apply to earlier builds.

Evidence: `generated/combi-cleanup-baseline.json`, `generated/combi-cleanup-matrix.json`, `generated/combi-jaws-matrix.json`, `generated/combi-jaws-cleanup-resources.json`. Fixtures: `tools/test_combi_cleanup.py`, `tools/test_combi_cleanup_matrix.py`, `tools/test_combi_jaws_matrix.py`, `tools/verify_combi_jaws_cleanup.py`.

Published ROM SHA-256: `6406c7ed6127e31ac15eb9bd08e64a0b28df802e0b9f9889624a1bc0ca61ac70`; checksum `$F89D`. Final record: `generated/combi-jaws-cleanup-verification.json`.


## Empty entry claw and centered prize bay (2026-11-20)

Prize children explicitly stay hidden in state9 (camera entry) and state11
(cancellation). These states are not carrying phases: their numeric position
after state4 no longer incorrectly attaches prize zero to the empty claw.
State10 remains visible because it returns from the lower bay with a caught
prize. Prize children are first initialized/drawn during the actual selection.

With camera X1552, six prize centers are X1592,1640,1688,1736,1784,1832:
screen X40,88,136,184,232,280. Their 48-pixel separation leaves equal
40-pixel margins. The automatic sweep, nearest-slot calculation, timed stop,
alignment and prize placement share the same constants. Capsule activation
and delivery positions retain the existing upper machine coordinates.
No art, palettes, SDRAM banks or renderer drawing loops change.

Selected tests: groups1,2,3. Native assembly has zero errors; the existing
zero-length Island scenery include warning remains. Resource checks cover the
44 actor-color profiles, all176 water plans and501 packed level resources.
A focused rendered-pixel comparison reproduces314 Sonic-blue pixels below
the initial claw in the previous build and zero in the corrected build.
The entry/selection fixture also checks that no prize is queued during the
entry phase and that all six selection centers match the intended screen row.
See `combi-bay-matrix.json`, `combi-bay-repeat-matrix.json` and
`combi-empty-fixed.json` under `32x/generated` for current test outcomes.
The future NTSC fixture's target positions are updated for the wider grid;
its timing thresholds are unchanged. NTSC performance tests were not selected
and were not run for this revision. Visual/gameplay verification uses PicoDrive;
Fusion/ares were not directly verified for this revision.

Final result: all72 selection/entry/pairing cases and25 repeated deliveries
passed. Entry checks covered10804 empty-claw frame samples. Published
`sonic-engine.32x` SHA256 `db634ec16f84bdd7cfb858e9b42c1f6253888537efbf875ae5b55d7017ee542b`, checksum C266.


## Roulette entrance control and Spring Yard rebound (2026-11-20)

The roulette no longer captures the party on entry or bumper contact.
World_RWalk advances only the existing camera target; it does not walk actors
or wait for either actor to reach X2872. Existing capture-dependent hold/walk
calls in later states are inactive because roulette capture flags stay zero.
The original curtains, background preparation, camera pan, music, roulette
clock, selection banner and attraction request retain their state sequence.

World_RoulettePushEdge runs after scripted camera motion only for the active,
validated roulette object. It advances the left bound with the actual screen
and clamps living party members behind Xcamera+16, preserving actors already
ahead of that edge. It clears negative horizontal velocity only when pressing
against the moving boundary. It skips debug placement, other machines and dead
actors. Neither movement input nor animation is scripted by this clamp.

World_RouletteBump uses Sonic1 Object47's CalcAngle/CalcSine radial velocity
of -0x700 away from the bumper center, applied to the actor returned by the
existing pair-aware contact helper. It sets airborne state and releases
standing, pushing, spindash and jump-shortening flags. It runs before spawning
the visual hit effect, which may replace A1. State8 begins after the hit, so
further overlap cannot repeatedly stop the roulette or erase the rebound.

Only native control code changes: the resident SH2 payload, World32X original
art/RGB555 colors, sound driver and sprite bank ownership remain unchanged.
There are no additional SDRAM assets or per-frame artwork transfers.

Selected validation groups1,2,3 passed: native assembly/checksum, all501 packed
resources, actor palette/water profiles, and19 camera/bumper cases in PicoDrive.
Cases include idle, left/right input and speed0x600 on entry, solo and paired
parties, paused return to the hub followed by re-entry, axial/diagonal hits
from the leader and follower, continued physical motion, and completed stage
selection. Axial launches match +/-1792 exactly; diagonal magnitudes match
Spring Yard's fixed-point sine result. The isolated below-hit fixture begins
below the room's solid floor, so it restores a valid floor position after
checking downward velocity/motion and before checking the separate stage exit.

Evidence: `32x/generated/roulette-entry-bumper-matrix.json` and
`roulette-entry-bumper-resources.json`. Current-build NTSC timing and direct
Fusion/ares checks were not run. Published SHA256 `025efef8eadcbcad52b36a3ff938c4d2020be82e5916f4954f16ba9a8f898d88`, checksum D8EE.


## Party-gated retail launch pad (2026-11-20)

World_ExitBanner is the actual retail subtype50 launch pad, not a timed exit
sign. It retains its original artwork and decelerates from its existing
3200 spawn to the roulette's2976 position. It then waits indefinitely.
World_RDepart now checks that the grounded leader is within24 pixels of the
pad's X+8 center and within6 pixels of its surface. An available living
follower must be within64 horizontal and32 vertical pixels. Missing or dead
followers do not block solo departure. Controls remain free while waiting.

Both conditions must persist through a60-frame charge, matching retail
loc_8A8E46/loc_8A8EA0. Leaving or jumping off resets the charge. Only after the
charge does the controller capture the party. Foot coordinates then follow
the pad's original Y184 surface, subtracting each character's real radius.
Retail acceleration is one pixel/frame per update, capped at15, until X1158;
ejection uses +15 horizontal/-12 vertical, then the existing selected
attraction is requested after60 flight updates. This uses the retail
loc_8A8EC4/loc_8A8F0E sequence, adapted to the engine's 8.8 actor velocities.
The ordinary spin-rev/teleport sound effects provide the existing charge and
launch cues. No new artwork, palette bank or SDRAM asset storage is added.

The horizontal camera can use the normal16-pixel block-scroll ceiling only
while the validated roulette is in its launch state. Other scripted pans
retain their four-pixel rate; vertical scrolling remains four pixels. This
keeps the15-pixel pad ride visible and crosses at most one16-pixel block per
update. The existing 32X drawing payload and original World RGB555 art bank
are byte-identical to the previous build.

Selected validation groups1,2,3: native assembly/checksum, all501 packed
resources, all actor color/water profile resource checks, and19 PicoDrive
launch cases passed. Cases cover all five attraction destinations with solo,
paired and swapped leaders, missing follower, representative morning/day/
evening/night palettes, waiting240 frames away from the pad, waiting120
frames for a distant follower, leaving/resetting charge, captured ride,
original acceleration/camera tracking, ejection vectors and physical flight.
The fixture excludes snapshots whose68K PC is inside the launch/hold/snap
callback when checking completed positions, and requires at least40 settled
position samples per ride. Excluded samples are recorded explicitly; no
performance thresholds are changed. NTSC timing and direct Fusion/ares
checks were not selected or run.

Evidence: `32x/generated/world-launch-pad-matrix.json`,
`world-launch-pad-resources.json`, and per-case `world-launch-*.json`.
Published SHA256 `d6de2bb2e42c277b4b539cbf2d3a0f9dcbd37ed6d7f9e43631d51c3b5a436405`, checksumA057.


## NTSC launch timing and frozen-scroll correction (2026-11-20)

The reported rendering freeze was reproduced independently of frame timing:
the prior solo launch presented every ride frame, but World_Deform retained
the roulette freeze and never refreshed the horizontal scroll table. The
baseline recorded100 bad ride scroll samples and61 bad flight samples, with
scroll displacement lag exceeding2000 pixels at the end. The timing counters
alone could not detect this defect. See
`world-launch-ntsc-frozen-scroll-baseline.json`.

World_Deform now recognizes the validated launch-state camera override and
updates scrolling while riding/ejecting even when the visit began solo and
partner-present stage flag5 is clear. The retail flag7 release/palette change
at camera X0xC40 is restored in World_LaunchTravel. This keeps ordinary
roulette freezing and pre-launch camera behavior intact. The resident32X
payload, original World art/RGB555 data and SDRAM bank ownership are unchanged.

The user explicitly selected NTSC testing for this request. All16 cases and
72 phase windows passed across20128 video frames: solo,
Sonic/Tails and swapped leaders across all four times of day, four busy paired
runs, plus flat/HUD and actual curved-terrain regressions in both pair roles.
Busy bursts reached64 live ring-loss objects. The eight600-frame flat/slope
windows each produced600 native updates and600 presentations; minimum curve
coverage is recorded in the per-case reports. HUD submission failures and
foreground scroll coherence failures were both zero.

Timing thresholds remain unchanged: at least N-2 native updates and
presentations per N-frame window (598/600), and no more than one held frame.
Steady wait/charge/ride/HUD/slope windows had no held presentations. A single
held frame occurred only at the normal attraction handoff. Gameplay loading
is excluded from the measured flight window after the restart flag is set.
No drawing/pacing thresholds were relaxed.

The timing fixture extends the waiting window to600 frames and records all
native/presentation deltas, including asynchronous zero-update snapshots
followed by compensating updates. Busy ejection snapshots can fall after one
actor's first physics step: the exact launch vector is reconstructed from
measured15-pixel horizontal travel and native0x38 gravity per completed step,
with separate counts for each actor. This changes snapshot interpretation,
not the launch vector, gameplay implementation or timing thresholds.

Evidence: `world-launch-ntsc-matrix.json`, per-case timing JSON/logs and
`world-launch-ntsc-verification.json` in `32x/generated`. Native build, 4MB
checksum,501 packed resources and actor palette/water resource checks passed.
Direct Fusion/ares observation and hardware measurements remain unverified.
Published SHA256 `2b141f1367f9610c8098a471c4fc792fe6173b5421cce1b35ee6dee26acd02cd`, checksum0D79.
