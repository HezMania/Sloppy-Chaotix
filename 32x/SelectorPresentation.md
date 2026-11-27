# Selector presentation ownership

The Selector camera actor uses retail camera field `$32` as its absolute Y
target while field `$3F` bit 2 owns the pan. The native adapter consumes that
target and clamps the result to the source top/bottom limits. DeformLayers
applies that target through the normal camera commit, preserving the old/new
positions and the foreground frontier-row flags. Committing before scrolling
hid the camera displacement and left wrapped selection-board rows visible
during attacks. This runs without requiring player movement or a jump.
Both revision entry paths also clamp Selector's initial camera to its left
boundary before uploading terrain; the normal player-follow dead zone could
otherwise leave the room 104 pixels left of its fixed `$B00` camera. Kai's
camera path is unchanged.

The original lift/bumper uses Mega Drive mappings `9BE8E8`, `9BE918`, `9BE948`,
`9BE95A`, and `9BE972`. A native display companion follows the original collision
actor at `CB_Work+2`, reusing the existing resident World Entrance packed art,
mapping shapes, and palette/priority bits. It owns one native object slot and
adds no sprite-art transfers or new palette slots. The five existing attraction
display companions remain separate.

Retail `loc_8A7FA8` converts the two World Entrance side launchers to
kind `$110`, classes `$800`/`$802`. Standalone entry recreates their original
placements from `src/stages/world_entrance/Objects.bin`: `$B38,$D0` and
`$C08,$D0`. Their original class callbacks publish `CB_Work+$16/$18` for
segmented attacks; leaving those anchors absent made the source read address
zero as an object. Each launcher has one source slot and one native display
companion using the existing `9BE95A` packed World mapping. No new artwork,
palette range, or render bank is allocated.

Retail `src/mars/mars_data_2.asm`, `unk_20A04CD`, loads bank `$4B` at source
palette offset `$60` and bank `$5A` at `$3C`. The Selector importer now uses
those exact offsets. Kai later reloads `$4B` at `$3C`; its separate bank and
reference snapshot retain that assignment. The small Metal Sonic sprite stays
on the 32X with original shapes and RGB555 colors.

The existing Selector render bank remains 42,596 bytes, resident in SDRAM,
with 95 local colors in the existing CLUT 0–95 ownership range. Common object,
player, and HUD slots above 95 are unchanged. No per-frame cartridge art loads
were introduced.

Validation for this change is recorded in
`TEMPfolder/selector-presentation-results.md`. Groups 1–3 were selected;
performance was not retested and earlier NTSC failures remain unresolved.
The subsequent framing, row-refresh, and side-anchor checks are recorded in
`TEMPfolder/selector-attacks-results.md`, also restricted to groups 1–3.
