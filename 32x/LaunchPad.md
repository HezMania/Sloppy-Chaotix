# Launch-pad capture and persistent party identity

The grounded leader is captured immediately on stepping onto World Entrance's
launch pad. They stay in the fastest existing rolling animation while the
available follower approaches. A nearby grounded follower is captured
separately. Once the available party has joined, the existing 60-update charge,
ride and physical ejection follow.

Capture uses the existing actor-owner words and pad role bits. Left/right,
jump and A cannot move or swap a captured actor off the pad. The leader's generic
control byte stays clear so ordinary offscreen Tails recovery can still find
the waiting leader. Knuckles' stale glide/slide/climb state is cleared on capture
to prevent it overriding the rolling animation. No new artwork is involved.

Before the destination request, `Combi_CommitPartyRoles` records the actual
leader after an A swap. Stage initialization loads the correct party identities
and placeholder colors. Physical actor positions are not exchanged by this
bookkeeping.

Implementation is in `_inc/World Launch Players.asm`, called by the existing
pad helpers and attraction request. The extension occupies the existing native
ROM gap after the second palette-profile block, below `$3D3B00`. The profile
allocator reserves 2,048 bytes there for these helpers and the blue-ring pickup. No additional native
RAM or actor cache is allocated.

## Selected verification

Build, visual and gameplay groups 1–3 were selected. All 64 functional cases
passed on ROM SHA-256
`f8b9df8352910dac3d9c318c08ad6463fa6a06f1d2caffa02ade352b8b579961`.

Coverage includes all four placeholders as swapped leader and follower across
the five destinations; solo, configured leader, Tails/Knuckles partner and
recovering-follower cases; plus additional time-of-day cases. Assertions cover
capture, blocked movement/swap inputs, changing fast-roll frames, follower
approach, charge, ride, ejection, completed destination loading, party identity,
playable RGB555 colors and resident life artwork before/after launch.

The fixture excludes snapshots taken partway through native position updates.
Ejection is checked against the exact initial velocity and observed subsequent
gravity steps. Independent functional consoles may run together; this runner
performs no timing benchmarks.

Evidence: `generated/launch-spin-palettes-matrix.json`. Current-build NTSC
busy/HUD/slope timing, interactive Fusion/ares, PAL and hardware were not selected
or verified. Earlier launch timing evidence describes the prior scroll fix.
