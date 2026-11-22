# Experimental synchronized boss frame queue

Status: experimental implementation, not release accepted. The published ROM and gated boss menu stay
unchanged until the selected correctness and strict timing checks pass.

The current renderer starts after about11ms of native work. Even a13.67ms
graphics pass cannot fit the remainder of that frame. The proposed backend
overlaps graphics for N with native simulation for N+1 and presents *all*
graphics for N together. It must not merely accept obsolete frames.

## Ownership and timing

1. Two native slots occupy FF3C00..FF5FFF,4608bytes each. This allocation needs
   an executable audit of every arena layout, dynamic remap and chunk writer.
   Source mutable chunks at FF6000..FF7B7F remain untouched. Control state may
   use audited FF7B80..FF7D7F. The strict observer separately owns working
   FF7FF0..FF7FFF, published snapshots FF7FA0..FF7FBF and selector FF7FC0.
   The AA/CTTZ animation-atlas region at9000 is not general queue storage.
2. Each slot has an epoch, full ticket, state and bounded owned payload. Native
   prepares the32X descriptor/poses before BuildSprites destroys visibility
   authority. Descriptor data must not be reconstructed from later live state.
3. GPU input remains immutable below slot+$400; MD command storage starts at
   +$400. Native capture can proceed independently while GPU receipt is pending.
4. At the following VBlank, the existing visual-production callbacks run at
   their original cadence, but their VDP writes are captured into that same
   slot. This includes VSRAM, CRAM, H-scroll, SAT, H-interrupt registers, streamed
   tile words, animations, DPLC/debug uploads and source raster callbacks.
   Input, music and simulation-side work retain their cadence. Capture must
   acknowledge/clear the producer's pending work exactly once.
5. Captured jobs contain actual bytes and destination/autoincrement/order.
   Pointers into C700/C780/CF80 or a changing layout/chunk map are insufficient.
   A completed MD slot is immutable until presentation or an explicit drain.
6. Master uses immutable ObjectFrame for active drawing; ObjectCommitted and
   matching descriptor/binding hold the next frame. A pending slot cannot be
   replaced while still owned. The8 legacy sequence IDs are not a monotonic
   full16-bit counter. Binding uses an explicit full ticket and scene epoch.
7. GPU marks READY only after objects, players, HUD and staged palette finish.
   Native may ARM only that ticket/epoch with a completed MD slot. It records
   the armed MD slot before requesting the GPU swap. Master acknowledges ARM
   only once the framebuffer request is actually queued.
8. Native VBlank compares the physical framebuffer-bank latch and commits the
   matching armed MD command stream at that same blank. A render-ready frame
   alone must not flip independently. A request received during blank waits
   for active display before arming the *next* blank, avoiding a late flip
   after the native consumer has already run.
9. Native next-packet upload occurs after the previous frame is ready/armed,
   while Master waits for the physical flip and Slave can receive data. Never
   start an unbounded transfer or abandon a partially issued ARM. An overload
   holds ownership/backpressures and fails timing; it must not overwrite a
   slot or silently drop a presentation/gameplay update.

Proposed odd command family:6021 configure,6025 bind,6027 arm,6029 drain/reset.
Existing stage/HUD/object transfers remain transactional. READY may use a
distinct even ACK token containing the expected ticket's low3bits because
only two slots can be live, but full ticket/epoch validation is mandatory in
the ARM request and shared ownership. Do not infer 'newer' from COMM8.

## Palette and barriers

The32X CLUT is global, so back-buffer drawing must not recolor the visible
front buffer. One512-byte frame-owned CLUT shadow is sufficient because GPU
drawing remains sequential: initialize from the current front palette, apply
this frame's boss/HUD/player palette changes there, commit after the physical
swap during blank, then reuse it for the next frame. Reserve the final512bytes
of boss-only StageMaskSpace for this shadow (normal decode prefix22016bytes;
active particle prefix5632bytes after its16384-byte pool). Ordinary level mask
ownership remains unchanged. Every raw/decoded/particle resource bound must
be rechecked; no per-frame cartridge artwork is allowed.

Loading, resident-bank replacement, retry, exits and character-bank changes
must drain/park before invalidating epochs or repurposing RAM. An already
armed physical swap retains its matching MD slot until committed. Pause may
finish an armed frame, then holds; it must not advance visual producers or
consume future raster work without a corresponding descriptor. Debug writes
must be captured as well, rather than bypassing the queue.

## Staged implementation and evidence

First implement MD capture with same-frame replay, comparing actual VRAM,
CRAM, VSRAM, source pending flags and raster state against the legacy path.
Then integrate the explicit binding/READY/ARM backend, initially on custom
arenas3/5/7, and extend it to all boss encounters after write-path coverage.
This is an implementation milestone, not a partial release.

Keep original sprite/RGB555, independent polygon/layer and2048-particle proofs;
verify moving native markers, both players, HUD, palette changes and camera
against the same ticket. Use unchanged strict NTSC thresholds and long windows
without state saves as well as the existing probes. Worst-case VDP capacity,
render+transport time, queue-full behavior and all transition/debug barriers
must be proven. A finite queue cannot conceal sustained work above16.67ms.

## First capture milestone

`TEMPfolder/boss-md-capture.32x`, SHA256
`dc2c02be59fd509fb7e76f71f2f45ac24f35964c136240ce14aa8320d1a990b3`,
keeps the overlap backend disabled. Native test byte `FF7D7E=1` selects only
same-frame capture/replay for encounters3/5/7. Count `FF7D1A` and sticky error
`FF7D18` prove the path executed. Normal modes remain legacy.

The controlled full-VBlank oracle passes nine attack points per encounter,
27 cases total: full physical VRAM, CRAM, VSRAM, all32 hardware VDP registers,
native palettes, scroll/SAT sources, camera/animation state and original boss
work/query chunks. Both branches start from identical state and halt after
one actual VBlank callback. This isolates correctness; saved-state branching
and disabled interrupts are not performance evidence.

Two additional row/column streaming cases intentionally force foreground and
background redraw flags. These expose genuine differences in the final DMA
source registers15/16: all display bytes match, but CPU replay retains the
previous DMA source. Keep all register checks and preserve the final DMA
register side effects before accepting this milestone. The original DMA
command-buffer RAM latch also needs its exact producer side effect retained.

The oracle originally mislabeled emulator chunk7 as hardware registers. The
primary [state format](https://github.com/libretro/picodrive/blob/master/pico/state.c)
and [video structure](https://github.com/libretro/picodrive/blob/master/pico/pico_int.h)
establish that chunk7 is emulator/audio bookkeeping; chunk8 begins with32 VDP
registers. Corrected reports use chunk8. Emulator/audio phase is diagnostic
only. No actual display-byte or hardware-register assertion was weakened.

## RAM-DMA replay and first live pipeline

Candidate `boss-pipeline-guards` SHA256
`e7ff4ad4526f507e424d53a7ed1ef6c9c9f4d8c095381c0a3e4bb04793044b6b`
passes all33 corrected hardware cases, including the six forced terrain-stream
cases. Replay now transfers immutable slot bytes from RAM and restores each
slot's original final DMA source registers and native command latch. The
normal gameplay path also runs the original pending raster callback once
after DPLC; it previously ran only in the separate paused handler.

The first live queue continuously owns/captures/arms/presents matching full
tickets. This is not enough: SSZ still produces only600 updates/presentations
in1,200 video frames. The physical-buffer observer now samples the native MD
presentation count/ticket at the same interrupt point as the hardware bank
latch, avoiding a false comparison with a later live-RAM phase. It still makes
no state saves/loads and keeps all timing limits unchanged.

On `boss-early-pump` SHA256
`332dec535a0119d7adda601b445b3d0c1996f400908f282c27c5e2ccc67ce2e7`,
CTTZ has551 updates/presentations and maximum hold3 across1,200 video frames;
all1,200 atomic MD/physical-bank/full-ticket consistency checks pass. An earlier
cache-corrected candidate gives Kai1,200 updates/presentations with no hold,
but busy attacks/ring loss and the final candidate still require validation.
Do not equate the isolated Kai control with all-boss acceptance.

## Implemented SH2 control ABI

`boss-frame-pipeline.asm` owns an uncached96-byte control/descriptor block.
The active ObjectFrame, PackedFrame, HudFrame and StageFrame remain immutable;
ObjectCommitted and a separate descriptor hold the pending frame.

-6021 configure: COMM0 epoch, COMM2 enable. Configuration requires no active,
 pending or reserved binding.
-6025 reserve: COMM0 full ticket, COMM2 epoch, COMM4 expected final legacy
 COMM8, COMM6 native slot identity. Reserve precedes HUD/object transfers.
 Publishing that exact final even packet commits its descriptor and ownership.
-7200|(ticketLow3<<1) reports CAPTURED;7000|(ticketLow3<<1) reports READY.
 These short tokens do not replace full ticket/epoch validation.
-6027 ARM: COMM0 full ticket, COMM2 epoch, COMM4 expected physical FS target.
 FFFF is a diagnostic accept-the-READY-bank option. The command ACK follows
 an active-display framebuffer request and VDP readback. Duplicate ARM is
 idempotent; wrong epoch, ticket or target bank does not authorize a swap.
-6029 drain: COMM0 next epoch. Unarmed work is cancelled; an armed physical
 flip completes before ownership and the physical palette target are released.
 Deferred commands continue servicing an already queued slave raster worker.

A pending binding cannot be overwritten. Native may compute the next slot
concurrently, but its transport begins after the preceding ARM acknowledgment;
while Master waits for the physical flip, Slave accepts the pending payload.
All palette-target pointer accesses are uncached. Only shadow writes bypass
physical CRAM permission waits.

The E7FF4A stationary actual-COMM fixture passes on SSZ, CTTZ and Kai: full
identity/epoch/bank rejection, duplicate ARM, reservation/configure guards,
mid-binding drain, full pending queue, READY without a flip, unchanged visible
CLUT before ARM, one physical flip with matching full CLUT, and stale ARM
rejection after drain. FrameStillCurrent remains unpatched. Full2048-particle
SSZ/CTTZ fixtures also preserve every512-byte shadow byte through repeated
flipped births and cache release. These establish ownership correctness, not
end-to-end native/GPU synchronization or NTSC acceptance.

A runtime cache-capacity fixture now checks the actual loaded header and
control values. It deliberately detects the earlier packedUsed-register
clobber (87095 claimed bytes versus34472 actually owned in ordinary SSZ).
The corrected build must pass that fixture and ordinary-player regressions
before integration is accepted.

## Stage-entry fixture boundary

Live test stage requests now execute through `test_level_entry.request_stage`
inside a native player callback, restoring that callback before requesting
restart. An optional encounter byte changes at the same boundary. Nonzero
stages use World_ApplyPending at GM_Level; stage zero uses this project's
Revision1 early restart check. The maximum26-byte request stub ends before
F600 and follows the existing38-byte motion-marker stub without overlap.

The earlier external FE10 write could interrupt an already-running publisher:
its packet retained BBZ camera/object poses while the new stage identity loaded
SSZ artwork. Global BBZ model93 then interpreted SSZ descriptors as RLE and
overran memory. A decoder-bound diagnostic captured the invalid source before
the flood. Merely guarding publisher entry or resetting a later level-entry
queue did not fix that artificial mid-transaction write. Deferring the request
to the simulation boundary passes the unchanged full201672-pixel ordinary
player fixture and all five zones' actor/native-marker phase checks on332D.
No production guard, object removal or relaxed pixel assertion was adopted.

All nine actual transition mask streams also pass the real SH2 decoder with
266464 exact output-byte checks and untouched output-tail/512-byte canaries.
Their current codec5 output does not depend on a stale width/height argument;
the proposed nibble-height explanation was disproved for these streams.

## Combined source-columns candidate: 3767754D

The immutable `TEMPfolder/boss-source-columns.32x` retains default-off
experiments and disabled new encounter menu entries. Its full-VBlank MD
capture oracle passes all33 branches across encounters3/5/7, including
physical VRAM/CRAM/VSRAM/register bytes, producer side effects and forced
terrain streams. Peak owned stream is1812/4608bytes. Exact-fill/overflow
capture tests preserve all canaries and reject partial records.

Strict no-save timing is still failing. SSZ with exact source column output
(4-byte Hscroll,80-byte VSRAM,8B04) produces600 updates and600 matching physical
presentations over1200 video frames. Kai busy produces1203 updates and1203
matching physical presentations over1800 frames, maximum hold2, with six
32-ring bursts and32 real collision candidates for each player. No HUD/object
exchange timeouts occur, and every measured MD/full-ticket/physical flip
comparison agrees. Thresholds remain unchanged. Synchronization success is
not full-speed acceptance.

The Kai run observes source camera mode0 throughout; the source provenance of
the experimental column producer is being checked against selector and Kai
controllers before adoption. Controlled column equality does not prove that
the correct encounter reaches the corresponding retail camera callback.

Candidate45EA2D87 restores the original ordinary-scene VBlank paths and passes
the unchanged full five-zone player oracle. It also seeds source camera0104,
as the retail initializer does. Its live Kai busy run observes mode04 and
owned8B00/four-byte Hscroll/four-byte Vscroll, improving to1327 matching
updates/presentations in1800 frames. Maximum hold remains2, so it still fails
NTSC acceptance. Both players have32 real ring collision candidates and all
1800 full-ticket/physical/MD comparisons agree; neither fact closes speed.

Diagnostic CPU probes preserve routine ABI and record native HV counters
without state saves. SSZ player callbacks cost about19 and20 scanlines;
the separate aggregate probe measures about132 scanlines across26 multipart
boss callbacks. Removing the render queue in a disposable diagnostic reduces
native work substantially; that omission is never an acceptance test or a
production change. Queue optimization must retain the exact source records.

## Captured-frame decode ABI investigation

Candidate71BDF617 passes exact native queue/record/capture ABI comparisons,
but long busy runs expose an unready active frame after the master returns to
ReadCommand. The post-measurement dump records active ticket0148, pending0,
READY0 and R2=Command instead of PackedFrame. The captured path lacked the
legacy decoder's input-pointer setup; PlayerBankRefresh can also clobber R2.
The source correction establishes PackedFrame after that refresh and before
DecodeFrame. No frame freshness or ownership predicate is relaxed.

Disposable009406B3 is NOT a valid correction or acceptance artifact. Its
PC-relative load was placed in a BSR delay slot and fails ordinary player
pixels and the strengthened actual-COMM decoded-command assertions. Its
apparent avoidance of the long stall is withdrawn as causal evidence. The
normal canonical source build must pass the decode, sustained-fight and
ordinary regression checks before this issue is closed.

Canonical source candidate1A7008E6 passes the strengthened actual-COMM
decoded-layer/camera assertions for Egg/SSZ/CTTZ/Kai and the unchanged complete
ordinary five-zone player oracle. The pre-fix B9E6 negative control reaches
READY but fails its owned camera comparison, so the new assertion detects
the actual gap. Sustained strict source-build runs complete without the
long71BDF stalled-frame condition. Their remaining speed failures are not
treated as successful NTSC acceptance.

CandidateC3C61CE5 adds both-port input ownership: physical samples accumulate
pressed edges while a simulation snapshot remains immutable. All three
prototype encounters pass fresh cold activation, three real Debug Mode
entry/placement/exit cycles, new epochs, and Start/pause/A-to-hub transitions.
The input change also passes the full ordinary five-zone rendering oracle.
All12 runtime SDRAM bank ownership cases and all33 full MD capture/replay
comparisons pass on this candidate after the additional packing changes.

Strict C3C61 cold Kai normal rendering passes1799 updates and physical flips
over1800 videos, no held presentation. Its six32-ring bursts still fail with
1562 updates/flips and hold1. SSZ normal remains900/1800 with hold1;900 owned
packets contain20632 available pairs but10592 dirty/count-changed pairs, with
247 count changes requiring full updates. These exact observations motivate
ring-floor and owned transport work; thresholds and actor workloads remain
unchanged.

## Independent MD storage and asynchronous ARM: current diagnostic status

Candidate3482A56A moves the MD stream to slot+$400. The GPU descriptor,
HUD, stage identity and poses remain immutable below that offset. Native
capture no longer waits for GPU CAPTURED; physical presentation still requires
the matching full ticket, epoch, MDReady, GPUReady and actual ARM receipt.
All77 seven-encounter hardware replay comparisons and the complete ordinary
five-zone player oracle pass. Ten slot bounds/wrap cases and five World-mode
prefix/latch-ownership cases also pass.

CandidateE48CE360 additionally makes ARM receipt promotion IRQ-atomic. This
fixes a real main/IRQ duplicate-acknowledgement race. It does not by itself
establish full-speed gameplay.

The old host timing reader could stop inside the diagnostic IRQ after copying
the MD count but before updating its physical-flip count. A saved failure at
PC9504C proves that the partially written record caused the apparent2-versus1
commit mismatch. The observer now publishes complete16-byte snapshots through
two diagnostic buffers at FF7FA0/FF7FB0, with a final atomic selector store at
FF7FC0. This allocation excludes the separate hot-code overlay diagnostic.
No timing, full-ticket or presentation threshold is relaxed. Snapshot copies
add interrupt work rather than accelerating the tested game.

With that reader correction, E48CE360 Kai's1800-video busy run passes all1800
full-ticket/MD/physical synchronization comparisons. Both players retain32
actual ring collision candidates across six32-ring bursts, with no object/HUD
timeouts. It reaches1612 updates and physical flips, hold1: **NTSC speed fails**.
SSZ remains900/1800. Fresh native phase observations place its NativeReady
publication around scanlines253–255, after the224 VBlank capture deadline.

A disposable full-record FIFO writer,2E349FD3, preserves every queued pose but
conservatively marks all pairs instead of computing sparse dirty bits. SSZ
still reaches900/1800. This experiment is not adopted into production source.
The published ROM and new-boss menu gate remain unchanged while speed and
remaining lifecycle/visual/gameplay acceptance work are incomplete.

The complete E48CE360 normal-fight sweep uses Sonic/Tails, cold entry, requested
FIFO,1800 videos and the corrected atomic observer. Every encounter passes all
1800 MD/full-ticket/physical synchronization comparisons with no object/HUD
timeouts. Speed results are:

| Encounter | Gameplay updates | Physical flips | Maximum hold | NTSC acceptance |
| --- | ---: | ---: | ---: | --- |
| Egg Barrier | 1351 | 1350 | 1 | Fail |
| Botanic Base | 1458 | 1458 | 1 | Fail |
| Speed Slider | 900 | 900 | 1 | Fail |
| Amazing Arena | 1787 | 1787 | 1 | Fail |
| Techno Tower | 904 | 904 | 1 | Fail |
| Weaponized Selector | 1757 | 1758 | 1 | Fail |
| Metal Sonic Kai | 1800 | 1799 | 0 | Pass, normal workload only |

Egg Barrier deliberately ignores the FIFO request and retains its proven
acknowledged-pair format. Kai's normal pass does not supersede its busy-case
failure. No new encounter is release-enabled on the basis of these results.

CandidateD57E04BA (`boss-depth-pause-v2.32x`) adds an exact256-word priority
lookup, pause flushing and scene-scroll pinning. The priority lookup passes
12288 actual68000 comparisons covering every priority plus1440 existing raw,
scaled and dissolve cases against immutableB9E6, including all768 pose bytes,
registers and CCR. Identical16-call batches improve raw46.46→44.53 scanlines,
scaled62.00→60.02 and rectangle47.73→45.79. These are routine-cost observations,
not gameplay acceptance. Strict SSZ remains900/1800; CTTZ reaches913/1800 with
hold2 and also fails. Pause hardware-image proofs are still in progress.

DisposableB2A9B14A additionally removes all unused dirty-mask calculation from
the full-FIFO record path while retaining every pose. It still yields SSZ900/
1800 and is not adopted. No sparse-transfer path or acceptance threshold uses
that diagnostic's conservative/incomplete dirty information.

CandidateC02465D1 (`boss-sprite-save.32x`) retains the depth lookup and avoids
the three-register save/restore for SSZ/CTTZ sprites which do not use sliced
art. EB_Record already preserves those registers; the original post-record
D0/CCR results remain intact. Both the12288-priority sweep and1440 existing
queue comparisons pass. SSZ still reaches900/1800; CTTZ931/1800 with hold2.
These micro-optimizations have not closed the native deadline.

D57's pause implementation passes nine actual Start pause/unpause cycles
across SSZ/CTTZ/Kai: all physical VRAM/CRAM/VSRAM/display registers, the displayed
32X framebuffer and full CLUT stay stable for20 paused videos. DMA-only
registers19..23 are excluded from the display-image comparison. Disabling
only FinishNativeReady reproduces a VSRAM mismatch, providing a causal negative
control. All seven encounters also pass three actual cold/debug cycles each.
These are correctness results; they do not supersede the timing failures.


Latest candidate 2158D367 (`boss-cttz-circular.32x`) retains exact FIFO records,
source collision high-water bounds and specialized steady SSZ panels. CTTZ
source55 now uses the existing row encoding with repeated-row offsets; its
original decoded pixels and all particle births remain exact. Bank13 alone
retains decoded cache entries across wraps, evicting overwritten allocations.
Actual SH2 allocation/data/canary proofs pass 4710 calls; original-source,
clipped geometry, particle lifecycle and seven-encounter COMM proofs pass.
Shared SH2 code/data is 258444 bytes under the unchanged 258560-byte ceiling.

Strict no-save 1800-video Sonic/Tails CTTZ tests still FAIL: normal 1029
updates/1028 physical flips; busy six ring bursts 900/899. Both have a two-video
maximum hold. Every sampled ticket remains synchronized with physical MD/32X
presentation, with zero exchange timeouts. Busy mode retains 38 actual collision
candidates for each player and up to 45 native ring records. This improves the
normal 1008/1007 result slightly but does not establish full-speed gameplay.
New encounters remain release-disabled; the published ROM is unchanged.


Diagnostic 25174F57 (`boss-main-md-credits-v2.32x`) extracts the custom3/5/7
native visual producers into an interruptible, RAM-only main capture. Physical
MD replay/32X latch, input and music remain in VBlank. Physical IRQ credits
permit at most one successful simulation start per IRQ interval, with no
blocked/reserved duplicate charge. Default opt-in remains off (FF7D79), and
release/menu activation remains blocked. Code uses guarded existing FF audio
padding096C00..097000; only340 bytes096C00..096D54 are allocated. Original audio
and PCM outside this padding are byte-identical. NativeHigh3B1D00 leaves42 ROM
archive bytes; shared SH2 remains258444 under258560. No diagnostic095000 gap,
SDRAM stack boundary, palette capacity or graphics ownership is relaxed.

576 actual CPU scope/register cases,9 seeded stale-state cold cases, both-port
input/IRQ credit tests and scoped cold/debug/pause/hub reentry hardware tests
pass. The earlier A8EF candidate is a negative control: its ColdEntry omitted
the fresh flag reset, exposed by the seeded test. V2 ordinary player/source
regression passes201672 pixels. Full MainProduce-vs-original hardware parity
is still pending. These are correctness checks, not speed acceptance.

Strict 1800-video normal results (updates/physical flips) are SSZ1787/1786,
CTTZ1313/1312, Kai1800/1800. Only Kai's normal scene passes. Busy six-burst
Sonic/Tails runs are SSZ1135/1135, CTTZ994/993, Kai1705/1705; all fail. Their
maximum hold is now one video, but absolute gameplay/presentation rate remains
below the unchanged1798 minimum. Busy real ring candidates peak44/39/32 per
primary player. No HUD/object exchange timeout or ticket mismatch was observed.
