# Super music, stars and main-ROM bosses

Published: `sonic-engine.32x`. SHA256: `4dc2e38bb160e36561d3a21a1f5f9300855dad7819a1ba502014a59bf32a0239`.

All four selected test groups were performed. **Not all timing tests passed.**

## Build/resources: passed

Assembly, checksum, ROM mapping and all 4,694 asset records passed. Fixed a reclaimed-ROM boundary that overwrote 38 bytes of Speed Slider arena art; retained assets are now guarded and only declared FF padding is reclaimed. Archives were repacked without discarding artwork.

Shared renderer: 258,540 bytes against the unchanged 258,560-byte limit. Three star descriptors add 24 bytes; original art and headers reuse existing actor memory. Compressed packets load once during transformation, before water/palette/helper data and presentation are restored. There are no per-frame cartridge art transfers. Normal banks restore the empty common-model aliases.

The original Sonic 2 score uses command `$D7`, the fixed sound bank and the existing 8,192-byte driver. Original kick/snare samples and matching PSG envelopes are retained.

## Audio/visuals: passed

- Two complete music loops, original five FM parts, active PSG and two intentionally silent PSG tracks, audible PCM and original drums.
- Ring/hit/checkpoint interruptions, one-up return, invincibility/water restoration, swaps, expiry and hub restoration.
- Four star cases: both actor channels, 5,072 original dry pixels and 1,936 partially submerged pixels; six-frame cadence, following/trailing, low-speed cleanup and reversion. Dry/submerged screenshots reviewed.
- 41 Super regressions: party palettes, all four Marina Madness times, 200 original pose/facing combinations and two source-pixel motion synchronization cases.
- All seven boss entries visually reviewed; exact source art and entry/retry captures include the repaired Speed Slider arena.

## Gameplay: passed

Thirteen Super checks cover activation, protection, pause, swaps, death takeover, reversion, transitions and non-Sonic exclusions. Stars allocate only during fast running/rolling; their ownership byte is `$FFFFF7F5`. Inactive standing/walking incurs no extra star callback. Super's per-update actor selector saves only its two clobbered registers; reversion retains its full bank-loader register protection.

All 28 boss-menu cases passed: seven bosses, solo/paired modes, ordinary/held-A Debug eligibility, retries and paused hub/title exits. These checks do not revalidate every existing attack and defeat sequence.

## NTSC: mixed; thresholds unchanged

Requirements: at least 598 updates and physical presentations per 600 video frames; maximum one-frame hold. No snapshots occur within timing windows.

**31/33 Super windows passed** across day/night levels and hub, all partners, transformations, real ring bursts, slopes and synchronized players/objects/HUD. Passing minima: 599 updates, 598 presentations, maximum one-frame hold. Fast stars without a ring burst passed 600/600 with both Tails and Knuckles, exercising every visible star frame.

Two high-speed slope/ring-burst windows remain failures:

| Pairing | Updates | Presentations | Maximum hold |
| --- | ---: | ---: | ---: |
| Sonic/Tails | 568 | 568 | 2 |
| Sonic/Knuckles | 573 | 571 | 3 |

The previous pre-music/stars ROM fails the same fixture at 568/568 and 570/570. Isolated diagnostics identify the existing fast ring-burst workload. These failures remain recorded; thresholds were not lowered.

**4/14 boss windows passed.** Ordinary Botanic Base, Amazing Arena, Selector and Kai passed. Ordinary Egg Barrier, Speed Slider and Techno Tower, plus all seven busy boss windows, fail the same targets. Full-speed boss gameplay is not established.

Runtime checks used PicoDrive NTSC 32X. Fusion, ares and real hardware remain unverified.

## Evidence and rollback

- `32x/generated/super-music-stars-verification.json`: final hash-pinned results, including failures.
- `32x/generated/super-stars-release-boss-verification.json`: boss menus, visuals, resources and timing.
- `32x/generated/super-stars-ring-diagnostics.json`: baseline and isolated comparisons.
- `sound/s3k/generated/test-super-music.json` and `super-sonic-preview.wav`: audio evidence.
- `TEMPfolder/pre-super-music-stars-main.32x` and matching listing: previous published build.

