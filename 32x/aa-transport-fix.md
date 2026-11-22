# Amazing Arena transport endpoint reboarding fix

The transport's routes and endpoint release were correct in isolation. In
Act1, however, it automatically boarded stationary passengers again immediately
after arriving and began another trip after its120-update hold.

In AA_Obj01C's wait-for-passengers-to-leave state, AA_Touch returned contact in
CCR carry. Restoring obWidth/obHeight with MOVE.B cleared carry before BCS read
it. The platform therefore reset to idle every update, even with riders still
aboard. SCS now retains the contact result across the dimension restoration;
the platform stays in its released endpoint state until riders leave its range.
No path data, velocities, artwork or hold durations were changed.

## User-selected tests 1 and 2

- Before: reproduced Act1's automatic return trip with normal Sonic-and-Tails
  physics. The strengthened endpoint-state assertion also failed immediately.
- After: 104 controlled journeys passed. All24 source variants were checked
  outward and back with solo Sonic and paired Sonic/Tails. The other four
  character modes were checked on variant0 in both directions.
- Every movement update was compared with the original durations and fixed-point
  route velocities. Each endpoint was held150 updates without re-capture.
  Paired checks include one rider leaving while the other remains, both leaving,
  regained movement and boarding again for the return trip.
- Live Act1, using normal player physics and original placed objects: release
  occurred at video frame633 and the platform remained released/stationary
  through frame2199 with both riders still present.
- The 32X candidate assembled successfully. Tested ROM SHA256:
  0a696a4ef934643ecf3bdc33e434a2e4de2efdc27c8c4e7f26ccb4a7e787d1a7.

Reports: `32x/generated/test-aa-transport-release.json` and
`32x/generated/test-aa-transport-live.json`.
NTSC timing, PAL and broader regression suites were not selected and were not
run. The live functional check does not certify gameplay/presentation speed.
The native Mega Drive ROM was not rebuilt in this request.
