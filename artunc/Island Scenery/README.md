# Isolated Island opening

Five source camera sections0..4 are retained. Sections0/1 share a64x8 foreground but use distinct left/right camera intervals; neither is discarded. Original section palettes progress Morning, Morning, Day, Evening, Night. The playable adaptation uses the original Door Into Summer score newly ported toS3K Music8D with S1/S2 drums throughout; the source's short cinematic opening cue is omitted with its cinematics. Tutorials and Practice Mode are excluded.

All five SonLVL entries share `artunc/Island Shared Terrain.bin`, `map16/Island Shared Full.bin` and `map128/Island Shared Full.bin`. Edit these once to update every section. Each section's canonical layout is `levels/islandN-md.bin`; the normal builder aliases both runtime variants to this canonical file. Editor-only unused background row pointers are zero, as required by SonLVL's S3K reader. Native compilation recreates original repeating background rows without changing visible pixels. Both editor profiles have been loaded through the actual SonLVL API.

The native renderer uses a lossless64-byte row-pair dictionary: two contiguous8px tile rows per16px block-row. Horizontal and vertical helpers preserve512px/256px plane wrapping and the256-byte C700..C7FF staging allocation. Original sprites are resident in the independent32X bank with their RGB555 colors; there are no per-frame cartridge sprite transfers.

Native scenery owns9F20..9FDF only. Its22 signed16.16 accumulators occupy9F20..9F77. The16-group object registry at9FE0..9FFF is cleared once after layout loading, including retries, and is never cleared by ordinary scenery initialization. Palette cursors use F650..F67F, state uses FFA0..BF, and original fixed phase time uses FFDE. There are no original native tile animation programs or animation pixels in these opening sections; only CRAM33,46,47 cycle. The compiler asserts absence of mutable tile roles before any static tile deduplication.

Three newly needed solid profiles use previously unreferenced shared slots194,195,196 (original Chaotix88,78,77). Existing active indices remain unchanged. Unreachable nonsolid source metadata for unused tutorial shapes is not promoted into new collision profiles; actual opening solid responses are checked against the original ROM.

Source proofs cover original pixels/flags, all used solid profiles, variable layout widths, the complete row dictionary and actual VDP writes. Timing claims require the separate strict busy/player/HUD/slope results, with thresholds unchanged.
