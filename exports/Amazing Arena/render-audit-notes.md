Amazing Arena original rendering audit

All visible unique apparatus/enemies use the 32X. Theme bitmap banks are 41, 54, 60, 61 and 72; controller meshes 5/6/7 are flat original polygons with full 8-bit rotation. Keep invisible region/control objects invisible. AA008 subtype1 uses original bank41/frame20: its 128x64 arch bitmap conditionally occludes actors, without a solid collision response. RAW sprite commands store bank in oSprite.lowbyte and frame in var20.highbyte; compound commands use var20.highbyte as bank. Command9 links are colored lines, and commandA rectangles use a flat color, not bitmap indices.

The generous bitmap sample includes all theme-bank frames plus shared spring/power art: 106,422 raw rectangle bytes, 46,432 lossless RLE pixel bytes and 74 complete 20-palette color signatures. Final component closure/code/metadata still needs measurement. All colors fit the existing stage range0-95; common sprites now occupy96andabove.

A 64,576-byte AA bank fits unused cartridge space at F0000..FFC40. The existing 4MB image has654,924 bytes of explicit padding in seven areas. Native AA terrain must be deduplicated/compressed/repacked; do not assume an8MB mapper. Existing BGTexture and the inactive22,528-byte native-mask workspace can be reused on transitions. Load art/code once; no per-frame cartridge reads.

The source palette/light controller has odd time phases and a mandatory power flag. Translate its palette effects within AA/native-terrain ownership rather than copying all original CRAM across player/HUD/common colors. Dense original parent origins peak at5 per320x224 viewport, before generatedchildren. Full-speed evidence must retain598/600 gameplay and at-most-one-frame hold limits.

Implemented stage3 bank: 32,572/64,576 bytes; 54,532 decoded-pose cache bytes; 79 exact color signatures; 94 models. The 2,128-byte stage-specific polygon kernel is resident with art. Permanent SH2 payload257,568/258,048. GPU/source checks pass both regions; full-speed busy validation is ongoing and must pass before shipping.

