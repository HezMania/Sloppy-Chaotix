# Placeholder character palettes

Mighty, Vector, Charmy and Espio retain the existing Sonic sprite pixels and
animations. Their temporary colors come from the four user-supplied references
in `artunc/Players/PlaceholderPalettes/`. `Palettes.json` stores swatch indices
0 through D; zero is transparent. Conversion rounds each component to the
nearest hardware RGB555 value. No replacement artwork or lettering was made.

## Palette and memory ownership

`tools/build_clone_palettes.py` generates transition profiles for the initial
party identities and their two renderer channels. The native
`Combi_LoadPalette` transaction follows the existing primary and secondary art
loads. Physical leader/follower swaps keep the same channel/palette association.
Solo placeholder options use their corresponding primary profile.

Each profile preserves the active original character, common objects, HUD,
signpost palette pool and World Entrance's six protected preview colors.
Clone colors use private idle actor slots or exact immutable aliases. Signpost
colors marked dry-only are excluded from actor aliases so submerged actor rows
can still be tinted. Palette and pair-table updates happen while the master is
parked, before the normal framebuffer/palette commit. A palette-only transaction
retains decoded art storage and the Knuckles compressed-art overflow.

There is one shared copy of Sonic's sprite artwork per existing actor channel;
no additional sprite asset memory is allocated. The resident transition code
adds 156 bytes, taking the SH2 payload to 258432 bytes, below the 0x3F200 limit.
The slave stack begins at 0x0603FE00; the payload ends at 0x0603F180.
The steady-state player drawing loops are unchanged.

Profile payload is cartridge-only transition metadata in audited free gaps
starting at 0x3BDC10 (after the Techno Tower object bank) and 0x3CE000
(after Egg Barrier). Assembly guards prevent bank overlap. The final generated
report records the exact occupied lengths. No extra per-frame artwork transfer
is introduced. Marina Madness's packed bank begins at 0x1E5CC0 to accommodate
the slightly larger transition-only water-plan loader without dropping resources.

## Underwater colors

Each party has four exact dry/wet plans, installed into the existing 1024-byte
water workspace when its level/time plan changes. ROM plans share reference
blocks and sparse word/run patches. The decoder supports a maximum reference
depth of 16 and uses one stack word per reference; generated maximum is 11.
These patches are decoded at plan installation, not per sprite or pixel.

Some pairings exceed the 256-entry CLUT with exact submerged shades. With the
user's approval, only affected submerged placeholder colors use nearby existing
darker shades. Above-water RGB555 colors remain exact. `wet_overrides` in
`32x/generated/clone-palettes.json` identifies every approximation. Original
character and level/object colors retain their existing tint rules. Dry/wet
actor mappings remain reversible and wet mappings idempotent.

The catcher preview prizes continue to use the existing Sonic preview art and
palette. The delivered playable character receives its own temporary palette.

## Selected validation

The user selected groups 1 (build/resources) and 2 (visuals). Gameplay and NTSC
performance suites were not selected and were not run for this change.

- SH2 and native assembly; 4MB image size and checksum; audited native archive
  packing and all 501 packed resources.
- All four source swatch sheets, RGB555 conversion, 44 generated party profiles,
  176 reconstructed water plans, and 3120 actor palette-color checks.
- PicoDrive pixel comparisons for 176 party/time combinations and four legacy
  solo placeholder selections. Each comparison checks the supplied Sonic pixels
  in the dry image and across a partial-submersion waterline.
- Six live catcher-delivery visual scenarios (four Sonic-led acquisitions and
  two clone-led replacements), followed by visible color checks after A swaps.
  Overlapping party sprites are separated by the fixture for color comparison;
  this is not a follower behavior or physics test.

Evidence: `32x/generated/clone-palette-resource-verification.json`,
`clone-palette-visual-matrix.json` and `clone-catcher-visual-matrix.json`.
Direct Fusion/ares observation and current-build NTSC timing remain unverified.
