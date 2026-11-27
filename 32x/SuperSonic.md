# Super Sonic

Sonic transforms with at least 50 rings and a second jump press while airborne. Emeralds are not required. With a follower, A remains the on-screen leader-swap control; use B or C for the jump presses. Only actual Sonic can transform; the four palette-swapped placeholders remain ordinary Sonic clones.

Transformation freezes Sonic for 48 gameplay updates. Super movement uses Sonic 2's $A00 maximum ground speed, $30 acceleration, $100 deceleration and $800 jump strength; underwater ground values are halved, with Sonic 2's $380 underwater jump. Spindash release uses the original Super table, $B00..$F00. Ring consumption is one ring per 60 native updates and pauses with gameplay. Reaching zero rings, dying, entering Debug Mode or changing levels restores the ordinary bank. Super identity follows the renderer channel across leader swaps. The original Sonic 2 Super music and star object are included. The music preserves all five FM parts, its active PSG part and original kick/snare samples; see `SuperMusic.md` for conversion and sound-bank ownership.

## Original artwork and resident memory

Original mappings, DPLCs and art come from the neighboring Sonic 2 disassembly. The converter preserves source pixel indices, shapes and offsets. It imports 51 poses, including the original transformation, walk/run, idle, roll, push, balance, duck and spindash frames. Original transformation palette data supplies the four cycling fur colors, converted to RGB555. No custom artwork is generated.

Whole-bank LZ4 transfer occurs once at transformation/reversion while both SH2 actors are parked. Per-pose decoding and all normal rendering read SDRAM. No per-frame cartridge art or palette transfers are added.

The active actor's existing pixel allocation owns 21792 bytes of compressed pose streams, a 1024-byte selected underwater plan at offset 22000, and 284 bytes of palette/gait metadata at offset 23200. Both ordinary actor allocations already accommodate these extents. The other actor's decode cache is used temporarily to expand four time-of-day water plans, then invalidated before gameplay resumes. Descriptor and cache-offset tables remain in their existing allocations. Alpha-only row spans occupy 1,104 unused bytes at the end of the active actor cache. A 64-byte position-independent span clipper occupies actor pixel offset 23488. It is loaded once with the bank and executes through the uncached SDRAM alias; it skips only samples outside the original source rectangle.

Party-specific palette profiles protect the other actor and HUD. Four private underwater fur entries keep the gold cycle independent of scenery and objects. Above-water placeholder colors remain exact; submerged placeholder/shared shades retain the previously authorized approximations where the256-entry CLUT requires them. Opaque black is never allocated to transparent index0. Palette approximations must preserve the RGB555 priority bit.

The existing 6144-byte rotation cache retains its original 3072/3072 split for ordinary gameplay. While Super is active, both actors use the resident clipped-row path directly, avoiding a cache-fill pass followed by a second blit. Walking and running use Sonic 2's inertia-based animation cadence, so pose changes follow movement speed.

## Native state

Super owns $FFFFF7F4..$FFFFF7FD. Byte $FFFFF7F5 tracks the lazily allocated star object; reversion and level reset clear it. The blue-ring monitor retains $FFFFF7F2. These states are independent. Live-bank mode-3 refreshes actor caches and palette ownership without invoking World Entrance's palette callback or discarding the level's already rendered background.

## Validation

Selected groups: build/resources, visuals, gameplay and NTSC timing. See TEMPfolder/super-matrix.json, super-all-poses-1.json, super-all-poses-2.json, super-gameplay.json and super-timing-matrix.json for final run results. Timing thresholds remain 598 native updates and 598 physical presentations per 600 video frames, with a maximum one-frame hold. Timing windows contain no emulator snapshots. World Entrance intentionally hides the normal HUD; its HUD state is checked accordingly. Busy cases create the real 32-ring object burst, then replenish the shared counter before measurement so Super remains active while those rings render.

## Resident Sonic 2 stars

The star object uses the original Sonic 2 Obj7E art (14 Nemesis tiles) and mirrored four-piece mappings. Its original six-frame grow/shrink cadence is retained: the first fast-moving cycle follows Sonic; later cycles remain at their spawn position, and slowing below $800 resets the trail. Role swaps continue to follow the actual Super Sonic renderer channel.

Three shared primitive descriptors cost 24 bytes of existing global SDRAM headroom. The three multipart headers and lossless streams occupy unused bytes of the active actor pixel allocation: offset 21792 (184 bytes), 23024 (112 bytes) and 23552 (184 bytes). Common model IDs 28, 29 and 79 are patched only while Super's bank owns those bytes. Ordinary primary bank loads restore the original empty model aliases and primitive descriptors. No stars are queued after reversion, and bank barriers drain the previous presentation before restoring ordinary actor art. The regular actor decode caches and resident span helper are unchanged. All star art loads once with the transformation bank; no per-frame cartridge access is introduced.

Star pixels use original palette indices 6–9 mapped through the selected Super actor profile. Those white/gray entries belong to the existing actor palette and water remap; no gold-cycle entries or new CLUT slots are needed. The common RLE water hook shades only submerged rows. Marina Madness excludes all three star models from the later rectangle-tint pass, preventing double shading.
