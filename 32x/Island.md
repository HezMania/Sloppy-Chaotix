# Isolated Island rendering

Isolated Island occupies engine zone7. The opening contains five playable
sections from source attraction6, levels0..4. Source0 and1 share terrain and
placement files but use different camera segments; both remain available.
The tutorial attraction5 and its extra objects are outside this opening port.

## Original art and character indicators

The original unique machinery uses32X banks46 and47. All24 spring directions
retain their original bank17 art while reusing the established spring gameplay.
F4 uses raw bank46 frames13/14; FC and1E0 use15/16;98 uses9/8. The gate is original
compound89AC0E with bank46/frame17. Panels use bank47 compounds89AE10/14; the
lift uses89B2DC. These are32X sprites immediately, with original shapes and
RGB555 colors. Rings, monitors, checkpoints and goal behavior reuse the existing
equivalent engine objects and their current renderers.

Original F8 indicators display a full standing Chaotix character. This engine
substitutes its current Sonic or Tails standing pose, retaining the current
player palette exactly. Tails includes the first idle tail pose. The common
foot line remains localY20. Normal builds regenerate the indicators from the
editable player assets, so later player-art edits propagate automatically.

The disappearing double panel's four32-by-32 fragments are disjoint vertical
strips of its original128-by-32 artwork. Their local anchor is(-16,-16), with
childX offsets-48,-16,+16,+48 at the originalY. No MD replacement artwork is used.

## Exact gate sampling

The gate retains inverseY values100/124/155/199/200/2AA/400/800 in hexadecimal.
Original SH2 framebuffer captures and source-coordinate probes independently
establish all eight sampling phases and all four flips. The scaled graphics are
baked losslessly from the current editable64-row source image during a build.
Private vertical variants preserve original half-texel and power-of-two row
selection; the ordinary packet flip still supplies the final mirrored geometry.
No runtime scaler or extra permanent SH2 code is required. Editing source frame17
therefore changes every scaled variant without freezing any reference RGB image.

## SDRAM and palette ownership

The packed bank is22,092 bytes within the existing64,576-byte BGTexture allocation.
The remaining42,484 bytes and existing22,528-byte StageMaskSpace form a65,012-byte
decoded cache. Its43 unique primitives total30,172 decoded bytes, maximum2,048 per
image, so the complete current pose set fits without a working-set eviction.
The bank contains23 public models,72 spring models and8 private vertical variants.

Palette indices1..46 hold exact stage and indicator color groups. Index0 stays
transparent;47..95 are unused. Existing common objects, player, Tails and HUD
palette ownership at96..255 is unchanged. All20 logical section/time rows retain
the ordinary contiguous96-word ABI; the original Island32X stage palette is the
same in every opening section and time. Native MD scenery follows its separate
Morning/Morning/Day/Evening/Night phase schedule.

Bank7 loads only during transitions through the shared COMM4/COMM6 linked-ROM
pointer handshake, latched before StageCommitted. Ordinary frame packets then
resume ownership of those communication words. Every gameplay texture, sampling
variant, palette and the tiny transparent-background restore kernel is resident
in SDRAM. No per-frame cartridge texture transfer is introduced. Rotation,
shield, common-RLE, sound and native-scene RAM allocations remain unchanged.

## Reproducibility and validation

Editable original data is artunc/Island Chaotix/Source.json. Explicit reimport
uses exports/Isolated Island/sprites.json and the read-only original reference;
ordinary builds need only the engine's local assets. capture_island_reference.py
and capture_island_gate_reference.py preserve independent source evidence.
Initial gate proof checks32 scale/flip images and23,648 visible source pixels;
source-coordinate probes additionally verify1,168 original row coordinates.
Full integrated source-color, clipping, cache/canary, character, native gameplay
and strict NTSC busy-scene checks are required before promotion.

## Cache coherency and final evidence

Resident cartridge banks are longword aligned. After replacing a bank, the
master purges its SH2 cache; the slave purges when the high16 stage identity
changes. Low16 Botanic Base animation/cap updates retain their cache, since
they do not replace code or textures. This protects the bank-local restore
kernel and data when they reuse addresses previously holding another level.
The final shared payload is258,024/258,048 bytes.

The final renderer attestation is
32x/generated/test-island4-renderer-attestation.json. Each region passes1,008
integrated cases,559,419 visible sprite pixels,675,080 source-color comparisons,
32 independent gate captures and216 viewport-edge cases. All22,092 immutable
bank bytes and128 adjacent canary bytes survive the full poisoned-cache pass;
42 used entries occupy31,068 of65,012 available cache bytes. Hiding all sprites
restores143,360 transparent framebuffer pixels across both buffers. Actual F8
callbacks select and render all eight primary/follower roles across all four
character modes. Repeated transitions cover all seven existing zones without
emulator serialization, which could conceal an instruction-cache defect.

The legacy motion test identifies Tails from594 independently reconstructed
sprite pixels rather than animated scenery. Its24 exact phase/alternation
assertions remain unchanged; missing, lagging and held-pose controls are all
rejected in NTSC and PAL. The final player checks have zero Tails source-pixel
errors in every tested motion sample across the five original renderer zones.
