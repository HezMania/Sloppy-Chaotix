# Knuckles

The 32X build offers Knuckles (mode 4) and Knuckles & Tails (mode 5), after
Tails & Sonic in Options / Player. Sonic & Tails remains the startup default.
The native build retains its four existing player modes.

The 32X Options menu also reserves slots 6 Mighty, 7 Vector, 8 Charmy and
9 Espio. These are solo Sonic clones. Their identity is stored separately in
v_placeholdercharacter ($FFFFFF97), while v_playermode remains 0 so existing
physics, partner flags, artwork and HUD use unmodified Sonic behavior.
cs_playerchoice is the transient Options index. No new art or render bank is
allocated. Placeholder validation is intentionally limited to Options selection,
labels, wraparound and remembering the choice when reopening Options.

Knuckles uses original S3K artwork and RGB555 colors, lower jumps, gliding,
turns, wall climbing, wall jumps and ledge offsets. Tails retains his existing
AI, animations and jump height in paired mode. Jump, release, then press jump
after the initial ascent to glide; hold jump to continue. Up/down climbs a
grabbed wall; jump leaves it. With Debug Mode enabled, use A or C for jumping
because B retains the debug toggle.

## Assets, memory and palettes

Local editable reference assets are in artunc/Players/Knuckles. The life HUD
uses the supplied Life32X.png unchanged, including its K.T.E. lettering.
Do not synthesize lettering or artwork to fill missing assets.

build_32x_knuckles.py preserves all 63 selected original upright poses.
Six size-grouped decoded cache buckets occupy 7,360 of Sonic's existing 11,260
cache bytes. Compressed art occupies SonicPixels plus 2,721 bytes at
SonicCache+7,360. Tails' streams, descriptors and decoded cache remain resident.
Transition loading clears caches before installing the bank, then invalidates
pose IDs. No extra actor-art SDRAM or per-frame cartridge transfers are added.

The cartridge copy occupies initial scratch/cache bytes of the boot image.
They remain immutable load sources after runtime scratch is cleared. The
68000 parks the master with its bitmap disabled; slave command $6011 installs
the bank. First-boot loading explicitly releases the slave startup wait, so
World Entrance receives Knuckles art before its first visible frame.

All 15 opaque Knuckles colors remain exact. Shared matches are reused; six
new colors occupy Sonic slots 162-165 and 170-171. World Entrance protects
shared actor matches 125 and 151 as well as the ordinary actor slots.
The supplied HUD's four additional colors occupy 225, 233, 236 and 238.
Duplicate Tails colors move to exact matches 241, 169, 172 and 123. Both pixel
pair tables and the original HUD are restored when changing characters.

MM2 has four exact dry/wet palette plans; the HUD remains dry. Flat actor
caches record the first wet source row in their cache-ID high word and
translate only rows crossing the waterline. Species-specific inverse maps
restore dry indices. Rotated/scaled poses restore dry source pixels and use
the framebuffer compositor. Pretranslated sprite outputs are palette fixed
points, preventing repeated tint where sprite rectangles overlap.

The MM bank tail owns 6,656 bytes of wet rings, monitor bodies and icon cells,
plus 512 bytes of inverse actor maps. These initialize only on transitions or
palette changes. Object-cache capacity excludes this 7,168-byte range.
The existing 3,072-byte water workspace owns color maps, dirty bins, night
lookup and metadata, including actor skip flags, row bounds and inverse-map
pointers. The compositor scans only affected rows and skips HUD scans when
those rows cannot touch it. Plan changes invalidate all three actor caches.

Backdrop-buffer keys include the resident art bank and time of day. This
prevents old images or transition RLE scratch surviving between zones with
matching time settings. Source graphics and original colors remain unchanged.

## Validation

Use immutable ENGINE_TEST_ROM, ENGINE_TEST_LISTING and ENGINE_TEST_SH2_LISTING
paths. Run test_knuckles_release.py with KNUCKLES_TEST_MODE=4 and 5. It checks
real menus, cold World Entrance pixels, poses, mirroring, rotation, supplied
HUD pixels, movement mechanics, bank restoration, every stage, moving slopes,
underwater gliding with a 32-ring burst, and paired World Entrance busy scenes.
Also run the shared player/object/HUD/slope and full water regression suites.

Limits remain at least 598 gameplay updates and 598 presented frames over
600 video frames, with no renderer hold longer than one frame.
