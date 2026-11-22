# Hybrid 32X target

Run `build32x.bat` from the project root to build `sonic-engine.32x`.
Python 3 and the bundled assemblers are sufficient. `build.bat` still builds
the standalone Mega Drive ROM, `s1built.bin`.

## Division of work

The 68000 retains gameplay, objects, collision, native graphics and input.
The Z80 retains the S3K sound driver. The master SH-2 renders Sonic in both
zones and Techno Tower's additional background; the slave SH-2 boots and waits.
Tails and other objects retain native rendering. PWM sound is not used.
The background appears behind transparent native pixels, preserving the
existing level artwork and its priority rules. It is disabled outside Techno
Tower gameplay, including the title, menus and Green Hill.

## Background assets

`tools/build_32x.py` generates a purple sky, stars and distant industrial
buildings. Edit its palette and drawing functions to change the artwork.
The generated preview is `generated/ttz-background-preview.png`.

The indexed texture is 512 by 240 pixels with a 192-pixel repeating horizontal
pattern. Both framebuffer banks receive the texture when entering Techno Tower.
The renderer updates their 224-line address tables and restores the previous
Sonic drawing area before drawing his next frame. Green Hill uses transparent
framebuffers with Sonic drawn over them.
Horizontal parallax uses one quarter of camera movement; vertical parallax
uses one 256th. The palette has 256 entries using the 32X's 15-bit RGB format.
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
36-pixel radius around its origin, allowing a 72-by-72 drawing area.
There are no pre-rendered angle variants or native Sonic sprite pieces during
normal gameplay, and Sonic no longer requires native dynamic-art DMA.
Debug placement retains its native selected-object preview.

Generated masks preserve occlusion by nontransparent, high-priority foreground
terrain, including flipped blocks. They are rebuilt from the current editable
terrain on each 32X build. High-priority Sonic (such as death animation) bypasses
these masks. Damage flashing, offscreen clipping and Tails-only selection are
supported. Exact sprite-to-sprite interleaving with native HUD/effects is still
a limitation: the 32X sprite pixels composite above the native display wherever
they are not masked by terrain.

## Startup and communication

`boot.asm` supplies the MARS cartridge header and 68000 startup.
`vectors.asm` supplies the fixed six-byte BIOS exception jump slots.
`mars_init.bin` is the unmodified Sega bootstrap copied from the local
`chaotix-master/src/mars/mars_init.bin` reference.

The SH-2 payload is stored at ROM offset $A0000 and copied into SDRAM at boot.
Game code starts beyond the first $10000 bytes to avoid the boot BIOS overlay.
The 68000 sets RV=1 for native cartridge access. SH-2 execution, palette data
and texture reads remain in SDRAM during gameplay.

VBlank publishes sprite state and camera coordinates through communication
registers. An odd/even sequence counter prevents partially updated commands:

| Register | Purpose |
| --- | --- |
| COMM0 | Low byte: frame ID; bits 8/9: background/Sonic enable |
| COMM2 | Startup/reset GO ($FFFF), then angle in high byte; low bits: flip, high priority, layout ID |
| COMM4 / COMM6 | Signed Sonic screen X / Y |
| COMM8 / COMM10 | Published / acknowledged sequence |
| COMM12 / COMM14 | Startup readiness ($3210/$51A7), then camera X / Y |

The 68000 caches startup readiness before reusing its two communication words.
RAM $F586 mirrors submitted layer flags, rather than an independent SH-2 mode
readback; $F584 stores the SH-2 acknowledgement. The master claims framebuffer
access, initializes both banks, and switches
display state during VBlank. The screen-shift register handles odd-pixel
horizontal offsets. Restarting the native engine reissues the startup command.

## Verification

Run `python tools/test_32x.py` after building both ROM targets.
The test checks cartridge headers, bootstrap and payload placement, unchanged
sound banks, startup, Sonic and Tails, audio, movement, spindash, all Green Hill
acts, background enable/disable and reset. It runs PicoDrive in NTSC and PAL
and compares Techno Tower screenshots with the native Mega Drive build.
Reports and captured images are written under `generated`.

Run `python tools/test_32x_sonic.py` for pixel comparisons of all 63 nonempty
retained frames, 32 sampled rotations in both facing directions, edge clipping,
buffer restoration, terrain occlusion in both zones, high priority, damage
flashing, debug placement and Tails-only mode. Both NTSC and PAL are checked.

The bundled PicoDrive core supplies its own boot emulation; no external BIOS
files are required. Each test scenario runs in a separate process because this
core's SH-2 JIT can fault during ctypes-driven unloading. Gameplay tests finish
before the process exits. Physical 32X hardware has not been tested.
target. Edit `artunc/Players/Sonic32X.png` for its upright frames and palette
(up to 64 entries). Tails keeps native rendering. The standard Mega Drive
build continues to use the original sprite sheet and angled frames.

See `32x/README.md` for rendering, editing and verification details.
PicoDrive NTSC and PAL checks pass; physical hardware has not been tested.

## Hybrid 32X build

Run `build32x.bat` to produce `sonic-engine.32x`. The original `build.bat`
continues to produce the Mega Drive version. The 32X build keeps gameplay and
sound on the original processors and adds a 32X-rendered purple sky and distant
industrial skyline to Techno Tower, with slower parallax scrolling.
Green Hill and the frontend retain their native graphics.

See `32x/README.md` for rendering, editing and verification details.
PicoDrive NTSC and PAL checks pass; physical hardware has not been tested.

## Splash and title

The SEGA animation routines, compressed logo art, palette and menu font come
from the local `scrackers-disasm-main` disassembly. Both original animation
variants are ported, using the engine's input, VBlank and S3K sound services.
The SEGA voice sample is played through the existing driver. The title is silent,
as in Crackers; the existing title music remains available through sound test.
The original Sonic 1 SEGA/title routines, graphics, palettes, title objects,
Japanese credits intro and their old plane-editor projects have been removed.

`_inc/Crackers Frontend.asm` handles the screens and menu actions.
`_inc/Crackers Sega Animation.asm` contains the imported animation and decoder.
The SEGA screen temporarily uses chunk RAM for decompression, then level loading
replaces it with terrain. Frontend state uses the background-scroll buffer only
while outside gameplay. Level loading restores the normal video setup and RAM.
Shared HUD, lives, rings, checkpoint and points graphics load directly at level
startup, independently of the title screen and the queued level graphics.
