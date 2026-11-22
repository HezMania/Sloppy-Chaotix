# Amazing Arena button activation correction

The button used a smaller touch rectangle than its shared solid collision:
normal and rolling players could be stopped short of the activation area.
The old center-distance direction comparison also rejected valid overlap on
narrow side-facing buttons. Detection now includes the solid body's existing
eleven-pixel horizontal allowance and one-pixel standing separation, then
selects the contacting face using penetration depths that include player radii.
Wrong-side contacts remain rejected. Artwork, device signaling and the sticky
press latch retain their existing behavior.

User-selected validation: Test 1, button activation only.

- The previous ROM reproduced a missed front-edge press.
- The candidate assembled successfully.
- All 144 controlled NTSC activation cases passed: Sonic, Tails and Knuckles
  mode selections; standing/rolling radii; all four directions; three front
  contact offsets; wrong-side rejection; outside-range rejection; and
  quarter-pixel approaches through the actual native movement, button and
  solid-collision routines.
- Results and tested ROM SHA256:
  `32x/generated/test-aa-button-activation.json`.

Linked-device behavior, paired-player activation, NTSC performance, PAL and
broader regression suites were not selected and were not run. These controlled
contact checks do not certify complete level traversal or gameplay speed.
The native Mega Drive ROM was not rebuilt in this request.
