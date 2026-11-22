# Marina Madness Act 2 water

Zone/act `$0501` uses a fixed water plane at world Y `$072E` (1838),
configured by `MM_WaterHeight` in `_inc/Level Water.asm`, for all four times
of day. Other stages keep their existing behavior.

Both physical actors retain the engine's underwater gravity, jump, hurt and
entry/exit responses. Air lasts 30 seconds at 60 gameplay updates per second,
independently for each actor. Surfacing and large air bubbles restore it.
Pause stops gameplay clocks; debug refills air. The leader receives the warning
music and drowning animation; a drowning follower returns with fresh air.
Speed Shoes continue to compose with underwater movement limits.

## Supplied 32X artwork

The editable, original PNG sheets are in `artunc/Water32X`:

- `Splash.png`: seven frames, four updates per frame, on entry and exit.
- `Surface.png`: three frames repeated across the viewport, eight updates/frame.
- `Bubbles.png`: animated sources and the large breathable bubble.
- `Countdown.png`: growing bubbles, outlined digits, then orange digits 5 to 0.

Each character has its own countdown controller. The final twelve seconds
produce a new number every two seconds. Small bubbles are decorative. Every
third bubble emitted by a source is breathable; collecting one changes air
and its clock without setting movement locks or standing flags. Sources are
currently placed at `(0AF0,07B0)` and `(05D0,07B0)`, and emit every 96 updates
when near the viewport. Sources stop emitting when outside the nearby viewport. Bubble wobble uses
a local age-based triangle wave, preserving MM's audited ability to skip the
unrelated global platform-oscillator update.

`tools/build_water_art.py` imports the original pixels and converts their
colors directly to RGB555, retaining transparency and sprite pivots. New
models 77–107 extend the existing MM model table; earlier IDs remain stable.

## Palette ownership and waterline

Native terrain uses the existing wet palette at `$FFFFFA80`, rebuilt after
palette cycling by subtracting one native color step with saturation. Its
H interrupt switches palettes at the waterline.

The 32X uses four exact 256-entry dry/wet CLUT plans. Source colors are shared
only when their RGB555 values, including priority, are identical. No colors
are quantized to make room. The plans use 250/251 entries. HUD entries
116–123 and 240–255 retain their original colors; MM backdrop entries 64–79
have wet counterparts at 80–95. Each wet RGB555 color is:

`original - ((original >> 2) & 0x1CE7)`

The packet carries the viewport waterline plus one, clamped to 1–225; zero
means water is disabled. The renderer tints only world pixels below that
line. This includes Sonic, Tails, Tails's separate tails, enemies, monitors,
rings, spikes, shields and effects. Roles do not depend on which character
leads. HUD pixels touched by a world tint region are repainted afterward.

Both SH2s divide the final tint pass into even/odd rows. Eight-pixel dirty
bins restrict the work to visible sprite regions; rows above water are
skipped. Worker states 7/8 identify the water pass. Fully submerged common
rings use a pre-tinted resident source. Crossing rings combine dry/wet rows
in temporary SDRAM before the ordinary fast sprite blit. Bubble/countdown
stream palettes are tinted once on activation; only their above-water
portions require an inverse map when they cross the surface. Both mirrored
source-cache entries are invalidated when temporary pixels change.

## SDRAM and transition ownership

The renderer payload remains 257,980 bytes, below the unchanged `$3F000`
limit. Dispatch routines occupy existing boot-code gaps. The MM bank retains
its existing 64,576-byte allocation. Its largest decoded background now uses
27,200 bytes: day rows are deduplicated in 8-bit form; night rows are
deduplicated in 4-bit form (24,480 bytes). Both restore the exact source image.
The MM runtime uses 55,216 bytes before its 1,280-byte wet-ring source; the
remaining bank tail and the first mask segment belong to the pose cache.

The inactive 22,528-byte native-mask workspace is partitioned during MM:

| Offset | Bytes | Owner |
| --- | ---: | --- |
| 0 | 15,232 | Decoded sprite pose cache |
| 15,232 | 4,224 | Resident compressed water art (4,176 bytes used) |
| 19,456 | 3,072 | Water CLUT/maps, dirty bins, lookup data and state |

Within the water workspace: 0–511 holds the selected CLUT; 512–767 the
inverse effect map; 768–1023 the wet map; 1024–2143 the dirty bitmap;
2304–2815 the wet night-background pair lookup; metadata begins at 2944.
The slave may use the bitmap area as temporary sprite pixels **before** the
postpass clears and owns it. Rendering and postpass ownership do not overlap.

Water art and its selected palette plan load during stage/time activation.
Gameplay draws and decodes use SDRAM exclusively. Transition background RLE
uses the hidden framebuffer as temporary input, then the normal frame prepare
replaces it. No water-art cartridge transfers occur per gameplay frame.
Leaving MM2 restores shared colors, original water-stream palettes and the
ordinary cache layout. Native World/spring code was moved into existing
pre-`$80000` ROM padding; sound banks retain their fixed address. ROM size
remains 4 MiB.

## Validation

The release attestation pins the tested ROM and listings. Checks include
native air/refill/countdown behavior, exact player and object waterline pixels
(including mirrored poses), all four times of day and character modes, both
framebuffer banks, all MM source models/palettes and background restoration,
and the shared player/object/HUD/slope timing suites.

Busy water tests combine both players, 32 lost rings, two bubble sources,
large air bubbles, mouth bubbles, entry splashes, the waterline and both
countdowns. Existing timing requirements remain unchanged: at least 598
updates and presented frames per 600 NTSC frames, and no renderer hold longer
than one frame. Passing assembly alone is not treated as timing evidence.
