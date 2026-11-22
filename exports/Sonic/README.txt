SONIC SPRITE EXPORT

Sonic Sprite Sheet.png is the editable sheet using the current default Sonic & Tails palette.
Sonic Sprite Sheet - Sonic Only Palette.png uses the Sonic-only palette with identical pixel indices.
Both are indexed PNGs with 16 palette entries, transparency at index 0, and no scaling or filtering.
The labeled guide is for reference; edit the clean sheet, not the guide.

Layout: 16 columns, 64 by 64 pixel cells, origin at (32,32) in every cell.
Frames 00-57 are the 88 base frames, including the intentionally empty frame 00.
The last six occupied cells, SD0-SD5, are the Sonic 2 spindash frames.
The remaining cells on the last row are blank. Frame names and source mappings are in CSV/JSON.
All frames face the source direction; the engine mirrors them at runtime.

Keep the original dimensions, cell positions and pixel scale when editing.
Preserve palette index 0 for transparency and use nearest-neighbor scaling for previews.
To change shared palette colors, use an indexed-color editor's palette-edit mode.
The .gpl files list the 16 palette indices and original Mega Drive CRAM values.
A Mega Drive palette line has 16 entries, including the transparent entry.

Source tile sheets are also included. Multiple animation frames can share source tiles;
changing one frame in isolation can require splitting shared tiles when importing later.
Exporting does not modify the ROM, art, mappings or palette files.
Edited sheets are not automatically imported by the current build process.

Regenerate with: python tools/export_sonic_sprites.py
