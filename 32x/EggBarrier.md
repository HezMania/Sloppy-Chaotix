# Egg Barrier encounter

Select **EGG BARRIER** in level select, immediately after World Entrance. Existing level rows remain in place. Sonic and Tails remain the default characters.

The encounter uses the original Chaotix attraction4 / Obj2_0110 controller: rotating shield assembly, attacks, detached geometry, cockpit opening, eight hits, invulnerability, explosions and escape. The engine supplies allocation, player contact, sound and stage transitions. Victory awards 10,000 points and returns to World Entrance without advancing its roulette progression. Retry reloads this encounter; paused A returns to World Entrance and paused B returns to the title screen.

The isolated arena uses Marina Madness 5's foreground room and the shared collision indices. Its moving ship collision plane is excluded from the encounter's player and ring sensors. Regular Marina Madness stages retain both planes. The reused Marina Madness title-card artwork is suppressed with empty mappings; no replacement lettering was invented. The original Chaotix **Surging Power** boss track uses the existing Sonic 1/2 DAC drum samples. FM1..5 and PSG1..3 are retained; the sixth FM harmony is omitted because the engine uses FM6 for DAC. Sound effects remain engine equivalents.

## Assets and memory ownership

- `artunc/Egg Barrier/Source.json` owns the original bank44 sprite pixels and source palette. `tools/import_egg_barrier.py` derives the controller and original scripts/tables from the adjacent Chaotix reference.
- `_inc/Egg Barrier.asm` adapts the source record at byte8 of an ordinary 74-byte object slot. Original records retain their own depth, flags, callbacks and links. Shared native work owns `$FFFF9E80..$FFFF9EFF`; encounter identity owns `$FFFFFF8D`. Formerly unused BossSpikeball object ID is the encounter's root entry.
- Controller code starts at ROM `$154700`; the packed resident bank starts at `$3C0000`. Build guards preserve neighboring archives and the 4 MiB cartridge limit.
- Bank 9 owns 57,260 transition-loaded SDRAM bytes, including compressed cockpit sprites, exact palette states, two private polygon kernels, original Q14 sine data and common-ring templates. Gameplay transfers pose/geometry packets only; it never streams artwork from the cartridge.
- Original boss RGB555 colors occupy bank slots 0..95: 59 distinct palette signatures across 20 hit-point/flash states. Common rings retain the engine's existing fixed common palette above 95. Player and HUD palette ownership is unchanged. Palette writes observe the VDP palette-access window.
- Master SH-2 renders rows 0..79; slave SH-2 renders rows 80..223. Each kernel has private raster/mesh scratch. The slave owns dirty rectangles covering both portions. The master waits until the slave has restored old object rectangles, then reads the completed priority buckets through uncached addresses; the SH-2 cache is write-through. Geometry retains source depth within the object pass, followed by players and HUD. Hardware frame acceptance and gameplay timing thresholds are unchanged.
- The two ring template copies contain the same existing eight common views with aligned transparent padding. Their scanline clip follows the same processor split. This changes neither ring physics nor palette indices.
- The remaining decoded-pose cache is 29,844 bytes. The two actor rotation caches retain their 6,144 bytes beyond the resident upload range. Scaled escape poses decode on the slave only, so its cache has one writer.
- Shared SH-2 payload is 258,028 /258,048 bytes. Future additions must respect the remaining 20 bytes or reclaim space explicitly.

## Historical verification (previous revision)

All four user-selected groups passed against ROM SHA-256 `2a9bf6a986381d93d444ab7a9d0578efb16c89b20a07c8413512f070ce24686f`. Detailed results: `generated/egg-barrier-verification.json`; individual logs: `generated/egg-final-logs/`.

1. Build, entry and artwork: guarded assembly, checksum and packed-archive verification; level-select navigation, retry and paused exits; all 18 source sprite frames, flash palettes, mirrors and escape scaling. The sprite, scaled, polygon and ring fixtures check 432 cases and 2,163,402 opaque pixels, including both sides of the processor split, winding and screen clipping.
2. Fight: all six existing real-character modes complete eight hits, defeat, score and return to the hub. Partner modes alternate hit sources. These fixtures position fresh jumping actors at the cockpit and replenish fixture rings; they establish hit/state/exit behavior, not manual-play or timing evidence.
3. NTSC: 24 windows of 600 video frames, covering sealed and detached shields, both with and without 32 lost rings, in all six modes. Every window records 600 gameplay updates, at least 598 presented frames and no hold longer than one video frame. Normal physics and follower AI remain active. Thresholds were not relaxed.
4. Regression: player artwork/rotation/motion synchronization, HUD colors/counters, common objects and transfers, ring loss and simultaneous pickup, five Chaotix Techno Tower slope sites, five Marina Madness busy sites and objects, World Entrance cabinet/roulette, character options and defaults. The ordinary MM sensors additionally pass 1,280 dual-plane comparisons and 368,640 ring-floor comparisons. The ring oracle was moved into verified empty ROM padding because its old scratch gap is now occupied; its cases and assertions are unchanged.

Testing used the existing PicoDrive libretro harness. Physical hardware, interactive ares/Kega playthroughs and PAL timing have not been verified for this encounter.

## Shell and music correction â€” previous revision

Current ROM SHA-256: `c0b9a9f0ff0674163864b18bd1d1b21cfc4ddf525872ea978437b48af1bb8fc8`. Selected groups **1 and 2 only**; complete results are in `generated/egg-correction-verification.json`. The historical gameplay/performance results above do not establish correctness or NTSC speed for this revised renderer.

- The source sine adapter now returns D0=cosine and D1=sine, matching Chaotix. Detached mesh projection translates in view space before perspective division.
- ObjectBucketsReady=1 is published only after the slave finishes restoring old object rectangles. This prevents the slave from erasing a new master-rendered shell. The bank-local master publishes value2 after its polygon pass. Cockpit compounds, including unity-scale mode, use the resident sampler and wait for value2 before compositing across the processor split. Private kernel scratch and SDRAM-only asset ownership are retained.
- Direct arena entry seeds the stationary MM background from its original room bounds; entry and retry retain camera coordinates (3776,48), with no ease-in from zero.
- Surging Power occupies music slot9A and ROM $96000..$964B5, below SEGA PCM at $98000. The command map and driver song limit include the new slot. Existing drum sample data is unchanged. Invincibility expiry restores the encounter track.
- Guarded assembly/checksum and packed-archive verification passed. Music passed four DAC and four lead loops, sample mapping, ring/hit/checkpoint interruptions, 1up and invincibility restoration.
- Visual checks passed 216 source-sprite cases, 96 polygon cases and 48 ring cases. A further24 cockpit/polygon overlap cases checked 12 consecutive frames each, including 1,113,312 opaque pixels on both sides of the processor split. Natural sequence captures cover opening, cockpit exposure, panel motion, closing and another cycle, plus entry/retry. Retail source-ROM comparisons confirm the brief wide panel spread is original behavior.
- Kega has not been verified on this revision: live capture previously timed out, and the last window enumeration no longer contained Fusion. Gameplay/damage/defeat tests and NTSC/performance/regression tests were not selected and remain unverified for this revision.

## Remaining flicker, arena edge and Debug Mode follow-up â€” current revision

ROM SHA-256: `bb9cb20537f2bf00f4c32d1e1402833ccf96adf97729b6554b85c3ed0c109d5b`. Results: `generated/egg-followup-verification.json`. Only groups1 (build) and2 (visuals) were selected for this follow-up. The music, gameplay and timing results from earlier revisions are historical.

- Added VDP framebuffer readbacks before publishing the restoration-ready and top-polygon-complete markers through SDRAM. This explicitly completes framebuffer access at each cross-device handoff. The PicoDrive harness does not reproduce the reported residual Fusion flicker, so its removal in Fusion is not confirmed.
- Root initialization sets f_lockscreen, selecting the existing visible-screen movement limits rather than allowing the usual extra64 pixels beyond the right side. This does not change other levels' boundary routines.
- Root initialization scans dynamic slots for an existing EggBarrierActor with source ID$110 and root class0. Duplicate layout spawns delete only the new slot and leave shared work, children and music intact. This prevents a debug camera revisit from restarting an already live encounter.
- Guarded assembly, checksum and packed archive verification passed. Visual sequence/entry/retry, 216 artwork cases,96 polygon cases,24 cockpit-overlap cases and300 consecutive static-shell frames passed. The static-shell fixture checked2,333,100 source-colored pixels across both CPU regions; it measures continuity, not NTSC update speed.
- Boundary behavior, Debug Mode entry/exit/placement, and NTSC busy/player/object/HUD checks were not run because groups3â€“5 were not selected. Interactive Fusion confirmation remains outstanding.

## Fresh-entry disappearing-shell investigation

The user confirmed that individual blue shell sections disappear before Debug Mode is used. This separates the remaining symptom from duplicate-root creation. The current production ROM is unchanged (SHA `bb9cb20537f2bf00f4c32d1e1402833ccf96adf97729b6554b85c3ed0c109d5b`).

`TEMPfolder/egg-serial-visual.32x` is a **visual diagnostic**, SHA `e4635af73dd60853baa29ec6a966ca6717481ecb84d8df6977c610c98fbc7ff2`. Build with `python tools/build_32x_egg.py --serialize-vdp` before guarded native assembly. This bank-local option waits for the master polygon pass before the slave emits any object pixels, isolating simultaneous framebuffer writes. The default builder retains parallel rendering and regenerates the production bank byte-for-byte. Both variants keep source geometry, RGB555 colors and resident SDRAM assets. No per-frame artwork transfers were added. The diagnostic resident bank is57,284 bytes; decoded-pose cache29,820 bytes; actor rotation caches remain6,144 bytes.

Only the existing build/visual groups were selected. Diagnostic assembly, checksum, archive verification, natural opening/closing plus retry,24 cockpit overlap cases,300 static-shell frames, and300 moving-shell frames passed in PicoDrive. The moving fixture crosses compact/full geometry and 14/16-record transfer paths. A further2,204-frame fresh-entry capture of the production ROM used no debug, player invulnerability or actor replacement; it did not reveal unexplained large shell-coverage drops. Observed coverage alone is not proof that the reported Fusion flicker is absent.

Results are in `generated/egg-serial-visual/verification.json` and `generated/egg-fresh-visual/report.json`. Fusion window capture again failed with `FrameArrived timed out: timed out waiting on channel`. The user has been asked for the visual result of a fresh entry with the diagnostic ROM. No new claim of a flicker fix or NTSC rendering speed is made. Gameplay and performance checks were not selected.

## Recording and deferred-cleanup candidate

The user tested the serial diagnostic and confirmed the shell **still flickers**. Serializing CPU drawing did not remove the symptom and is not promoted to production. `Fusion_73Q0jLQRIx.mp4` shows whole-shell absences interspersed with complete geometry while the native level and players remain visible. Extracted recording contact sheets are in `TEMPfolder/egg-recording-{overview,detail}.png`; numerical color-coverage observations are in `generated/egg-recording-observations.json`.

Candidate `TEMPfolder/egg-deferred-cleanup.32x`, SHA `e2b1d3ab533bc668dd5902d8db481d652cec54b6a509ba8aa08308752866977e`, keeps parallel drawing and bypasses the optional post-swap early cleanup for bank9 only. Ordinary next-frame object/actor restoration remains active. This targets a pending-display-bank/cleanup interaction; it is a hypothesis pending Fusion verification, not a confirmed cause. Existing assets, colors, geometry, resident-bank size and gameplay update code remain unchanged. Shared SH-2 payload258,040/258,048 bytes leaves8 bytes; all bank-local code is rebuilt against the current listing.

User-selected build and visual checks passed: assembly/checksum/archive,300 static-shell frames,300 moving geometry frames,24 cockpit layering cases, natural shell opening/closing, entry and retry. Results: `generated/egg-deferred-cleanup-verification.json`. The user has been asked to test the candidate fresh in Fusion. Production `sonic-engine.32x` remains the prior build while that result is pending. Gameplay and NTSC performance tests were not selected.

## Acknowledged-transfer candidate

The user confirmed `egg-deferred-cleanup.32x` still flickers. That conditional cleanup change was reverted. The serial-renderer experiment also remains disabled by default.

An existing Fusion `sonic-engine.gs0` contains1,225 native object-transfer timeouts. It is at the title screen and the exact ROM revision/timeout contexts are unknown, so it does not establish that those errors occurred during Egg Barrier. The read-only evidence is recorded in `generated/egg-fusion-transfer-evidence.json`.

`TEMPfolder/egg-pair-transfer.32x`, SHA `a9cfe71a3fb2cfce8e008493c977b2cb8cd394edc0db231262c54df6497cac33`, changes only the Egg encounter's transfer selection: every submitted list uses the existing acknowledged pair-command path. It avoids DMA/FIFO cancellation and dense-list delta assumptions while retaining original geometry, palettes, parallel rendering, original early cleanup and resident SDRAM assets. Other levels keep their existing transfer selection. This is a candidate pending the user's Fusion visual result, not a confirmed fix.

Selected build/visual checks passed: guarded assembly, checksum, archive verification,300 moving-shell frames across compact/full geometry sizes,24 cockpit layering cases, natural shell opening/closing and entry/retry. Results: `generated/egg-pair-transfer-verification.json`. Gameplay/NTSC tests were not selected. Production ROM has not been replaced.

## Confirmed Fusion fix â€” published

The user tested `egg-pair-transfer.32x` fresh in Fusion and confirmed: **"The shell no longer flickers."** That exact build is now published as `sonic-engine.32x`, with matching `sonic32x.lst`. SHA-256: `a9cfe71a3fb2cfce8e008493c977b2cb8cd394edc0db231262c54df6497cac33`.

The accepted change sends complete Egg Barrier object lists through acknowledged pairs, avoiding the bulk FIFO path for this encounter. Parallel rendering and the original early-cleanup behavior are retained. The two prior rendering/cleanup experiments did not resolve the flicker and are not enabled in the published build. Artwork remains in SDRAM, with only pose/geometry commands transferred during gameplay; other levels retain their previous transfer strategy.

Selected build and visual checks passed, and Fusion fresh-entry flicker resolution is user-confirmed. Gameplay and NTSC timing/regression checks were not selected and remain unverified for this transfer change. Detailed results: `generated/egg-pair-transfer-verification.json`.

## Boss music correction â€” 2026-11-21

The previous Surging Power assignment was incorrect: retail uses it for invincibility (MUSIC_12). Mechanical Dance is the boss track (MUSIC_13). Slot $9A now contains Mechanical Dance, imported byte-for-byte from the Chaotix reference. Original FM1â€“5 and PSG1â€“3 are retained; FM6 is omitted for the existing Sonic 1/2 DAC channel, with Sonic 2 kick/snare. The Combi song follows at $9636D and ends at $966BD, before SEGA PCM at $98000. SEGA PCM is unchanged. No resident 32X graphics, palettes or per-frame asset transfers changed.

Invincibility expiry now permits encounter music restoration inside Egg Barrier's locked arena, retaining the low-air check and other locked-arena behavior.

Selected groups 1 and 2 passed: sound/native assembly (zero errors; existing empty Island include warning), exact source identity, retail song mapping, checksum, music and packed archive boundaries; four DAC loops and eight FM1 four-phrase cycles; active/bounded FM/PSG streams and non-silent captured audio; ring/hit/checkpoint interruptions, 1-up and invincibility restoration. FM1 loops directly, so its test follows phrase jumps instead of the previous song's call stack. An initial resource check mistakenly included bytes beyond SEGA_PCM_End; checking the declared sample range confirms PCM is unchanged.

Evidence: sound/s3k/generated/test-egg-music.json and egg-music-build-checks.json. Audio: egg-mechanical-dance-preview.wav in the same directory. Tests use PicoDrive instrumentation and recorded output; Fusion/ares listening and hardware were not verified. NTSC timing was not selected. Published SHA256: d71e66fcaaebcf272f5f4af96671127b8d90764129ce56a1d3719af859156fdb, checksum CA38.

## Soda Pop correction

The preceding identification of Mechanical Dance as Egg Barrier's boss theme was incorrect and is superseded here. Egg Barrier must use Soda Pop, as identified by the user. The native boss music constant now selects new slot $9C. Mechanical Dance remains in slot $9A, and Combi music stays in $9B. The source for Soda Pop is imported from Chaotix sound/music/soda_pop.asm. Driver song bounds, bank/pointer tables and the native command map include $9C; the existing sound bank overflow guards include the added song.

The selected-test script is being adapted to verify the actual Soda Pop full FM1 loop rather than counting its short phrase repeats, plus playback of retained Mechanical Dance. No new validation results are claimed until the user selects tests for this correction.

### Soda Pop validation and publication

User selected both build/resources and audio groups. Native assembly reported zero errors (existing empty Island include warning remains). Sound conversion, exact reference import, command map, checksum and all 501 packed archive atoms passed. Soda Pop occupies $966BD..$96B30 below SEGA PCM at $98000. Mechanical Dance ($9A), Combi music ($9B) and SEGA PCM are byte-identical to the previous build. Artwork residency and palette ownership are unchanged.

PicoDrive verified all nine boss-entry streams point inside Soda Pop before issuing any test sound command. Four complete DAC and four complete FM1 loops passed, excluding short phrase repeats, with bounded/active streams and non-silent recorded output. Ring/hit/checkpoint interruptions, 1-up and invincibility restoration passed. Mechanical Dance remains separately selectable through the normal command map and played successfully.

Reports: sound/s3k/generated/test-egg-music.json and egg-music-build-checks.json. Preview: sound/s3k/generated/egg-soda-pop-preview.wav. Fusion/ares listening, hardware and NTSC timing were not verified. Published SHA256 f96489e7c23ea4d7db86f707e047a8fae9c0d702c2d41fcd78ffcbf2e26e7fd3, checksum 229C.
