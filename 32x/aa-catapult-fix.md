# Amazing Arena catapult launch correction

The original Chaotix catapult impulses are -10, -12 and -15 pixels/update,
repeated across six variants (`sub_89DCBC`, `dword_89DCF4`). These strengths
remain unchanged. The engine's shared SSZ launch helper marked the impulse as
a button-controlled jump; Sonic_JumpHeight then clamped it to -4 pixels/update
when jump was not held. The catapult now clears that jump-control flag for
actors it actually launches. Other launch objects keep their existing logic.

User-selected validation: launch trajectory only.

- Before: the released-jump case reproduced truncation on the first air update.
- After: 36 NTSC controlled trajectory cases passed: six variants, Sonic/Tails/
  Knuckles mode selections, and jump held/released.
- Each case executes real catapult compression/launch and the shared native
  Sonic_JumpHeight/ObjectFall routines, comparing every ascent update against
  an independent fixed-point gravity calculation. Rise is 233.594, 335.156 or
  521.812 pixels under the engine's existing gravity, independent of jump hold.
- The 32X candidate assembled successfully. The test ROM SHA256 is recorded in
  `32x/generated/test-aa-catapult-trajectory.json`.

These are isolated vertical-physics checks, not complete level traversal.
Contact/recoil, paired activation, terrain interactions, NTSC performance,
PAL behavior and broader regression suites were not selected and were not run.
The native Mega Drive ROM was not rebuilt in this request.
