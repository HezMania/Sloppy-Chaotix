# Super Sonic validation

Historical results for the initial movement port. Current music/stars and main-ROM boss results, including timing failures, are in `SuperMusicStarsTests.md`.

Main ROM: sonic-engine.32x

SHA256: `21cb681ee99feb58466692c44fff3734483ac031f6a46c5926070946da7ac1be`

All four user-selected groups passed. The main ROM and listing were updated from this exact tested candidate. Previous main ROM: TEMPfolder/pre-super-sonic-main.32x.

## Build/resources

Assembly, checksum, source bank contents,65 transfer lists,13 party profiles and208 private wet fur entries passed. Renderer payload: 258516 bytes against the unchanged258560-byte boundary. Actor artwork/metadata reuse the existing allocations. The64-byte clipped-span helper is resident in actor SDRAM.

## Visuals

38 palette/render cases passed, including solo play, all six partners, reversed initial pair configurations and all four underwater times of day. 200 original-pose/facing cases checked 132,040 original pixels in both renderer channels. 270 optimized/reference rotation comparisons covered 13,464,960 pixels. Dry comparisons required whole-frame parity; underwater comparisons covered the entire actor footprint including its transparent margins, while the independently animated surface outside that footprint was excluded.

## Gameplay

- 49 rings rejected.
- 50 rings / second jump / no Emeralds; independent blue-ring state.
- enhanced speed parameters and actual high jump.
- leader protected from damage.
- pause stops ring drain.
- Super identity and protection follow follower after A swap.
- swap back retains Super.
- hub transition clears Super.
- death reverts Super and surviving partner takes over.
- paused B returns to title with Super cleared.
- solo A second jump transforms.
- original Sonic2 Super spindash release boost.
- Knuckles and all four placeholders cannot transform.

## NTSC performance and synchronized presentation

29 windows totaling 17,400 video frames passed, including 24 real32-ring bursts, day/night scenes across all seven ported level families/hub, both larger partner loads, transformations, full Super loops with Tails and Knuckles, and the ordinary-player slope regression. Minimum native updates: 599/600. Minimum physical presentations: 598/600. Maximum hold: 1 frame. HUD/object publication failures:0.

Thresholds were unchanged:598 updates,598 presentations and a maximum one-frame hold per600 video frames. Timing windows did not serialize or restore emulator state. Ring-burst initialization completes before measurement, then the ring counter is replenished so Super remains active while the real burst renders. World Entrance intentionally hides the normal HUD; level HUD publication was required elsewhere.

Two24-frame source-pixel voting checks confirmed exact Super/Tails/native-marker phase and alternation. The gold palette clock was held constant only for those classification fixtures, not for the NTSC windows.

## Limits

Runtime tests used PicoDrive's NTSC32X core. Fusion, ares and real hardware were not tested in this pass. Existing level music remains; the Sonic2 Super music and star object were not added. Existing authorized submerged placeholder/shared-color approximations remain where needed; dry colors remain exact.

Detailed machine-readable evidence:32x/generated/super-sonic-verification.json. Test scripts:tools/test_super_*.py. Earlier diagnostic failures are retained in TEMPfolder; they are excluded from the final hash-pinned pass results.
