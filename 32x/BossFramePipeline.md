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

## Recovered continuation record

The committed architecture text above was recovered byte-for-byte from Git HEAD
after an encoding failure truncated the working document. The continuation
record below is reconstructed from immutable ROM/build proofs, the maintained
working-status JSON, test logs and the startup results report. It preserves
verified outcomes; it is not a claim to reproduce the lost uncommitted prose
verbatim. Machine evidence remains in
`32x/generated/boss-port-working-status.json`.

### Current ownership and retained baseline

The native frame slots remain FF3C00/FF4E00, stride1200 hex. The immutable
GPU descriptor/pose prefix ends before400; MD command stream begins400 and has
3584 bytes capacity. NativeReady permits main-owned capture independently of
GPU receipt; original prefix ownership is retained until exact capture.
Input/music and physical commit remain IRQ-owned. Main-capture in-progress
protects capture globals across IRQ even when eligibility changes. Credits
use the physical VBlank counter, consume only successful BeginUpdate and allow
at most one accepted update per physical interval; no synthetic credit/drop.

Diagnostic source ranges95000..95200 and95400..95800 remain separate from
resident helper code95200..95400. DAC-tail code95800..96000 is guarded against
SilentSampleEnd and original FF padding; source audio outside owned holes is
byte-checked. The static native compound map remains96B30..96BF0; credit/FIFO
code below97000 is independently bounded. No SH2 limit3F200 or stack bound was
relaxed. Production menu/pipeline/main defaults remain off.

Retained Sqrt82C53696 preserves the complete original loop with a44-byte
leading-zero prologue at959C0..959EC. Its public integrated proof passes88443
actual68000 cases including exhaustive16bit and32bit boundaries, all15 GPR/CCR.
Its all14 strict matrix is TEMPfolder/ntsc-sqrt-matrix.json. Normal1/4/7 pass;
every busy case fails unchanged thresholds. BBZ busy1683 improves E8711422 but
is below1798. Players/source sync, HUD, paired CTTZ slopes600 and spring32-ring
launch600 controls pass. This is not full NTSC acceptance.

### Immutable candidate history

These rows identify preserved build controls; their existence alone does not
assert correctness or speed. Detailed later proof/rejection records in the
working-status JSON and results reports take precedence over early pending
notes.

| Candidate | SHA256 | Shared bytes |
|---|---|---|
| TEMPfolder/boss-fifo-relocated.32x | `309ec06908a37c2568979ac15d9d7b1ade6164614d1cc040a8d733d62f5eb693` |  |
| TEMPfolder/boss-fifo-payload-loop.32x | `c73accbb5ceea9f1816e97adec8adc11d74e024078e97f5bd190534ed28dbd6c` |  |
| {'rom': 'TEMPfolder/boss-main-md-credits-v2.32x', 'sha256': '25174f576d78b4623f9499364432750b59532a645303a65eb2c2df0ab5ad1e3c', 'release_accepted': False, 'new_menu_enabled': False, 'main_capture_default_enabled': False, 'main_capture_diagnostic_flag': 'FF7D79', 'main_capture_scope': [3, 5, 7], 'shared_sh2_bytes': 258444, 'shared_sh2_limit': 258560, 'native_high': '3B1D00', 'archive_headroom_bytes': 42, 'new_native_code_range': '096C00..096D54', 'audio_ownership': 'Only guarded FF padding096C00..097000 reused; original music/PCM bytes elsewhere unchanged; diagnostic095000..095800 remains free'} | `25174f576d78b4623f9499364432750b59532a645303a65eb2c2df0ab5ad1e3c` |  |
| TEMPfolder/boss-fifo-loop-original-gpu.32x | `8496e6fd28a891d95298acf732c4ce4d612d22be6b0442ceb0c1deb69d076eab` | 258444 |
| TEMPfolder/boss-md-capture-adapters-v2.32x | `544726695082fab862ca503da94349ba1a4e6c7d9dcd29863832ae341b2dbf1b` | 258444 |
| TEMPfolder/boss-mm-caller-capture-guard.32x | `fad0ea13c9cefa1464bff72b5c8fbe0e27fcf637170a2fbe9732818f29276495` | 258444 |
| TEMPfolder/boss-main-all-seven.32x | `fb9ef2b65aab5c3d51455bea83faf38cb7dc975b838ef6a520eba68302cd0aee` | 258444 |
| TEMPfolder/boss-cttz-body-word.32x | `b2370e30edecc5a539f0daca1e3208a377e975564c9b143dfdeed7b4fe560859` | 258444 |
| TEMPfolder/boss-cttz-compound-offload.32x | `b5c41d291b6fcde27844c45f2a800f925a77cb7a01bd16a3b2048bcb09c871db` | 258476 |
| TEMPfolder/boss-cttz-compound-full.32x | `5c4479ceec35a87fe25b4aeaf6f9e6150c6118591c4ae3bcff5943d861ffa505` | 258476 |
| TEMPfolder/boss-compact-buckets.32x | `8cbd73cc2b50ba27c6ee2f55ca99f99956ab01c7fff30aa7d7e0680a13c188b1` | 258004 |
| TEMPfolder/boss-cttz-dynamic-compounds.32x | `2f48450b8550c9de509b1cffa3d2a0c32f5601ee0bf406f88c953c86687f598f` | 258004 |
| TEMPfolder/boss-cttz-lru.32x | `adec4dd5c0c8dd0b80509c3cde674c87ed10aa36fad5c6c34d90986faa1b14ad` | 258484 |
| TEMPfolder/boss-cttz-lru-reset.32x | `6df3a6e7b6aba17d3a5a2ceb1384cbc032a7865fd6fb7f6f8210af605b515440` | 258480 |
| TEMPfolder/boss-hw-early-clear.32x | `9b9211393345508eafa1cf0f59311db3f3f23c9a79fade20170bea0dca821536` | 258044 |
| TEMPfolder/boss-hw-bound-clear.32x | `eabaab4585fd4a4377505a09adac3b8e64b2051f1016240ce696b9b81b032a61` | 258044 |
| TEMPfolder/boss-egg-fifo-baseline.32x | `d25964d0c4f94d7975d3d493591e9254d7a7f770a5e104f68f12089402d13af8` | 258004 |
| TEMPfolder/boss-ring-dirty-boxes.32x | `0591e70e52bffb5fd07448eb596bf5c5b29c21400caaed4e6c647b76aec9229d` | 258004 |
| TEMPfolder/boss-bbz-dynamic-compounds.32x | `cdcea56be4f8e698eede1cc185966b1994d575f2b3c6ae0db2913d335d36e721` | 258008 |
| TEMPfolder/boss-bbz-scroll-cache-ccr.32x | `a4bec5412f3c198c7a25a24c697297d8fd5dedb630d60ab606f6a97d3414875a` | 258008 |
| TEMPfolder/boss-bbz-static-compounds.32x | `12f0652e58d50ec1993516e9777b30ab175c560ac57df2bc6af557f875112fe4` | 258008 |
| TEMPfolder/boss-bbz-static-ten.32x | `f8852bf4f3e1b60498939c7e721fc06208fedab61b1d9008248859a0e7214f46` | 258008 |
| TEMPfolder/boss-cttz-mirror-only.32x | `a05ca26d71d20d24974d9b4301dedca1531a615a55b9d7c1b94cf8d7813576f9` | 258008 |
| TEMPfolder/boss-cttz-resident-purge.32x | `ab95fa17e9904bd200a418ad01f541a1095fca2e8c227e87bf5982995534b673` | 258008 |
| TEMPfolder/boss-optimized-baseline.32x | `e871ecf2acc84256f06c79ceaa0e97db6ecda0139a62f5f5e443f45cf8365065` | 258008 |
| TEMPfolder/boss-ssz-fixed-layout.32x | `45110d67c37afee1f52bc84d333c806a062960f12ddd709ebcb6404762b105c6` | 258008 |
| TEMPfolder/bbz-partner-availability.32x | `b7e1bfd760c6158a4889b0f05f04e3463f491c1eabb9fdd74e0cf0cba5492f9d` | 258008 |

### Confirmed continuation decisions

- Compact4-byte bucket nodes retain128 entries and original source order/LIFO.
  Shared producer and both readers were changed together; actual topology,
  original-source and all7 COMM ownership proofs passed.
- CTTZ and BBZ compound descriptors reserve exactly the original logical N
  records. Two descriptor records plus zero-tag placeholders preserve wire
  count, capacity, palette-pending and partial-draw fallback. Static catalogues
  derive from original retail tuples and actual generated frame maps; known
  dynamic tables are strictly whitelisted. Unknown tables retain native work.
- BBZ static ID9 covers dominant original9D21B4 ten-part data; IDs0..7 are
  original8B3464 suffixes and ID8 is the9D21D4 final pair. BBZ generated/sealed
  Hscroll keys are epoch-owned and promote only successful MDReady/current
  epoch streams. Corrected CCR/slot-epoch checks and original pixel/hardware
  replay proofs passed. Reuse saves immutable command records, not parallax.
- Native full-FIFO RingLoss append and mirrored-word CTTZ components were
  independently proved before E871 combination. E871 ordinary controls and all7
  COMM integration pass, but all busy strict cases fail. E871 normal1/4/7 pass.
- Rejected controls remain archived: per-actor READY polling; adjacent SSZ panel
  batching; LRU cache despite allocator/source proofs; hardware early clear;
  ring dirty anchors; body-word encoding; resident-source purge; directPalette16
  (F6B6 normal1474/busy1014 versus E8711472/1040); zero-word branch
  (613E normal1487/busy1034 versus1472/1040). Performance is not inferred from
  static correctness. F6B6 pose grid completed238/300;62 remain unverified.
- SSZ static offload was implemented with24 retail catalogues/30 tuples,
  owned-FIFO exact reservation and original-frame34 fallback. Native43464 cases
  and rendering ownership proofs passed, but A29C/A1A3/4511 strict comparisons
  exposed other-boss regressions. Final4511 BBZ busy1428 versus Sqrt1683 and
  CTTZ1020 versus1040 outweighed SSZ1146 versus1142. All busy still fail.
  Runtime hooks and AA/SSZ immutable funding changes were rolled back by whole
  ROM identity to retained82C5. Standalone tools/catalogues/proofs remain.
- Data-only funding63B4 deduplicated856B AA row limits and276B SSZ mono rows,
  preserving offset formats/canvas. Expanded-table and source/geometry/default
  Mode5 proofs passed; SSZ/AA strict counts matched E871. Funding was removed
  with the rejected SSZ experiment, not because of an exactness failure.

### Review preview and subsequent BBZ refinement

Preview260E exposes all7 rows with EXPERIMENTAL heading and automatic owned
Mode2/FIFO/Main after Configure. All7 fresh entry/retry without A pass; BBZ/CTTZ
A permission and3 actual debug/resume rounds pass without test flag writes.
Its normal1/3/4/7 pass strict, every busy fails. It remains a separate review
artifact; it never replaced the published F964 ROM.

B7E1 BBZ availability refinement excludes native follower routines6/8 from
capture, preserving live/hurt and other encounters. Selected groups1/2/3 pass:
10 availability cases; solo/paired8-hit defeat/hub; real contact death/retry/
promotion; arena edges;3 debug cycles;100 bridge ownership cases;408 original
pixel cases;104 geometry cases/7.45M pixels; all bank checks. No NTSC tests were
selected for this refinement. NativeEnd3B1BF8/High3B1C00 leaves8 bytes padding.
Separate083D experimental preview retains the original-art rendering payload.

### Startup RV and cold-consume ownership correction

Current7B17 startup preview and gates-off0BB2 base retain RV1 using DREQ1/5/1
in both owned FIFO and legacy Mars_SendObjectBulk. Boot sets RV1; the AA DMA
stub saves incoming control, ORs1 during DMA and restores it. No palette/artwork
or resident-asset change. Native credit/FIFO end96FFE leaves2 bytes before the
unchanged97000 limit; shared/private banks and audio match prior controls.

During live boss cold intent (ModeRequest2, debug off), Mars_ConsumeFrame does
not add legacy consumed4000 to the final even descriptor before Master capture
validation, including the publication-to-ColdPhase1 IRQ window. The existing
owned Mode2 exclusion remains; ordinary/no-request behavior is unchanged.
No new RAM or render path is introduced.

Actual Fusion evidence so far: bosses1 and2 live with player/HUD. BBZ saved
GSX shows Owner4250/Mode2/phase0/Main1/fault0,429 native updates/captures and427
presentations. This is startup progress, not speed/combat completion. The Fusion
RV/MMIO extension offsets are not verified. Bosses3-7 and ares remain pending.
The initially black boss2 image was stale/delayed; a later refresh was live.
Disposable menu-only fixtures preserve original title/levelselect/debug latch/
PlayLevel/startup drivers; eight whole instruction bytes and a74-byte helper in
checked95000..9504A are their only code changes, plus checksum.

Current detailed evidence: TEMPfolder/startup-fix-results.md. Production source
defaults and base packing are restored. Primary sonic-engine.32x remains exact
F96489E7C23EA4D7DB86F707E047A8FAE9C0D702C2D41FCD78FFCBF2E26E7FD3.
Release false; no NTSC tests selected/run in this startup pass.

## RAM handoff correction and partial emulator results

ares found that RV1 written while executing mirror880800 unmaps the next
instruction fetch. Boot already setting RV1 was not a complete safety argument.
ED0DD32B now copies16 bytes to startup-onlyFF0000, executes the RV switch there,
then jumps to low081C. Official1040-byte IP and all render assets/audio unchanged.
Actual ares/Fusion validation on this new hash is pending. Prior7B17 Fusion1-4
are live with players/HUD, but CTTZ5 stalls beforeHUD (GSX preserved);6 waits
and7 remains unverified. See TEMPfolder/startup-fix-results.md. No NTSC tests.

## Current startup validation:10E3 remains experimental

All7 PicoDrive actualCPU/SH2 paired/solo lifecycle cases pass (14 cases), with
63 debug round-trips,180 cold guard cases/real capture race, abandoned Drain
positive and6 protected READY/ARM negatives, and6 resource checks. ActualFusion
current10E3 bosses1/5 are live;5 time19GSX has fault0 and normalcreditwait.
Current2/3/4/6/7 remain pending. Prior7B17 scene entry acrossall7 is separate
from laterboss5game-overDrain failure. Ares10E3 explicitly FAILS firstVINT
8802AE unmappedwithRV1. RAMhandoff retained, noarchitecturalRV0relocation
thispass. No emulatorcompatibility/completion/NTSC claim. Full current report:
TEMPfolder/startup-fix-results.md. PrimaryF964/defaultgates unchanged.


## Current RV0 preview: 3F1D (24 November)

The proper RV0 source-driven fixed-code layout supersedes the historical10E3
RV1 approach. Current review ROM is TEMPfolder/boss-rv0-ssz-state-preview.32x,
SHA256 3f1dfe3c8f96301a5d4046507e85aef514e237a48347434dbb0c2df07bb2f963.
Actual ares/Fusion fixtures reached players and boss/arena scenes in all seven
encounters; ares cold title and Egg warm reset passed. Scene entry is not full
combat/artwork proof: SSZ gray geometry, Kai yellow/gray floor and early ares
Selector background remain visual limitations; CTTZ boss is absent at spawn.

PicoDrive resource/audio ownership,14navigation,7cold/debug,6audio,ordinary
player/HUD and10slope checks passed. Common-object terrain masking fails one
pixel identically on pre-mapping10E3. All seven busy NTSC runs fail unchanged
thresholds despite all1,800 ticket/MD/physical-frame checks per boss passing.
Updates:1395,1418,1121,1415,1016,1205,1714 over1,800 videos. No release acceptance.
Primary F964/default production gates remain unchanged. See the concise current
report TEMPfolder/startup-fix-results.md and automated rv0-3f1d-validation-summary.md.
