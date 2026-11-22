# Chaotix Techno Tower integration

Chaotix Techno Tower occupies engine zone slot 6. Slot 0 remains the Sonic
Crackers stage, displayed as Legacy Tower. Green Hill and the other four
Chaotix attractions keep their existing slots.

The five stages have independent Morning, Day, Evening and Night choices.
Night uses the source's separate background layout; the other three times
share its normal terrain layout. The original native background is four
chunks wide and eight chunks tall. Foreground chunks remain 128 by 128 pixels.

All 2,647 source placements are retained. Existing Sonic 1 rings, monitors,
spikes, springs, checkpoints and goal behavior supply equivalent gameplay.
Bonus entrances become checkpoints, as in the other attraction ports; bonus
stages are outside the port. Unique machinery and enemies use their original
Chaotix shapes and RGB555 colors through resident 32X rendering.

## Native asset ownership

Editable terrain remains in `artnem/CTTZ*-* Terrain.bin`, the Full maps and
layouts, and the shared collision tables. Normal builds read local assets.
The reference ROM is required only for explicit reimport/source comparisons.
No new collision shapes are needed: the common shape arrays and angle table
are byte-identical to the preceding release.

Native art owns VRAM 0000..AFFF. Animation source tiles 759..774 own private
runtime tile slots 1..16, even when their first pixels match static art.
The 2,048-byte native animation atlas occupies 9000..97FF in level RAM.
Scroll accumulators occupy the zone-exclusive 9F20..9FFF workspace; scenery
clocks use FFA0..FFBF and palette clocks use F650..F67F. DMA staging reuses
C700..C7FF. These spaces alias mutually exclusive attraction workspaces.

Day/night source roles keep stable runtime tile addresses. The normal art and
chunks load once, then sparse exact night differences are applied on stage
entry. Compiled row stripes share identical suffix/prefix bytes; runtime
readers still access complete contiguous 512-byte stripes directly.

Existing Speed Slider and Amazing Arena assets use lossless Kosinski decoding
for blocks, chunks and layouts during transitions. Byte-identical ROM assets
and row-stripe overlaps are shared. Editable files, native collision data,
gameplay row reads and gameplay decompression costs are unchanged.

Two native Techno Tower art assets use previously empty SFX-bank padding at
88C00..8FFFF. Sound generation rejects any nonempty sound data in this range;
native assembly separately rejects overlap with the DAC bank at 90000. Music,
SFX and PCM/sample data retain their original addresses. This art is loaded
only during level transitions.

## Music

Electoria uses music ID 8B. Title Screen music retains ID 8A. The S3K
arrangement preserves the independent FM6 offbeat part and uses Sonic 1/2
DAC drums, with the source's additional lower FM5 harmony omitted to leave
the DAC channel available.

## Validation

`test_cttz_terrain.py` independently compares 750,592 native tile words and
375,296 collision contacts against all twenty source variants. It checks
pixels, priority/flips, night layout differences and unchanged shared tables.
`test_transition_archives.py` proves exact reconstruction of 176 native
assets and 3,001 existing chunk stripes. Runtime, route, pixel and timing
validation is required separately before publishing a port build.

## Resident 32X bank ownership

CTTZ uses stage bank 6, replacing the mutually exclusive 64,576-byte BGTexture
allocation only during a stage transition. The 68000 supplies the linked ROM
address through COMM4/6; the slave latches it before publishing StageCommitted.
The startup S_OK handshake owns that communication pair before gameplay.
No CTTZ sprite stream is transferred from cartridge during gameplay.

The current packed prefix occupies 62,472 bytes. Its remaining 2,104 bytes and
the existing 22,528-byte StageMaskSpace form a 24,632-byte decoded-pose cache.
Rotation buffers, native animation RAM and sound RAM are untouched. The shared
renderer payload is 258,024 bytes, below its fixed 258,048-byte allocation.

The bank allocates 83 exact original RGB555 color groups to hardware indices
1..83; index 0 stays transparent and 84..95 are unused. Common-object, player,
Tails and HUD palette ownership at indices 96..255 is unchanged. Twenty logical
stage/time palettes point at four deduplicated physical 96-word palette rows.
Original source priority is normalized consistently with the existing Chaotix
sprite banks. The native background remains native MD artwork; CTTZ's bank-local
restore routine clears the 32X layer to transparent rather than drawing a
replacement background.

The arch retains its complete 138-by-105 original canvas. Four 128-by-64 masks
retain its opaque silhouette and native conditional actor-occlusion behavior.
The 4,096-byte masks reside in the packed bank, not the decoded cache.

The D8 platform preserves all 121 inverse XY scales from 256 through 496, not
quantized animation poses. Original SH2 captures, including source-coordinate
probe colors, establish exact separable UV axes for all four flips. The 121
axes deduplicate to 955 bytes. A bank-local sampler reads the current editable
32-by-32 source tile, so artwork changes propagate to every scale. Immutable
per-phase/V-flip keys share the ordinary resident decoded-pose cache; only a
single model/primitive metadata descriptor is mutable. A transparent right
column gives each decoded row an even stride; horizontal reflection moves that
padding to the left without changing any original opaque pixel or position.
The nine door shapes
retain all eight original inverse-Y values through 72 private model selectors.
Their component centers use original signed DIVS truncation. Bank-local code
selects original 8.8 row phase and vertical-flip origin rounding before each
record; the existing vertical reader samples the original resident tile. All
288 shape/scale/flip combinations are checked against independent original SH2
framebuffer captures, including the power-of-two sampling phases.

The codec3 LZ4 extension loops are tested on actual emulated SH2 instructions,
including 255-byte extensions and destination canaries. Codec4 is the D8 sampler.
Its native instruction test compares 480 scaled cases and 504,128 pixels with
the original SH2 framebuffer, plus the ordinary unscaled model. Full integrated
bitmap, clipping, route and NTSC timing tests remain promotion requirements.
