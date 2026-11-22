# Blue-ring monitor and recoverable full-loss ring

Monitor subtype 10 (`$0A`), the actual placed Chaotix blue-ring monitor, arms a
one-use full-ring-loss pickup. Its existing blue-ring face is retained. SonLVL
labels identify subtype 10 as the blue-ring effect and subtype 8 as goggles.
The initial implementation mistakenly wired subtype 8 instead, while subtype 10
still recalled the partner; the activation correction below fixes that mismatch.

While armed, the 32X HUD uses `artunc/Objects32X/Blue Rings HUD.png`, including
the small ring beside the blue lettering. Normal and debug HUD modes both carry
the effect state. The activation does not expire on a timer and repeated monitors
rearm it without stacking charges. It resets on normal level initialization.

The next actual ring loss consumes the activation and replaces the entire burst
with one 24px ring. It stores the full 16-bit counter, including values above
the ordinary 32-ring burst limit. Collecting it adds that value to any rings
collected since the hit. Existing 100/200-ring extra-life thresholds are honored.
Shield-only damage does not consume the effect. The shared team ring counter
owns activation; either character can claim the dropped pickup once.

The pickup has the existing lost-ring gravity/bounce behavior, adjusted for its
12px radius. Collection becomes available after 30 updates; it expires after
256 updates and blinks near expiry. It uses the supplied four rotating views
and two collection sparkles in `artunc/Objects32X/Recoverable Ring.png`.
No artwork was generated or enlarged. The fourth rotating view is an exact
horizontal mirror of the second and shares its stored pixels.

## Rendering and memory ownership

All new graphics are resident in SDRAM during gameplay. Existing RGB555 common
object/HUD palette entries match the supplied colors; no level-palette reduction
or per-frame cartridge artwork transfer is used. The blue HUD comprises six
8×16 cells appended to the resident glyph bank. The larger ring uses previously
empty common model IDs 46–49 and 77–78, with the existing resident RLE decoder.

The eight-byte HUD payload is unchanged. Its acknowledged command is `$4001`
normally and `$4003` when the blue effect is armed. The slave commits the flag
with the payload; the master captures it with the same pose sequence and includes
it in HUD reuse state. Debug sprite counts keep their existing payload bits.

The legacy common-RLE decode buffer now reuses `BGTexture+46080` for 1,920 bytes.
Only legacy bank 0 enters that decode path, and its background texture ends at
46,080 bytes. Chaotix banks use their own multi-pose caches. The legacy source key
is invalidated on art-bank changes because another resident bank can overwrite
the shared buffer. Tests include returning to the same legacy source key after
a Chaotix bank visit. Cartridge-only metadata in corresponding ROM padding is
unaffected by writes to its SDRAM copy.

The renderer image is 258,404 bytes, within the unchanged 258,560-byte limit.
Stack addresses, timing thresholds and actor cache sizes are unchanged. Native
helpers share the existing extension below `$3D3B00` with launch-pad helpers;
the palette allocator reserves 2,048 bytes for this extension. The activation
byte owns the previously unused `v_scroll_block_2_size` location `$FFFFF7F2`.
The pickup's private timers/value occupy object offsets `$34/$36/$38/$3A`.

## Selected tests

The user selected build/resource, visual and gameplay groups 1–3. All passed
on the 4MB ROM with checksum `$E935`, SHA-256
`d5d5c9abbaf58a26d7c0426ca5daeb51216401d7e6c6b5df3ddeaeafb56dc14c`.

- Native/SH2 assembly, checksum and resident-memory boundaries. The existing
  empty Island raster include warning remains. All 501 packed native resources
  passed verification. Existing life-icon/placeholder palette resource checks
  passed for 44 profiles and 176 water plans.
- 3,648 independent source-pixel resource comparisons for both supplied sheets,
  model geometry, mirroring, RGB555 colors and alpha.
- Eight HUD cases, 18 ring/sparkle frame cases and 6,062 live opaque-pixel checks
  in PicoDrive. These cover normal/debug HUD, active zero/nonzero counts,
  clearing the small HUD ring, actual loss and legacy/Chaotix bank returns.
- 24 real-68000 gameplay scenarios: full restoration for counts 1–65,535,
  intervening pickups, no double award, pickup delay, expiry, repeated monitors,
  both actors collecting, shield retention, six partner selections, zero rings,
  restart reset and the next hit reverting to a normal 32-ring burst.

Evidence: `generated/blue-ring-resource-verification.json`,
`generated/blue-ring-visual.json`, and `generated/blue-ring-gameplay.json`.
Fixtures: `tools/verify_blue_ring.py`, `tools/test_blue_ring_visual.py`, and
`tools/test_blue_ring_gameplay.py`.

NTSC busy/player/object/HUD/slope timing group 4 was not selected and remains
unverified for this revision. PicoDrive's use of the NTSC console mode is not
a full-speed gameplay benchmark. Fusion/ares, PAL and hardware were not checked.

## Subsequently requested NTSC timing

These historical timing windows used the original subtype-8 reward fixture.
They measured the blue-ring effect but did not verify breaking the actual
subtype-10 monitor. Timing was not rerun after the mapping correction below,
in accordance with the user's new groups 1/2 selection.

The user subsequently authorized group 4, including actual damage and large-ring
collection with Sonic and Tails together. These checks passed on the same ROM
SHA-256 listed above; no engine changes or ROM rebuild were needed.

| 600-frame case | Gameplay updates | Presented frames | Longest hold |
| --- | ---: | ---: | ---: |
| GHZ, Sonic collects | 600 | 600 | 0 |
| Busy Botanic Base, Tails follower collects | 600 | 600 | 0 |
| Speed Slider slopes, Sonic leads/collects | 600 | 600 | 0 |
| Speed Slider slopes, Tails leads/collects | 600 | 599 | 1 |

Totals: 2,400 native gameplay updates and 2,399 presentations across 2,400 NTSC
video frames. All cases retained the existing minimum 598 updates/presentations
per 600 frames and maximum one consecutive renderer hold. No thresholds were
changed. HUD and object submission failure deltas were zero in every window.

Each window executes the actual rising monitor contents, arms the blue HUD,
invokes the real damage routine and creates exactly one 137-ring pickup. The
designated character claims it through normal collision, restoring all 137
rings and displaying both sparkle frames. The HUD and both player callbacks
remain active throughout; independent native submission and decoded-pose checks
meet the existing 598/600 limit for both visible characters.

The three busy cases add 32 ordinary small-ring physics/render objects with
claims disabled so the large-ring award remains independently measurable.
Invulnerability flash timers are held at the existing busy-fixture values
(primary 127, follower 123) to keep both sprites drawn; the selected collector's
timer is released for normal collision. Players otherwise retain real physics,
AI, terrain, camera and animation. Slopes record 458 and 490 grounded curved
frames, with more than 128px of actual motion in each case. Stage loading is
outside the measurement windows.

Fixture: `tools/test_blue_ring_ntsc.py`. Full evidence, including visibility
samples and the isolated hold, is in
`generated/blue-ring-ntsc-verification.json` and its four per-case reports.
These are PicoDrive console-frame/cycle-budget results; interactive Fusion/ares,
physical hardware and PAL remain unverified.

## Actual-monitor activation correction

The screenshot's blue-ring icon is monitor subtype 10, not subtype 8. The
original ROM creates the correct subtype-10 reward when that monitor breaks,
but routes it to partner recall, leaving the blue-ring activation clear.
Earlier reward-only fixtures used subtype 8 and missed this placement mismatch.

Subtype 10 now routes to `BlueRing_Activate` before the Chaotix-only zone guard,
so the same monitor also works in native levels. Subtype 8 returns to its existing
goggles default. The monitor art and all level placements remain unchanged.
The recall helper remains available to other objects. Both active SonLVL INI
definitions, the BBZ XML fallback and their generator use the corrected labels.
Future blue-ring gameplay/timing fixtures now request subtype 10.

The user selected only groups 1 and 2 for this fix. Both passed on checksum
`$F5AD`, SHA-256
`cb9122b44839331c32df07040bfa649d07c58f609bd0aa79cbcb1d7d7b056008`:

- Native assembly, checksum, ROM boundaries and all 501 packed native resources.
  The resident SH2 renderer matches the prior published ROM byte for byte.
  The existing empty Island raster include warning remains.
- Regression reproduction: the prior ROM fails the actual placed Act 1 monitor
  test after successfully breaking it and emitting its subtype-10 reward.
- Ten end-to-end cases: the first actual blue monitor from each of the five
  Botanic Base layouts, with Sonic-led and Tails-led pairs. Normal rolling
  collision breaks the monitor; its reward activates the exact supplied blue
  HUD; real damage stores 70 rings and normal collision restores them.
- Twenty-five focused gameplay cases, including full-count restoration,
  one-use behavior, shield retention, either actor collecting and a negative
  check that goggles subtype 8 does not arm the effect. Supplied pixel/resource
  checks and corrected SonLVL subtype definitions also passed.

Fixture: `tools/test_blue_monitor_placed.py`.
Evidence: `generated/blue-monitor-activation-fix.json` and ten per-case reports.
NTSC timing group 3 was not selected and was not rerun for this corrected ROM.
Tests used PicoDrive; interactive Fusion/ares and hardware remain unverified.
