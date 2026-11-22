# Build tools

`build_32x.py` generates the enhanced Techno Tower background and assembles the
SH-2 payload. Run the root `build32x.bat` to build the complete 32X cartridge.
`test_32x.py` checks both ROM targets using the bundled PicoDrive core.
`build_32x_sonic.py` packs the upright Sonic sheet and generates foreground
occlusion masks. `test_32x_sonic.py` checks actual SH-2 sprite pixels, rotation
and visibility behavior in NTSC/PAL.
See `../32x/README.md` and `32x/README.md` for implementation and tool sources.

The game uses its original ASM68K assembler. The S3K sound sources additionally
use AS 1.42 Beta build 212 and p2bin, copied from the local s1disasm-AS reference.
AS's license is in `as/COPYING`; its message files must remain next to `asw.exe`.

`build_sound.py` builds the sound banks and exports Z80 addresses for ASM68K.
`test_sound.py` is an optional headless Genesis Plus GX libretro integration test;
supply your own core DLL as its argument. Neither script creates backups.

`test_objects.py CORE_DLL` checks native object slots, child chains, spawning,
deletion, movement, act reloads and the GHZ boss event.
`test_terrain.py --reader-only CORE_DLL` checks the compiled collision adapter
on current edited terrain without requiring the original conversion fingerprints.

`build_title_art.py` converts the editable title PNG into native tiles, map and
palette using only the Python standard library. Run it after editing that image.
`test_frontend.py CORE_DLL` checks both Crackers splash sequences, the reference
title layout, menu navigation, sound test, act selection and PAL startup.

`test_shared_art.py CORE_DLL` compares gameplay VRAM with decoded source graphics
for HUD, lives, rings, checkpoints and points after starting each GHZ act.

`test_32x_objects.py` checks the supplied ring, monitor and spike graphics against
actual 32X pixels in all three zones (NTSC/PAL), including native foreground
masks, restoration, mirrors, clipping, collection, monitor rewards and damage.
