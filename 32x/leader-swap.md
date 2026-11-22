# Player leader swapping

During ordinary paired gameplay, controller 1 A transfers control to the follower.
Neither identity is moved to the other's position: fixed-point position, velocity,
radii, facing, animation, airborne/rolling state and character abilities follow
their original character. The camera and life icon/name follow the new leader.
Holding A causes one transfer; release and press again to transfer back.
B/C retain their normal actions. Solo A retains jumping. Pause A/B navigation
and debug A object cycling keep their existing meanings.

The configured pairing is unchanged, including the default Sonic and Tails.
This supports Sonic/Tails, Tails/Sonic and Knuckles/Tails in both directions.
Fresh level initialization uses the configured pairing's original leader.
A transfer is ignored while a character is hurt/dead, respawning, captured,
under object control, or while the leader's grow/shrink effect is active.

## Implementation and ownership

`Players_CheckLeaderSwap` runs before `ExecuteObjects`. It exchanges actor data
between the existing primary/follower slots while retaining the role callbacks.
Character subtype selects Tails versus the resident Sonic/Knuckles bank in either
slot. Knuckles physics and animation now accept either role. Tails' separate tail
and the Island role indicators follow actual actor identities.

Follower bookkeeping and delayed history are reseeded at the new leader without
resetting either actor's movement. Native solid/platform ownership is transferred;
the former leader receives a follower platform carry anchor before its first
callback. Hybrid collision candidates are rebuilt for the new roles. Underwater
air and tick counts follow the characters; warning-music transitions follow the
new leader. Shared powerups and their expiry timers remain owned by the leader.

There are no new sprite banks, graphics transfers, CLUT owners or SDRAM allocations.
The existing level-entry bank selection and RGB555 palettes are unchanged.

## Selected verification

User selected groups 1 and 2. Build: zero errors, with the existing zero-length
Island_RasterFine4 resource warning. Final candidate passed 95 functional cases:

- 50 controlled real-68000 cases: exact physical-state exchange in both directions,
  input masks, unavailable/captured states, solid ownership, shared and separate
  moving/swinging platforms with continued carry, Tails' tail identity, Knuckles'
  glide/animation across roles, and underwater air/speed-shoes state.
- 36 live paired cases across modes 1, 3 and 5: standing, running and airborne
  transfers, held-A behavior, separated-player camera follow, actual supplied
  32X life-icon/name pixels, C jumping, repeated transfers and follower recovery.
- Nine live solo cases across modes 0, 2 and 4: A/B/C jumping and identity retention.

The controlled call harness does not establish full-game timing. Live functional
checks used the NTSC PicoDrive core, but no timing benchmark was selected or run.
NTSC gameplay/presentation thresholds, busy-case timing and the native-only ROM
remain unverified for this change. No timing threshold was changed.

Early fixture failures were corrected (libretro A-button mapping, solid-field
offset, solo readiness and a direct call to a jump routine that unwinds its caller).
The final reports below are all passing and refer to the published ROM hash.

See `generated/leader-swap-verification.json` and `tools/test_leader_swap.py`.
