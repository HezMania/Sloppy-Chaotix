# Experimental native boss frame ownership

The backend remains disabled unless the diagnostic writes word 2 to
`BPN_ModeRequest` after a custom boss has entered live gameplay. The published
ROM and boss menu are unchanged. The diagnostic now covers all seven encounters:
Egg Barrier, Botanic Base, Speed Slider, Amazing Arena, Techno Tower, the selector
and Metal Sonic Kai. Egg Barrier always retains full acknowledged-pair transport,
even when a stale diagnostic FIFO flag is present.

`32x/boss-pipeline-native-abi.asm` defines the native allocation. The two 4608-byte
slots at FF3C00 and FF4E00 own a full 16-byte player descriptor, stage identity and
resident pointer, HUD payload and up to 128 six-byte object records. Native
controls occupy FF7B80 upward; the MD capture module owns FF7D00..7D7F. Diagnostic
working counters at FF7FF0..7FFF are separate. The unsaved timing observer copies
these sixteen bytes into alternating FF7FA0/FF7FB0 snapshots, then publishes
the completed offset through FF7FC0; host reads use that committed snapshot.
These addresses belong only to disposable diagnostic ROMs. FF F588 is a persistent scene-epoch serial
outside the arena transition chunk clear. Every control/slot reference below
FFFF8000 uses absolute-long addressing.

The descriptor, HUD, stage identity and sealed pose prefix remain immutable
until the actual GPU CAPTURED receipt. Their maximum extent is +368. MD jobs
start independently at `BPN_MDStreamOffset=$400`, leaving 3584 bytes in each
4608-byte slot. MDUsed is an absolute end offset, not a stream byte count.
Slot header0..3F stays intact. MD owns +0E/+10/+12/+14 for original DMA-register
and captured latch literals; native owns pose count+20, previous count+22 and
the optional eight-byte dirty-pair mask+28. Replay restores the old frame's
physical DMA registers while preserving the incoming live `v_vdp_buffer2`
software latch, which may already belong to a newer producer.

The producer seals the descriptor before BuildSprites, allowing an early GPU
upload. EndUpdate publishes the MD owner before setting NativeReady last.
VBlank selects the oldest current-epoch NativeReady slot without MDReady, Failed
or Presented, independently of GPU upload/capture completion. Separate prefix
and MD storage makes this safe without fabricating a GPU receipt. Descriptors
are sent once and their actual CAPTURED receipts are polled asynchronously.
A missing MD owner holds visual producers and their pending flags; input/music
continue. A later simulation update cannot overwrite an uncaptured producer.

READY alone never flips. Main-loop pumping publishes the armed native slot,
full ticket, epoch and target bank before issuing6027. ARM is resumable: both
main and IRQ may poll its exact latched acknowledgment, with a saved-SR interrupt
mask protecting validation, acknowledgment marking and counters from double
commit. VBlank replays only after all readiness bits, actual ARM acknowledgment,
full ticket/epoch/bank and the physical bank latch match. Drain retains an already-armed slot
until this commit, then cancels unarmed work and acknowledges the new epoch.
Scene, pause, hub/title and character-bank paths cross this barrier.

Timeout retains the outstanding odd command. It cannot be replaced by another
transaction until its exact ACK arrives. Capture lengths are zero-extended
before extent arithmetic; address wrap and over-limit writes reject atomically.
Capture overflow marks a failed slot; partial MD bytes cannot be armed.
No successful build or ownership smoke test
establishes NTSC speed.

## Current evidence

On immutable E7FF, the actual native Mode2 ownership smoke advanced all three
prototype encounters without faults. Kai also passed an actual Start/pause/A
hub exit with drained ownership. Parent tests independently verified physical
FS and full MD-ticket progression. SSZ and CTTZ were approximately half rate;
these are failures, not acceptable performance.

The early descriptor upload and late active-display pump remain experimental.
Kai's normal strict control subsequently passed60 Hz, while a busy ring-loss
case failed. All busy cases and existing player/object/HUD/slope regressions
remain required before adoption.

The optional dirty-pair transport is a separate diagnostic, enabled only by
`BPN_UseDelta=1` at FF7BD0. Default0 retains full acknowledged pairs; Egg Barrier
keeps its original policy. Count changes use full reset and full pairs. A stable
count may send exact indexed changed pairs from the owned mask. Original direct
vertex/mesh writers conservatively invalidate every pair. This path requires
actual committed-buffer and gameplay proof before adoption; FIFO is not used.

## Immutable seal and live receipt checks

The pre-BuildSprites seal marks `v_mars_earlypublished` independently of transport
completion. A deferred upload must not cause the main-loop fallback to seal the
same slot again. The second seal would otherwise copy an already-cleared dirty
mask and discard real changes.

`tools/test_boss_packet_seal.py` passed 16 actual 68000 cases on FC8499: zero,
odd and 128-record payloads, all descriptor bytes and GPRs, and a second call
with changed inputs which cannot mutate the original 4608-byte slot or consume
later producer flags.

`tools/test_boss_live_pipeline_packets.py` then ran real boss/player handlers,
a 32-ring burst and a deliberate three-frame upload deferral. On FC8499, SSZ,
CTTZ and Kai passed 85, 86 and 64 sequential comparisons of all 768 committed
GPU bytes respectively. All three showed 32 live lost-ring actors and 32 actual
committed ring draw records, including growth, shrinkage and odd record counts.
The same SSZ test on pre-fix 1CD11D failed on stale moving-ring pairs after the
deferral. This negative control confirms the test detects the lost dirty mask.

These tests serialize SDRAM for byte inspection and establish correctness only.
They do not replace the unsaved physical-FS/native-update timing checks.


## Cold ownership and Debug Mode barriers (prototype)

Persistent native ownership uses `$FFF5AA` (`$4250` when configured), outside
transition-owned chunks. `$FFF5AC=2` requests cold activation for a standalone
encounter1..7; the level-start hook consumes it after loading and clears stale
low-RAM mode words. `$FFF5AE` remembers Debug Mode resume, and `$FFF5AF` owns the
resumable legacy-to-park handoff. These six bytes follow the primary-only-ring
byte at `$FFF5A8` and precede the existing long at `$FFF5B0`.

Before configuring, the native producer completes a legacy packet, waits for
its exact even acknowledgment, requests the visible park and waits for freshly
published readiness markers. During the park handshake the legacy publisher
cannot overwrite the command. An incomplete handoff blocks simulation rather
than discarding a ticket. Configure publishes persistent ownership last; Drain
clears it only after the previous armed MD ticket has physically committed.

Debug entry first presents complete MD-ready tickets (their producer flags have
already been acknowledged), then drains before changing the player into a debug
object. Pending cold park/Configure handshakes are completed before a scene
barrier drains them. Debug
placement and large DPLC uploads use the legacy backend; exit requests a new
parked epoch. All of this remains opt-in and requires cold-entry/debug transition
validation; the earlier live activation tests do not establish these new paths.


## Input ownership

VBlank reads both physical controllers into `$FF7BD2..7BD5` and accumulates
pressed edges at `$FF7BD6..7BD7`. `$FF7BD8` marks the immutable simulation input
snapshot. BeginUpdate copies held/pressed values to the existing controller
variables while interrupts are masked briefly; VBlank never changes those
values during the update. EndUpdate exposes the latest held state and pending
edges for pause handling. Gameplay edges are consumed once; primary Start stays
pending until PauseGame drains the backend. Drain releases the snapshot before
returning to ordinary input handling.

Only the existing selected MD-capture and hold VBlank branches use this reader.
The ordinary controller reader and ordinary branch predicate count are unchanged.

On C3C61, actual 68000 checks passed 256 two-port snapshot cases and 288 actual
controller hardware comparisons against the unchanged reader. Fresh cold entry,
three actual Debug Mode entry/placement/exit cycles and fresh epoch progression
passed for SSZ, CTTZ and Kai. Kai previously lost a B edge when VBlank arrived
after Sonic's control read and the following update was blocked. The shadow
reader preserves that edge. Real Start pause/drain and A hub exits also passed
for all three encounters. These are lifecycle/control checks, not strict speed
or pixel synchronization evidence.


## Owned FIFO diagnostic (default off)

`$FF7BDA=1` selects a complete pose FIFO transaction for owned Mode2 slots.
Egg Barrier and the legacy sender keep their existing acknowledged-pair policy.
`$FF7BDC` retains the slot; `$FF7BE0..7BEB` retain its word cursor, transfer count,
logical even count, phase, full ticket and epoch. `$FF7BEC` is a diagnostic
four-word-group budget; zero selects the normal deadline-limited budget.

After NativeReady, bounded payload continuation is allowed inside blank: all
SAT/scroll producers are complete, and returning immediately to the next blank
would otherwise starve the sender forever. Early uploads retain the VC220 margin.
The sender never disables DREQ while DMA is incomplete. A bounded return keeps
the exact slot and cursor; Drain finishes that immutable payload, waits for600D,
then cancels the unsealed binding through6029. No final descriptor is published
until all object bytes have arrived. Odd-record padding and four additional
zero bytes are written before the immutable seal, never during transmission.

Sega's MAR-32-R4-072294 manual pp23/84/85 requires four-word DREQ lengths,
FULL checks every four words and matched SH2 TCR/DREQ length. The implementation
follows those restrictions. When even logical count2 mod4 needs four extra DMA
padding bytes, the owned/bound slave saves and restores exactly that unused
longword before publishing Count/600D. Thus all768 committed bytes can match the
pair writer without relying on unequal hardware counts or clearing old tails.

Upstream PicoDrive `pico/32x/sh2soc.c` dreq0_do marks the receiver asleep after an
incomplete FIFO group and wakes it on transfer completion. `memory.c` clears the
FIFO when DREQ is disabled but does not complete that sleeping DMA. This explains
the previous four-word abort failure in the audited upstream model; the tested
DLL revision is unknown, so actual-core tests remain authoritative.

Primary references: [Sega hardware manual](https://consolemods.org/wiki/images/e/e9/32X_Hardware_Manual_1994_Sega_text.pdf),
[PicoDrive DREQ implementation](https://github.com/notaz/picodrive/blob/master/pico/32x/sh2soc.c),
[PicoDrive register implementation](https://github.com/notaz/picodrive/blob/master/pico/32x/memory.c).

This protocol is diagnostic only until complete/count/padding/canary,
partial-pause/resume/finish-cancel, live binding, and unchanged NTSC tests pass.


On diagnostic498D, `test_boss_owned_fifo.py` passed all129 counts0..128 against
an independent pair-write expectation for all768 committed bytes. It exercised
actual producer CopyPoses padding, full-frame overrun/partial-render canaries,
full-ticket/epoch rejection, twelve-video-frame partial pauses after four words,
and finish-before-cancel recovery. The paused DMA retains TCR4/376/380 with DE
set; resumed transfers reach TCR0 and CHCR0. No physical hardware was tested.

The unchanged live receipt assertions also passed with FIFO selected: SSZ1800
video frames gave283 receipts/170 full768-byte comparisons/283 immutable active
frames; CTTZ1800 gave340/307/336; Kai180 gave33/29/33. Each included a real32-ring
burst and three-frame forced upload deferral. SSZ/CTTZ needed the longer
observation window because IRQ capture can overwrite the readable native slot
between host samples; no minimum assertion was reduced. These SDRAM-inspection
tests do not establish NTSC speed.


A diagnostic-only FIFO-entry counter separately proves the Egg policy on498D.
With UseFIFO explicitly1, Egg makes zero FIFO calls while the six other bosses
make63�66 calls over three actual Debug Mode/placement/resume cycles. All seven
pass with and without the FIFO selection. The counter's RAM stub is installed
only after terrain loading, which clears low native RAM; it is never used for
strict performance measurements. Reports end in `-fifo-guard.json` and identify
both the base ROM hash and the instrumented ROM hash.

### Pause flush correctness (D57E, 2026-11-22)

`test_boss_pause_image.py` exercises actual Start pause/unpause three times each in
SSZ, CTTZ and Kai. Before draining, `BPN_FinishNativeReady` presents every complete
native image; pause then retains the scene's original scroll mode through the
MD scene-scroll pins. All nine cycles passed full VRAM/CRAM/VSRAM and display
register equality, displayed 32X framebuffer/full CLUT stability over20 paused
video frames, idempotent replay of the last physically presented owned MD stream,
and resumed presentation under a fresh parked epoch.

The correctness-only fixture replaces the pause barrier's drain call with a
register-preserving call that copies the last presented slot into audited
FF2000 scratch before the real drain clears slot headers. It reports both the
base ROM hash and instrumented hash. It uses save/load only for the independent
replay branch; this is not performance evidence. Non-display DMA registers
19..23 are excluded because subsequent legacy pause uploads legitimately change
them. Disabling only `BPN_FinishNativeReady` in the same diagnostic ROM produces
a first-cycle SSZ VSRAM mismatch, confirming the oracle detects the original
ownership gap. Cold entry and three actual Debug Mode rounds also passed all
seven encounters on D57E. Strict busy NTSC failures remain tracked separately.

### Rejected mid-object READY polling experiment

Candidate5960 added a register/flag-preserving cheap READY check at each CB_Actor
entry. It passed384 actual68000 guard cases and the independent successful
real-server receipt/ARM/VBlank fixture, including all15 GPRs/full SR. However,
strict no-save1800-video controls showed its repeated native overhead reduced
progress: SSZ972/CTTZ897 updates versus1081/921 with only the call replaced by
NOPs in the identical artifact. The per-actor call and unused guard helper were
therefore removed. Serialized GPU READY-lag observations were diagnostic only
and did not justify adopting this scheduling cost. Existing EndFrame service
retains the separately proven first-Sent receipt handling and matching Await
pointer release before ARM; no ownership predicate or timing limit changed.

### Adjacent SSZ panel batching experiment (482F)

Original twelve source actors and all state transitions remain intact. The native
queue can merge only adjacent canonical-origin ($100,$110), exact-depth panel
records. The previous record must be a valid single table index or a nonzero
12-bit batch mask with Y=0. Other objects, palette commands, malformed packets,
noncanonical origins and capacity-invalid payloads are hard barriers. Merging
converts the first single through BPN_RecordExact, marking its exact dirty pair;
later same-frame mask ORs retain that ownership. Arbitrary origins retain the
single-panel fallback. No actor scan or object removal is involved.

On archived482F, `test_boss_ssz_panel_batch_native.py` passed1962 independent
actual68000 cases plus24 complete twelve-actor sequences (2250 calls total),
including all8 depths, all12×12 index pairs, counts0..129, all768 queue bytes,
dirty masks, surrounding canaries and caller-preserved registers. Compaction
intentionally changes count and the existing scratch-register outputs. Independent
GPU pixel/order and strict timing evidence are required before adoption.

Matched strict timing rejected adjacent panel batching for production: B26E
one-record and482F batch both achieved1094 normal updates in1800 video frames;
busy Sonic/Tails plus six32-ring bursts both achieved900 updates/presentations,
maxhold2, with real collision candidates and all1800 synchronization assertions
passing. Batching therefore added complexity/ROM without measurable benefit.
The native batch include/call/helper and GPU batch path were removed; the original
one-record panel command remains. Archived482F and its2250-call proof are retained
as experimental evidence only.

### Source-boss collision-list high-water prototype (EFD4)

The source-boss-only object traversal records the remaining D7 word in A274
before every nonzero callback, using MOVEM.W so the incoming callback flags and
registers are unchanged. The shared protected-ring candidate builder then scans
through that conservative last callback. It falls back to all96 NPC slots for
frozen/dead-at-entry/debug/transition/invalid bounds; an uninitialized zero also
selects the full scan. Ordinary traversal retains its instruction path. The
candidate wrapper normalizes A1 to the original object-space end.

This relies on a documented live-state invariant: empty native slots have clear
visibility after initialization and full74-byte DeleteObject/DeleteChild/CB_Delete.
BuildSprites rejects function-zero pointers before setting visibility. Later
ObjPosLoad allocations explicitly set Render0..3, clearing bit7, and cannot
become eligible until a later object callback. CB_EndFrame and Water_Breath do
not allocate NPCs; boss-zone dynamic events do not spawn ordinary GHZ objects.
The bound remains conservative when callbacks delete themselves or allocate
children before/after their current slot. Arbitrary corrupted RAM with a null
callback and stale visible collision state is outside this valid-state contract.

EFD4 passed40 actual68000 traversal cases against the original loop, including
per-callback SR/D7, all output GPRs/CCR, full object memory, self deletion,
earlier/later children, all96 NPCs and frozen/debug paths;96 candidate ABI/order
cases and28 full-scan fallback cases also passed.575 paired collision-response
cases plus8 dispatcher cases preserved exact lists, responses, claims and ring
counts. Proper cold entry and three actual Debug Mode cycles passed SSZ/CTTZ/Kai.
These are correctness checks; strict NTSC timing and ordinary regressions remain
separate acceptance requirements.

### Specialized steady SSZ panel callbacks (A2AE)

Original init4 retains all table/state setup and its first generic draw, then
installs CB_SSZPanelActor. Only exact encounter3, debug-off, sourcekind110,
state0206 and priority/visibility8080 use the steady callback. It preserves the
original once-per-update camera/player proxy synchronization and source14/16
screen-coordinate caches, then emits the same one-record resident-bank command.
MOVE.L1000/ADD.W reproduces depth2000 with upper-zero/X-clear behavior; the
original dispatch scratchA1 is retained. Any guard failure restores CB_Actor and
runs the original controller. Source state aliases0207/0286/0287 use fallback.

Both production function-pointer identity consumers recognize the alias: root
scan and BBZ lifetime/placement scan. This is essential because source panels
reuse native placement byte47. No artwork/palette/bank ownership changes occur.
The importer preserves the init hook, steady RTS and original vertex oracle.

A2AE passed564 actual68000 callback cases against the original generic controller,
covering all74 record fields,14/16 caches,768 queue bytes/dirty masks, full15 GPRs
and SR/X, all12 indices, capacity edges0/1/15/16/127/128, first proxy sync,
initialization and mutated-state guards. Eight actual loader far-cull/placement
byte cases and two duplicate-root cases passed. An unsaved1800-video live entry
retained all12 original panel actors/indices for1490 steady samples. Three actual
cold/debug cycles and three paused hardware-image cycles passed; the high-water
and paired-response regressions also passed. These functional checks do not
establish NTSC speed or ordinary-level performance acceptance.


## Main-owned capture and update credits (diagnostic)

The new path remains off unless byte FF7D79 is explicitly set to1 in an owned
Mode2 custom encounter3/5/7. FF7D78 marks a main-owned capture in progress.
IRQ preserves that stream independently of changing mode/scene eligibility;
physical commit, input sampling and music remain interrupt services. The old
VBlank capture path remains available with the diagnostic flag clear.

Credit fields occupy FF7D20..7D35 inside the existing MD control reservation.
The physical v_vbla_count is the sole credit source; consumption follows only
a successful native/input Begin. LastStart prevents two accepted updates in
one physical IRQ interval. Backlog credits are retained rather than dropped.

Only native credit helper code occupies former sound padding96C00..96FFF.
The sound build rejects MusicSodaPopEnd beyond96C00 or any non-FF source byte
in that reclaimed interval. All music/DAC/PCM addresses and bytes outside the
gap remain unchanged, including SEGA PCM at98000. The diagnostic ROM gap
95000..957FF stays free. No SH2 allocation or palette ownership changes.

A successful assembly and audio byte identity establish resource safety only.
Main-producer hardware/source equivalence, interrupted capture, credit/input
semantics and strict busy NTSC checks remain separate acceptance requirements.

### Main-owned MD producers and physical VBlank credits (2517 diagnostic)

Only owned Mode2 custom encounters3/5/7 with MainEnable7D79=1, debugoff and
pauseoff opt into this path. The default remains0. Native VBlank's existing
32-bit FE0C counter is the sole credit source; loading/title-card interrupts
are excluded by epoch initialization. Credits are reserved while waiting and
consumed only after BeginNative/InputBegin succeeds. LastStart prevents more
than one accepted update in the same physical IRQ interval, even with backlog.
Backlog is retained; no catch-up burst or synthetic credit is permitted. An old
frame already building when the diagnostic is enabled has no reservation and
is not charged. Gameplay frame/time work stays after successful Begin.

MD producer capture runs on the main thread after EndNative and before InputEnd;
IRQ retains physical input/music and exact FS/MD commit. Begin also captures an
old pending NativeReady producer before checking backpressure, preventing a
mid-update opt-in deadlock. Pause/debug FinishNativeReady seals pending producers
on the main thread before draining. Drain blocks an in-progress producer and
resets credits only after its GPU acknowledgment. FreshColdEntry clears both
main flags and credit state; same-level pause/debug resume preserves opt-in but
initializes a new credit epoch. Ordinary scenes never interpret coincidental
chunk RAM as credit ownership and use the original WaitForVBla.

Credit RAM within the existing MD reservation: Consumed7D20.l,Reserved24.w,
Epoch26.w,Start28.l,Used2C.l,Init30.w,LastStart32.l; main-progress78.b andenable79.b.
The340-byte credit helper occupies audited unused sound padding96C00..96D54;
all original non-padding sound bytes remain exact. No new resident-art transfer
or sound-driver bus stop is introduced.

2517 passed576 actual68000 predicate/GPR cases and nine seeded stale-state scope
cases, real IRQ wait/reservation/blocked/no-charge/success/duplicate/epoch/wrap
checks, retained-backlog/LastStart checks and both-port owned-input action/release
checks without state saves. Existing input proof passed256 snapshots and288
actual hardware-controller cases, including Start retention. Main-enabled3/5/7
passed three real Debug Mode rounds each, nine pause/unpause full displayed
hardware-image cases, and three pause→hub→fresh-boss paths; fresh scenes revoke
the opt-in. The older A8EF artifact fails the seeded cold flag/reset case and is
retained as a negative control. These functional results are separate from
strict NTSC speed/presentation acceptance, whose limits remain unchanged.

### Outstanding FIFO owner priority (27CC correctness fix)

A paused FIFO can own physical slot1 while a newer descriptor is ready in slot0.
The old physical-slot-order upload scan could choose the newer slot and raise a
600B foreign-owner fault. This was reproduced on2517 even with the original128
ACK polls; a one-poll diagnostic made the race more frequent but did not cause
its ownership flaw. The one-poll experiment provided no useful speed gain and
was rejected; production wait budgets remain128.

BPN_Pump now resumes an outstanding FIFO owner before receipt/new-upload scans.
A helper in the existing guarded sound-padding area validates canonical slot0/1,
phase1..3, DescriptorReady without Sent/Uploaded/Armed/Presented/Failed, fullticket,
FifoEpoch/currentEpoch, and absence of a contradictory AwaitCapture descriptor.
Building owners before NativeReady remain valid. It never selects/rebinds the
newer descriptor or abandons DMA. Ordinary/Egg full-pair policy remains unchanged.

27CC passed eight real68000/SH2 two-slot partial-DMA cases across both physical
orders, counts2/126/127/128, ticket65535→0, twelve-video pauses, early Building
owners and later NativeReady descriptors. Every768-byte committed payload/tail,
sealed prefix and newer descriptor remained exact, followed by safe drain/cancel.
Ninety-six pointer/phase/state/ticket/epoch/Await contradictions were rejected
before payload/MMIO writes. The original129-count producer/padding/full-frame
canary/partial finish-cancel suite also passed. These serialization-assisted
correctness checks do not establish NTSC speed or physical-hardware behavior.


## Tight native/archive boundary audit

On immutable B77B, native code ends at3B1CD6 and the archive starts at3B1CF0.
The latter is16-byte aligned; all68000 code remains word aligned. The final
instruction is an absolute JMP to CB_Actor, with no fallthrough. The26 FF
padding bytes retain room for normal instruction prefetch. The smaller padding
is an explicit packing boundary, not permission to extend code into assets.

`tools/audit_boss_packed_extents.py` verifies559 exact hashed atom extents and
nonoverlap, all six SH2 bank sources aligned4, row-pair source aligned64, and
other native compressed/table sources aligned2. All129 FIFO counts preserve
four-word rounding within prefix368, below independent MD stream400.

Packed bank size protects resident source/code bytes; it is distinct from the
fixed transition copy capacity. CTTZ copies72768 bytes for72748 protected bytes,
so20 adjacent ROM bytes enter uninitialized cache scratch. This pre-existing
contract permits no model/code read of that tail: allocation must overwrite
every decoded byte before a cache hit may reference it. Other packed banks use
the same guarded-prefix/scratch contract. No per-frame artwork transfer, SH2
3F200 payload relaxation, stack movement or native/asset overlap is allowed.

### FIFO payload loop experiment (C73A, separate relocation control)

The unchanged 388-byte FIFO implementation was first moved from the resident
native boss archive into the audited `$96C00..$97000` sound-padding region.
The four external relative calls became absolute calls. The isolated control is
`TEMPfolder/boss-fifo-relocated.32x`, SHA256
`309ec06908a37c2568979ac15d9d7b1ade6164614d1cc040a8d733d62f5eb693`.
Its FIFO body is byte-identical to the previous implementation. Original audio
outside the reclaimed padding and all shared/private GPU banks remain unchanged.

The 418-byte optimized implementation selects the NativeReady/early-upload loop
once per call, retaining the early HV220 cutoff on every group. Both loops keep
the FIFO-full test, four-word writes and exact budget. Accepted-word cursor D2
is published on every payload return and before phase3; start-ACK and existing
terminal-ACK paths do not publish an uninitialized cursor. The physical IRQ has
no FIFO cursor consumer and cannot resume/cancel the same-thread transfer.
Transient cursor lag inside a group loop is diagnostic only. Both ACK loops
retain their original 128 polls.

Optimized artifact: `TEMPfolder/boss-fifo-payload-loop.32x`, SHA256
`c73accbb5ceea9f1816e97adec8adc11d74e024078e97f5bd190534ed28dbd6c`.
The helper region ends at `$96F5E`, below its unchanged `$97000` guard.

Correctness evidence: `test_boss_fifo_loop_abi.py` passes 2,304 actual68000
old/new cases with deterministic RAM IO, preserving all nonreturn GPRs and full
SR/X, cursor, return and output parity. Cases include all four phases, both
NativeReady values, HV0/219/220/255, FIFO-full states, budgets1/2/96 and partial
cursors. `test_boss_owned_fifo.py` passes all129 actualSH2 payload counts in
both NativeReady modes, full768-byte tail/canaries, odd padding, partial pause,
finish/cancel and full-ticket/epoch rejection. The relocation-only control also
passes all129 counts. `test_boss_fifo_pump_owner.py` passes eight two-live-slot
cases and96 ownership negatives on C73A. These establish functional equivalence;
strict NTSC improvement is not established by these correctness fixtures.

### State-first BeginUpdate MD capture (4F05)

No-save, callsite-only probes on C73A measured 12,485 BeginUpdate MainCapture
calls across 1,150 busy SSZ updates and 14,557 across 1,019 CTTZ updates. All
sampled calls (1,222 / 1,105) had no NativeReady producer. Median active-display
cost was 2.08 / 2.13 scanlines including probe overhead; this is diagnostic,
not an NTSC acceptance result.

BeginUpdate now performs its existing two authoritative pending-state scans
before invoking MainCapture. No pending state proceeds directly to reservation.
A pending state calls MainCapture once and rescans both slots before reservation
or backpressure. Flag0 retains IRQ-only capture/backpressure. A zero or nonzero
CaptureSlot pointer never substitutes for the state scans.

Artifact: `TEMPfolder/boss-md-state-scan.32x`, SHA256
`4f05d2f688dc0e273fc4cd0139f9d85206f39ae8cd8e943c2e52889803b3e5cf`.

The unused CaptureSlot pointer may remain stale when neither slot is pending;
the old unconditional selector cleared it. This inactive diagnostic difference
is intentional. Consumer audit: main-enabled Mode2 IRQ returns before reading
CaptureSlot; legacy IRQ capture always runs SelectCaptureSlot before reading;
MainCapture always selects from both state headers before reading; EndNative
publishes the fresh pointer before NativeReady; Initialize and Drain clear it.
Physical replay consumes ArmedSlot, not CaptureSlot. No live extent or port IO
is authorized by a stale inactive pointer. Tests use both `$12345678` and
`$FFFF4444`: no-pending reservation safely leaves the unused pointer, while
subsequent real pending capture repairs it from authoritative slot states.

`test_boss_begin_state_first.py` passes604 actual68000 old/new cases with
nonreturn GPR/fullSR, owned data, real input/credit helpers and pending selector
parity, including both slots, ticket wrap, failed/presented states, IRQ-only
flag0 and invalid/mode/pause/debug guards. Seven additional actual ROM BeginUpdate
cases run the real MD producer and prove no-pending invalid pointers, pending
repair, two-pending capture/backpressure and flag0 behavior. Credit reservation,
blocked-no-charge, real IRQ/both-port snapshots and fresh-clear suites pass;
three real cold/debug rounds and three physical-image pause cycles each pass
for SSZ, CTTZ and Kai. Speed acceptance remains separate.

### Guided gameplay matrix and BBZ palette-flash relocation fix

The remaining boss combat fixtures now enter through `request_stage`'s native
callback rather than changing the active stage key midway through publication.
The first matched BBZ fight on the1668 preview reproducibly entered the native
AddressError handler after its first valid hit. Its imported `CB_unk_8B2AA4`
two-word flash dispatch still contained raw original offsets `$FEB0/$FEB8`.
Native call expansion moved the actual targets, so the dispatch jumped inside
an address operand. The source/importer now emit relative expressions targeting
`CB_loc_8B2954` and the newly named original alternate path `CB_loc_8B295E`.
No health, cooldown, phase, artwork or palette color is changed; code size is
unchanged. The exact four-byte table-only control (plus checksum), SHA256
`66adde71ac05eee06e2a0f8811d2d935f416015bc810809e3e6a5b42fec1e661`,
passes the same BBZ eight-hit defeat and follower-release fixture which fails
on original1668. Integrated build validation remains separate.

`32x/generated/test-boss-combat-matrix-fixed.json` records44 distinct guided
fights on that matched control: all six new bosses in modes0..5 (Sonic solo,
Sonic/Tails, Tails solo, Tails/Sonic, Knuckles solo, Knuckles/Tails), plus four
placeholder identities each against a zone boss and Kai. All bosses retain
full rendering. The test guides rolling player positions/velocities and holds
player flash timers to isolate attack collisions; Kai guides the matching
source player position as well to avoid a host boundary restoring an older
pose. Boss health, phases and timers are never edited. These are adapter and
defeat checks, not ordinary unassisted play or NTSC performance evidence.

SSZ/AA/CTTZ require all eight real damage events and their defeat transition;
BBZ additionally requires native partner control release. Selector requires
five icons down to zero and the actual Kai handoff; Kai requires all three
health phases to defeat and the actual hub exit, without player death. The
fixtures also assert actual in-fight party/placeholder identity, rather than
reading the selection byte after the hub resets it. Build/visual/timing
acceptance is not inferred from these guided gameplay results.
