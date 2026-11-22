# Marina Madness ship alignment and supplied buttons

The room-trip controller moved actors forward while the background also scrolled forward. Its original terrain cells remain in place until the final layout commit, so those cells drifted away from the riders.

During a captured trip, background position now follows foreground camera minus controller position plus the captured origin. Existing streaming and delta limits remain active. Destinations, durations, collision and final layout commits are unchanged. Existing MM_RenderX/Y words and MM_TripCameraActive own this temporary transform; completion clears the active flag. Missing controllers also clear it.

## Artwork, palette and memory

Marina Madness now uses the supplied Buttons Floor.png and Buttons Wall.png for floor, ceiling, both wall directions and the ship-launch button, including released and pressed poses. Only transparent padding is cropped; existing anchors and flips are retained. Source extraction contracts remain reference data.

Build-time bank 1999 uses existing common-object palette indices. All twelve opaque supplied colors already exist in that immutable palette; no CLUT entries are added. New button images use the existing common LZ decoder and resident pose cache. Existing Marina streams retain their original encoding. No per-frame cartridge artwork transfers are added.

The packed Marina bank is 58,000 bytes, runtime protection is 55,952 bytes and tail pose cache is 8,624 bytes. The archive uses 360,138 of 360,368 bytes (230 free); all 501 packed atoms were verified against the candidate ROM. The SH2 payload remains 258,404 bytes within its 258,560-byte limit.

## Selected validation

User selected build/resources, visuals and gameplay (groups 1–3).

- Native and SH2 builds passed; native assembly reported zero errors. The existing empty Island raster-include warning remains.
- Supplied-art comparisons passed 40 cases across four times of day and 14,480 opaque RGB555 pixels.
- Full-console ship checks passed all eight trips in solo, Sonic/Tails and Tails/Sonic modes (24 cases), including captured alignment, release, completed-button inactivity and leader swapping after release.
- Existing Marina object checks passed, including button/gate activation, hull carry, all trip layout copies and destinations.
- Release ownership passed 400 cases with exact actor-byte checks for both actor slots.

Evidence: 32x/generated/test-mm-button-artwork.json, mm-ship-alignment-matrix.json, test-mm-objects-auto.json and test-mm-trip-release-ownership-auto.json. Reproduce the trip matrix with tools/test_mm_ship_alignment_matrix.py using ENGINE_TEST_ROM and ENGINE_TEST_LISTING for the desired build.

Tested ROM SHA256: ad317448668170235fc5140a9a96f49302d8d7c3b6b7314118e9a68b6b1e219a (checksum 6698).

NTSC timing was not selected and remains unverified for this change. Visual/gameplay fixtures used PicoDrive; Fusion, ares, hardware and PAL were not verified. SonLVL source-art previews were not changed.
