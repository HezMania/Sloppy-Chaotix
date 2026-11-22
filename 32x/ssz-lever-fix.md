# Speed Slider launch lever

The original Chaotix Obj2_026C release at loc_8A3FBA checks each character and
passes vertical velocity $FFF10000 (-15 pixels/update) to sub_88FB26. There is
no independent bumper cooldown after its animation. The engine's equivalent
is Object $50, SSZ_Obj26C, with its existing 35-update wind-up and 32X artwork.

Two problems were reproduced in the previous shipping build:

1. The shared SSZ_Launch helper set actor byte $40 to a button-controlled jump.
   Releasing jump then made Sonic_JumpHeight clamp the -$F00 impulse to -$400
   on the first air update, producing a small bounce.
2. SSZ_BounceActors left an eight-count cooldown, but the lever called it only
   once per animation cycle. Its next activations consumed that cooldown and
   produced no launch instead of counting it down each gameplay update.

The lever now uses SSZ_LeverLaunchActors. It checks both eligible actors at
release, retains the original -$F00 impulse, and clears the button-jump flag
only on actors actually launched. Its existing animation owns re-arming; the
unrelated bumper cooldown does not gate it. The shared launch/bounce helpers
and other objects are unchanged. No artwork, palette, SDRAM allocation or
per-frame cartridge transfer was added.

## Selected tests

User selected tests 1 and 2 (trajectory; activation, partners and re-entry).
The old ROM reproduced both failures in a controlled native test. The fixed
candidate passed 34 controlled real-68000 cases in the NTSC PicoDrive core:

- Six complete ascent trajectories: Sonic, Tails and Knuckles, jump held and
  released. All ascent updates match independent 8.8 velocity / 16.16 position
  calculations under the existing $38 gravity. Every case rises 521.812 pixels.
- 21 activation cycles: three consecutive launches in each solo/pair mode,
  including reversed Tails/Knuckles leadership, with a stale bumper cooldown
  deliberately present. Each retains the existing 35-update wind-up and all
  four visual frame IDs, launches contacting actors, and does not teleport them.
- Four outside-contact cases remain idle.
- Three release-contact cases: neither actor, only primary, or only partner
  remains at release. Only the remaining contacting actor is launched.

The 32X build completed with zero errors and the existing empty
Island_RasterFine4 warning. These are isolated production-routine fixtures;
they are not full-level traversal or a gameplay-speed benchmark. NTSC timing,
busy renderer scenes, PAL behavior, broader regressions and native-only ROM
rebuild were not selected and were not run.

Reports: generated/test-ssz-lever-baseline.json and
generated/test-ssz-lever-fixed.json. Fixture: tools/test_ssz_lever.py.
