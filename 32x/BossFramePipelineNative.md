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

Integrated flash correction is additionally verified on the fully assembled
5447 adapter artifact (`boss-md-capture-adapters-v2.32x`, SHA256
`544726695082fab862ca503da94349ba1a4e6c7d9dcd29863832ae341b2dbf1b`):
BBZ completes eight actual hits, defeat/hub return and release in all six
canonical party modes0..5. The import hook matches the unique alternate LEA
instruction directly, preserving the intervening original comment.

The optional `BOSS_COMBAT_PIPELINE=1` path now performs a real cold Mode2 park,
waits for five physical presentations, enables FIFO/main producers, and settles
60 frames before guiding attacks. On5447, SSZ/CTTZ eight-hit defeats and Kai's
three complete health phases pass in Sonic/Tails mode1, followed by the actual
hub load with OwnerMagic/Mode cleared by the scene barrier. No serialized
render-state/timing observer is instantiated for these gameplay checks; no
speed conclusion follows. Player flash timers and guided poses remain explicit
collision-isolation controls. MainCapture eligibility remains3/5/7 pending
closure of the other scenes' transitive producer ownership audits.

### Explicit main-capture eligibility for all seven encounters (FB9E)

After the independent all-seven MD-producer and transitive MM pending-row bus
ownership proofs closed, `BPN_MainCaptureEnabled` now accepts encounters1..7.
The game-mode, persistentOwnerMagic, Mode2, explicitMainEnable1, Debug Mode and
pause guards remain unchanged. AllGPRs are preserved. No level-select or default
activation is enabled. Artifact `boss-main-all-seven.32x`, SHA256
`fb9ef2b65aab5c3d51455bea83faf38cb7dc975b838ef6a520eba68302cd0aee`.

The actual68000 predicate/credit fixture passes576 combinations with explicit
all-seven expected scope, nine fresh-scene clears, realIRQ credit reservation,
no-charge backpressure, one-accept/LastStart/backlog/wrap and both-port edges.
The separate input snapshot fixture passes256 snapshots and288 hardware cases.
All seven encounters pass three real cold/debug/placement/resume rounds and
pause→A/hub→fresh-visit ownership/flag-clearing checks.

The pause oracle now avoids writing over native terrain atFF2000. Its narrow
pause-drain hook retains only the64-byte presented header at7E80 and slot pointer
at7EC0. Drain clears only headers, so the immutable stream body remains available.
The host reconstructs an oracle, writes it intoSlot0 only inside the isolated
saved-state replay branch, and restores the original paused state before unpause.

A test-ROM-only EndNative boundary hook now guarantees the meaningful pending
case on every scene: it records the full NativeReady&&!MDReady ticket, defers
that single main-capture call and latches Start for the NORMAL MainLoop PauseGame
caller. RealFinishNativeReady must capture/present/drain that exact ticket.
All21 pause cycles across all seven encounters pass latest-ticket preservation,
VRAM/CRAM/VSRAM/display registers, actual displayed32X framebuffer/fullCLUT,
20 paused-frame stability, replay idempotence and fresh-epoch resume. The selector
negative control replacingFinishNativeReady withRTS fails as required: expected
pendingticket122 but only121 presented. Timing thresholds remain unchanged and
these correctness checks do not establish NTSC speed.

The strict host-only ring workload metric also recognizes MM's documentedFFFF
deferred-list sentinel only for Egg1/MM with valid cached extents. It records
both96-slot visible-ring scan candidates and exactMM coarse-potential bounds;
the existing minimum remains applied to coarse potential. An actualMM builder
normal/deferred comparison passes48 role cases and three invalid-context
rejections. No gameplay, candidate builder, workload or timing threshold changes.

### CTTZ compact compound producer prototype (native proof)

The source-only bank-map-hoist idea was held: a no-save census measured1,802
compound callbacks and4,404 per-piece lookups over213 CTTZ updates (2.44pieces
percall), suggesting only2–3 scanlines of lookup savings. Actual aggregate
CB_QueueCompound work measured45.12 scanlines per update at median8 callbacks
(instrumentation included). A larger exact visual-expansion offload is therefore
being prototyped, with source physics and all original actor fields preserved.

Only CTTZ bank55/resource0 and the already validated owned-FIFO full-record
latch may use the prototype. A sorted32-entry original-ROM-pointer catalog is
looked up without rewriting the tagged `$10` field. Static reachability includes
all targets of9D3704/3790/3798/38CC; dynamicWork+1A/+36 and unknown pointers retain
legacy expansion. The native frame map has57 frames, not64; invalid parts are
filtered by the generated catalog using that exact mapping.

Two records describe scales/catalogID and worldXY/depth/globalflip. Crucially,
the original logical N records are still reserved: N=validParts times1 for
normalizedunity scale or2 for explicit scale. Offload requiresN>=2 and allN
remaining slots; otherwise the exact original partial/saturation path runs.
Only tags of theN−2 placeholders are zeroed. CaptureObjects must expand those
N original records in order and skip theirN source positions. This retains all
native count, palette-pending, capacity, dirty and FIFO semantics. No wire-count
reduction or virtual count is introduced. The native helper/catalog occupy the
separately guarded95200..95800 padding;95000..95200 remains FF for strict probes.
Other historical diagnostic tools must not overwrite the new helper region.

Independent CPU-only diagnostic on FB9E:50,112 actual68000 cases pass all32IDs,
allflips, zero/unity/nonunity scales, every capacity0..128 and unknownRAM/bank/
resource/flag/other-encounter fallbacks. The independent expanded-record oracle
matches all768 bytes, logical count and dirty masks. The64-byte actor and tagged
pointer remain identical. FormalA0/D3/D7/A4/A5/A6 are preserved; all fallback
scratch registers/CCR also match. Eight actualCB_FlushPalette capacity cases
preserve all20 pending bytes and admitted payloads exactly. Diagnostic SHA256
`7a8ff2aea4494f8e32823e01127dcfd2529a5946c072efe8a5f8b6295368f989`.
No descriptor is published to the oldGPU in this mailbox proof. MatchingGPU
expansion, pixel/order, integrated gameplay and NTSC evidence remain required.

The fully regenerated matching prototype is `boss-cttz-compound-full.32x`, SHA256
`5c4479ceec35a87fe25b4aeaf6f9e6150c6118591c4ae3bcff5943d861ffa505`.
The actual integrated helper/legacy entry passes the same50,112 CPU cases and
eight production-gate/palette-capacity cases. Owned Sonic/Tails and Knuckles
solo guided fights each pass eight real hits, defeat and actual hub drain,
with compact-node activity asserted positive. GPU/pixel/timing evidence remains
separate. Native aggregate Compound work falls from45.12 to29.58 scanlines at
median8callbacks in the matched diagnostic style (probe overhead included).

A further read-only audit identifies the two intentionally uncatalogued dynamic
lists atWork+1A/+36. Source8B7CFE writes exactly seven4-byte tuples per list,
frame17hex each, flags0 with the final endbit80, deriving signedbyte offsets
from the original interpolated parent endpoints. A5C44 no-save census measured
190 dynamic callbacks/1,330 lookups over232updates. A separate single-burst
weighted probe measured94 callbacks over182updates: active two-call median
33.73scanlines,9.09scanlines weighted over all updates, including overhead.
An inlineID127 extension is under design only; these mutable physics-owned
lists must remain unchanged and be copied into the sealed packet. Unknown
pointers, invalid frames or non-seven-part termination must retain legacy
fallback. No dynamic offload implementation is claimed by this section.

### Integrated dynamic compounds (2F48450B)

The integrated native producer passed 66,376 actual-68000 cases: 50,112 static catalogue regressions and 16,264 dynamic seven-tuple cases. The oracle compares the complete expanded 768-byte list, logical count, dirty masks, actor/source immutability and fallback register/CCR behavior. Thirty-two additional production-gate/palette-capacity cases cover both RAM tables, unity/nonunity scale and eight near-capacity starts; all pending bits and admitted palette records match. These correctness tests do not establish NTSC speed.

### Egg owned-FIFO control (experimental, 7CF1AFAD)

The Egg pose ABI is the same six-byte record stream used by the other bosses. The immutable slot copy, odd padding, FIFO DMA length and trailing-four-byte restore have no bank-specific format. A diagnostic ROM derived from 8CBD73CC changes only the BEQ at 3B120E to NOP (plus checksum), allowing the existing explicit UseFIFO flag to select FIFO for Egg. The earlier Egg full-transfer branch, legacy writer, delta exclusion and FullRecordFlag exclusion remain unchanged. Production policy is unchanged.

The control passed all 129 counts with complete 768-byte committed-list/canary checks, partial 2/126/127/128-record pauses and finish-before-cancel, eight two-slot ownership/wrap cases and 96 invalid ownership cases. Unsaved live Egg cold-entry and three Debug Mode round trips observed 125 actual FIFO starts without faults. An unsaved atomic phase probe measured stable same-IRQ upload medians of 24.48 scanlines for pairs and 12.87 for FIFO. This is a cost diagnostic, not full presentation, pixel or NTSC acceptance; those remain separate requirements.

### BBZ ten-part native prototype (CPU proof pending)

The public helper retains the historical `CB_QueueCTTZCompound` symbol because fixtures and the CTTZ path use it; it now also accepts the narrowly gated BBZ list. Its leading comment identifies both encounters.

Source `CB_loc_8B36AA` selects bank24 and the tagged pointer `CB_Work+4`. `CB_sub_8B3968` reconstructs the ten tuples from original `CB_unk_9D218C`, then changes signed-byte X/Y offsets using source body dimensions. The native adapter leaves this construction and every gameplay field intact. The validator accepts only this exact RAM pointer, bank24, resource mode0, and the ten original frame/flag words: 1700,1701,1800,1801,1802,1803,1A00,1A01,1900,1981. It does not require fixed positions: all40 source bytes are captured into the immutable packet. A changed frame/flag, unknown pointer/bank/resource, unavailable FIFO ownership or insufficient full-N capacity uses the original native expansion.

The descriptor reserves exactly N10 unity or N20 explicit-scale logical records, with the same two-record header followed by40 inline geometry bytes. The GPU must consume the entire original N positions before reading subsequent tags; source and actor memory remain unchanged. This is a visual expansion optimization, not replacement gameplay. The independent native CPU fixture holds the publisher in a mailbox, so it may validate a protected native-only diagnostic with old graphics banks without sending these descriptors to that older GPU. Such a diagnostic is not a playable integrated candidate.

The protected native-only diagnostic39EA5FE0 (D259 graphics deliberately retained) passed9,308 actual-68000 BBZ cases:6,942 descriptor admissions and2,366 exact legacy fallbacks. This covers all129 counts, four flips, zero/unity/nonunity scales, signed-coordinate wrap positions, every frame/flag word mutation and invalid scope/pointer/resource/ownership. Accepted A2 restoration and carry-clear are explicit assertions; fallback scratch registers/CCR match the original expansion. Sixteen additional actual production-gate/palette-capacity cases preserve all20 pending bytes, final logical count and admitted palette records. No new descriptors were sent to the older GPU. Integrated graphics, gameplay and NTSC remain unverified for this prototype.

The matching integrated CDCEA56B build repeats all9,308 BBZ native cases and16 actual palette-capacity cases successfully. Real guided rolling-player collisions also complete eight hits and the actual hub transition in Sonic/Tails mode1 and Knuckles-solo mode4, with Main/FIFO cold ownership and at least one real dynamic node required. Boss health/phases and artwork are unchanged; player positions/rolling velocity and flash timers are controlled by the gameplay fixture. Sonic/Tails observes actual partner capture/release; both modes clear controls and pipeline ownership in the hub. Parent strict timing remains failed: BBZ normal1791/1800 and busy1142/1800 updates (busy1143 physical flips); this implementation does not establish full NTSC speed.

### BBZ stable horizontal-scroll ownership

BBZ keeps its original varying eight-line parallax bands and line-scroll mode. Only encounter2/act4 with explicit owned Main/FIFO eligibility may reuse an unchanged table. Generated-table and successfully sealed-stream keys are separate epoch/X/BGY/valid tuples at FF7D50 and FF7D58. Background-Y calculation and scroll flags still run every update. Ordinary encounters reject cache reads before the key address is reached and never write these terrain aliases; lifecycle invalidation is reached only from owned cold/initialize/drain reset.

A4BEC541 passes9,440 actual-68000 cases with9,386 counted reuse entries, comparing all896 table bytes,14 background-scroll bytes, BGY/duplicate/flags, all15 registers and CCR. Stale epoch/X/BGY/magic keys force the original fill; epoch0/FFFF wrap is covered. Twelve ordinary-encounter cases preserve all16 underlying chunk bytes. BC96 is a retained negative: its aligned-row exit incorrectly used the last table value's flags instead of the original zero SUB result.

Actual cold entry, three Debug Mode cycles, hub/fresh-scene reset and three pending-NativeReady physical pause cycles pass. Guided Sonic/Tails and Knuckles-solo eight-hit fights pass with unchanged health/phases and real dynamic nodes; observed camera positions86/88 exercise both full scroll captures80/77 and omissions1542/1631. Full physical MD memory/registers, 32X framebuffer and CLUT remain stable during pause, and the exact pending ticket is presented before drain.

3FDD7655 adds an explicit slot-epoch check before sealed-key publication. Its162-byte generation helper is byte-identical to A4BE; the292-byte Deform body differs only in its final relocated Publish JMP. Generation proof therefore carries forward; targeted seal/error/reset proof remains separate. Strict timing is still failed (A4BE normal1793/1800, busy1281/1800), despite measurable improvement over CDCE busy1142.

3FDD seal publication closes with224 actual MainSeal/error/epoch/reset cases (arena), including the explicit wrong-slot-epoch rejection. Renderer hardware checks retain identical physical scroll across an omitted successor and predecessor replay. No threshold changes accompany these proofs; all busy timing remains below the required target.

### BBZ static suffix prototype (pending integrated proof)

The native dispatcher recognizes only bank24/resource0, the aligned original eight-part list `CB_unk_8B3464+4*i` (IDs0..7, K8-i), and original two-part `CB_unk_9D21D4` (ID8,K2). It routes known RAM geometry to the unchanged ID127 validator. The common scale, full-N capacity, palette admission and placeholder path are reused. ID7 at unity has N1 and therefore retains the original path; nonunity N2 is admissible. Unknown or unaligned pointers keep the original expansion. The GPU catalogue is the original32-byte base plus8-byte two-part list, not invented artwork. No implementation acceptance or NTSC claim is made before CPU, GPU and real-fight proofs.


Current static-BBZ funding checkpoint (12F0652E)
------------------------------------------------
The unchanged400-byte native ring-floor solver now owns95800..95990, inside
the audited DAC-tail FF padding before Music9A at96000. Actual SilentSampleEnd
is94D59. Source assembly rejects DAC growth past95800; build_sound checks
SilentSampleEnd and every original byte95800..95FFF remainsFF before the
native include replaces it. Native code end is guarded at96000. The original
sound ROM remains byte-identical, and final audio outside all explicitly
owned code/map holes is compared byte-for-byte. Relocated RingFloor parity
is an independent required CPU proof, not inferred from assembly.

Static validator and original40-byte BBZ tuple data are funded by the released
controller extent. Actual NativeEnd3B1BD8/NativeHigh3B1BE0 retains8bytes of FF
prefetch padding under the same minimum-eight-byte guard. Shared258008 and
all existing SDRAM/stack/capacity limits remain unchanged. Strict95000..95200,
key/helper95200..95400 and profiler95400..95800 ownership stays separate.
The candidate leaves300archive bytes; it remains unpublished and unaccepted
until native/GPU exactness, floor parity and strict timing checks complete.

The initial12F0652E nine-ID implementation passes73,404 CPU cases and2,322 production-gate/palette-capacity cases (all129 counts for eachID at unity/nonunity). Relocated RingFloor also passes204,800 actual-dispatch cases with all eleven scene/synthetic result grids and hashes identical to original3FDD, including ordinary fallback and Kai zero/replacement-index guards. Its diagnostic hook uses only checked-free95400..95800 and synthetic index95C00..96000, preserving resident helpers and relocated floor code.

The steady BBZ source uses `CB_unk_9D21B4` much more often than the startup suffixes. ID9 therefore accepts that exact ten-part ROM list, with its final two tuples shared by existing ID8. The resident static data is72 original bytes (32-byte suffix base plus40-byte ten-part base), with frame0/2/4/6/8 direct-model identity asserted by the graphics compiler. F8852BF4 passes81,320 static CPU cases,9,308 dynamic regressions and2,580 actual production-gate/palette-capacity cases. Guided mode1/mode4 eight-hit fights pass with both real static and dynamic nodes, moving camera, full/omitted scroll records, actual defeat and hub control release. Parent strict busy timing improves to1392/1800, still failed; normal1794/1800 also remains failed.

### Full-FIFO lost-ring append prototype

66E61FCE adds only a caller FullRecordFlag guard and48-byte append helper after the relocated floor solver. The helper uses the shared original `BPN_RecordTail`, preserving short-list and overflow CCR behavior. FullFlag0 still executes EB_Record; the source lifecycle owns the valid FullFlag1/all-pair dirty invariant. Every hidden or visible ring pose is still submitted up to the original128-record cap, with unchanged physics, collection, lifetime and animation. The complete native tail is now bounded by `BPN_RingAppendROMEnd=$959C0`; diagnostics must not treat RingFloorROMEnd as the free-code boundary.

All4,026 actual-68000 cases pass for all15 registers/CCR, all768 pose bytes, counts/dirty masks, zero through128 and overflow129/FFFF, ordinary/Egg fallback, render bounds, wrap camera and unchanged poses. Actual Sonic and Tails each collect a source RingLoss once with valid collision candidates under cold-owned Main/FIFO;24 instrumented helper calls prove the fast append was exercised. Real guided BBZ mode1/mode4 eight-hit defeats and hub/control release also pass with static/dynamic nodes and changing-camera scroll hit/miss evidence. Strict busy timing remains failed: BBZ1422/1800, CTTZ1007/1800 and Egg1452/1800; the Egg FullFlag0 guard adds a small fallback cost.

### Rejected direct Palette16 decoder experiment

F6B6A619 replaces the bank13 codec1 packed-RLE/backward expansion with direct 8bpp output only for even, aligned, non-overlapping resident-source cases. Independent actual-SH2 direct-entry proofs pass292 vectors on both E871 and F6B6;128 F6B6 cases explicitly reach the fast path, distinguished by its outgoing scratch R11. Outputs, formal registers/PR/SP/MACL/MACH/SR, nibble order, high CLUT bytes, odd/unaligned/overlap fallback, wet-key common finish and whole-SDRAM write canaries match. Baseline E871 cache/Pose proof also completes300 cases including eight cache hits. Parent stopped the rejected prototype's slower Pose extension after238 fully asserted cases;62 remain unverified. These exact counts are archived in test-cttz-palette16-independent-summary.json.

The prototype was rolled back because strict busy timing regressed to1014/1800 versus E8711040/1800 (normal1474 versus1472, both failed). No real-fight expansion was performed for the rejected decoder. The best source baseline retains native ring append plus mirrored CTTZ rendering, without the direct Palette16 or resident-purge experiments.

### Native BBZ source-group attribution (diagnostic only)

The E871 per-group probe classifies source group24 before each CB_Actor callback, stores the group on the wrapper stack through mutations/deletion, preserves source registers/CCR, and publishes cumulative counters with a version guard. Across1800 video frames/six unchanged ring bursts it measures group10 (`CB_sub_8B366C`)9.75 lines/call and group1C (`CB_sub_8B3C86`)8.14, followed by group2 main body6.43. Other persistent groups are about3�5 lines. All values include wrapper overhead; excluded blank/IRQ spans are reported. Instrumentation slows the workload to1254 updates and a peak82 rings, so these figures are attribution with substantial ring-feedback/phase bias, not timing acceptance.

A separate helper-only probe confirms every one of1624 square-root calls belongs to group1C, averaging3.50 measured lines/call across1668 updates/1800 videos. That source uses sqrt only to compare against a byte-wrapped radius before recomputing the repulsion angle. Any proposed squared-distance shortcut must preserve floor-sqrt threshold `(R+1)^2` and the original signed-word behavior for squared distance at least40000000; no math or gameplay change has been implemented.

### Exact leading-zero square-root experiment (pending timing decision)

The isolated `CB_CalcSqrt` prologue skips only zero input bit-pairs: eight for
unsigned inputs below 65536, four below 2^24, and none otherwise. It then enters
the unchanged original loop. The complete retail entry remains available as
`CB_CalcSqrtOriginal`; incoming D0 high16 is preserved by word-sized shifts.
The helper occupies44 bytes after the RingLoss append helper and exports
`CB_SqrtROMEnd` for diagnostic allocation bounds.

Before the candidate build, `test_boss_sqrt.py` compared88,443 actual68000 calls
against the original E871 ROM: exhaustive all65,536 16-bit inputs plus 32-bit
squares/boundaries/random and explicit CCR cases. All15 GPRs and outgoing CCR
matched; independent integer-root/remainder checks also passed. This establishes
functional parity, not gameplay or NTSC speed. Candidate integration/timing
results remain separate; no workload or timing threshold changes are permitted.

The integrated immutable candidate `boss-sqrt-leading-zero.32x`, SHA256
82C536961D6D42B8819300E1E335222F6CA9D89EEDEDFADA02FCBCB9A751EB87,
passed the same88,443 actual68000 cases through its production public entry.
The44-byte helper is byte-identical to the prebuild diagnostic proof. Arena
verified shared/private banks unchanged from E871 and primaryF964 protected.
Parent ran all14 strict normal/busy encounter cases: other six encounter result
counts were identical to E871; BBZ normal stayed1794/1794 (hold1), while busy
improved1422→1683 updates/flips (hold1). Both BBZ cases still FAIL the unchanged
1798 minimum. The exact shortcut is retained for its measured busy gain; no
full-speed claim follows. Logs: `TEMPfolder/boss-sqrt-{normal,busy}-{1..7}.log`.

### Remaining BBZ group10 attribution after exact square root

A read-only ROM-wrapper probe of `CB_sub_8B3968` on82C5 over1800 physical frames
and six original32-ring bursts measured1683 calls, all preclassified group10,
mean2.138 scanlines INCLUDING wrapper overhead, zero IRQ/blank exclusions.
There were1683 native updates and peak32 ring actors. The constructor therefore
has a smaller total budget than the older group10 callback aggregate suggested;
its DIVU10 and eight DBF-adjusted tuples do not expose a substantial exact CPU
saving. It also publishes actor$1C for HoldPlayer, so it cannot be omitted as
visual-only work. No production changes followed this audit.

The sqrt busy gain must be understood with workload feedback: E871's slower
updates allowed256-update RingLoss lifetimes to overlap subsequent bursts spaced
300 physical frames, reaching82 actors. The same six source32-ring bursts on
82C5 peak at32 because updates allow expiry before the next burst. No lifetime,
actor, candidate, burst, or threshold was reduced. Consequently the261 extra
updates are not a direct isolated-cycle estimate of the small square-root
shortcut. Probe report: `probe-bbz-tuple-groups.json`; source wrapper preserves
GPR/CCR and uses no state-save/load, but remains diagnostic rather than timing
acceptance.

### SSZ static compact producer independent CPU proof

`boss-ssz-static-compounds.32x` SHA256
A29C743E5363CA64AE0FAF12445B31730AFFFBDF198AA3D71BA8CDC5FDE3393F
passed43,464 actual68000 cases against `CB_QueueCompoundOriginal`, using the
production public gate with the gameplay publisher held by the mailbox. There
were20,259 compact accepts and23,205 exact legacy fallbacks. Coverage includes
all24 catalogue IDs, count0..129, four mirrors, zero/unity/nonunity/asymmetric
scales, signed/wrapped coordinates, unknown ROM/RAM and unaligned pointers,
invalid encounter/bank/resource/full-writer guards. Independently reconstructed
all768 packet bytes, count, dirty/pair masks and immutable64-byte source actor
matched. Accepted nodes preserve formal caller registers/carry/A2; scratch
registers intentionally differ from legacy expansion and are not claimed exact.
Fallback compares all output GPRs/CCR apart from diagnostic wrapper A5 identity.
The initial catalogue explicitly excludes sliced models34/38; future inclusion
requires separate original slice-capacity proof. GPU expansion and NTSC timing
are separate validations. Tool: `test_boss_ssz_compact_cpu.py`; report:
`test-boss-ssz-compact-cpu.json`.

The revised public native gate order was independently retested on
`boss-ssz-static-gate-order.32x` SHA256
A1A3A249B8928E12CFC0479F4271242DD46621859A1400D7B74961746A563F4A:
all43,464 cases passed again (20,259 accepted/23,205 exact fallbacks). The A29C
report is preserved as `test-boss-ssz-compact-cpu-a29c.json`; current report/log
are `test-boss-ssz-compact-cpu.json` and `ssz-compact-cpu-gate-order-proof.log`.
A later GPU-only candidate may inherit this native proof only when the relevant
native gate/helper/map/original bytes AND runtime addresses are unchanged.

### Fusion startup final-packet race (selected functional groups1–3)

The stock083D Fusion BBZ frozen GSX has documented GST native RAM at file2478,
stage0204/gameMode0C, ColdPhase1/Owner0/ModeRequest2/Mode0/FIFOphase0. Native
PC124F2 is WaitForVBla with return15838, before BPN_BeginUpdate. Its native
sequence is103A, last even acknowledgement1008. Independently matching five
immutable shared-ROM code regions locates big-endian SDRAM at64A78; actual
QueuedFrame6002610 is1008 and ObjectWorkerStatus602E2F8 is0. The captured packed
frame with only its consumed4000 bit added uniquely matches the post-SDRAM COMM
vector atA4A85: COMM8=503A, COMM10=6001. Unknown Fusion RV/DMA extension offsets
are explicitly not guessed. Parser: `read_fusion_gsx_startup.py`.

Source exposes an exact deadlock: Master setsR14 beforeCaptureObjects, then
requires exactCOMM8 equality. Native IRQ consumption can add4000 during this
window, causing capture validation to discard without queueing. ColdPrepare's
phase1 freezes publication while waiting for that lost final ACK. The guarded
Mars_ConsumeFrame now defers legacy consumption for liveboss1..7/gameModeLevel,
debugoff and ModeRequest2, including the phase0 window before phase1 publication.
Normal ModeRequest0 legacy behavior is unchanged; no ACK is synthesized.

`test_boss_cold_consume_race.py` on7B17A144048DBAEA24070B1B4D32E5C7F79C97C967CEC0A82133534815672499
forces this instruction-order race using actual68000 old/new consume and actual
SH2 CaptureObjects/validation/shader/SwapBuffer/slave ACK. Original control:
2916→6916 consumed, QueuedFrame/ACK stay2914,12ColdPrepare retries remainCold1.
Guarded control:2916 staysvalid, QueuedFrame/actualACK advance2916, actual
park/configure completesOwner4250/Cold0. Correctness state fixtures are used;
this is not NTSC evidence or a claim that Fusion has been fixed. Separate RV
control-byte preservation1/5/1 is included in the candidate; source audit found
old0/4/0 writes incorrectly discarded the boot-initialized mappingbit.

On7B17 the consume regression additionally passed180 actual68000 scope/GPR
cases covering encounter0/1/2/7/8, ModeRequest0/1/2, debugoff/on, Level/pre-level,
and unowned/ownedMode2 combinations. Ordinary ModeRequest0, debug fallback and
invalid contexts retain legacy consumption; valid cold intent and already-owned
Mode2 preserve the pending packet. D1+ registers remain unchanged.

Selected FIFO functional regressions on the same hash passed2,304 actual68000
loop ABI cases with explicitRV1 assertion, plus all129 counts for both
NativeReady0 and1 through actual68000/SH2 DMA. Full768-byte committed/frame
canaries, padding, ticket/epoch rejection and GPR checks passed. Each run paused
partial2/126-count transfers12videos then resumed;127/128-count transfers finished
the immutable remainder before cancellation/drain, with final TCR0/CHCR0.
The old-loop reference changes only the explicitly counted DREQ writes to1/5/1;
no packet/ABI result is normalized away. The archived legacy partial-abandon
cancel diagnostic also uses correct RV writes but is not invoked as proof of
safe cancellation. No NTSC tests were selected or run for this startup work.

Combined startup7B17 selected1–3 lifecycle validation passed all seven bosses
in Sonic/Tails paired mode1 and Knuckles-solo mode4:14 startup/retry/debug
placement/root-preservation/pause-to-hub/title cases,42 debug roundtrips. A
separate seven-boss cold/debug fixture passed21 roundtrips with epoch, ownership,
FIFO/Main reconfiguration checks. Entry requests execute at native callbacks,
not mid-publisher external stage writes. Navigation issues each next fresh input
only after ownership resumes; three prior tests pressing B during reconfiguration
are preserved as negative logs, and input-edge preservation during cold loading
is not claimed. No production change followed these fixture clarifications.

Actual Fusion BBZ fixed save independently containsOwner4250/Cold0/Mode2/Main1,
429 native updates/captures and427 presentations, compared with the original
freeze'sOwner0/Cold1/no updates. This is actual Fusion functional evidence only
for BBZ, separate from the PicoDrive all-seven cases; other Fusion GUI checks
belong to the parent. Combined report `test-boss-startup-fixed-summary.json`
references the actual lost-ACK race,180 guard cases,2,304 FIFO ABI cases and
both all129-count/partial-resume/cancel proofs. NTSC group4 was not selected or
run for this startup request.

### Disabled-packet game-over drain gap

The actual Fusion `fusion-fixed-boss5-stall.gsx` is not a cold startup failure:
CTTZ encounter5/stage0604 had2277 native updates/captures and2276 presentations,
Owner4250/Mode2, Sonic routine8, lives0 and both GameOverCard actors. Original
mode0(Sega), saved in SceneBarrier'sD7, matches GameOverCard's normal exit after
lives exhaustion. Transport/Fault6029 then stalled. Verified shader state was
Enable0/Active1/Ready0/Arm0 with ticket08E5; the packed layout word at+2 isA000,
which takes DisableLayer before BossPipeFinish and leaves Active stranded.

Renderer's10E3302BBA2FB4266E748B441664E28DCFAFD95FFA7786E3535AA1A64B06054C
clears only an abandoned unarmed Active at Master's ReadCommand/ReadLegacy when
Enable0/Ready0/Arm0. `test_boss_disabled_drain.py` executes the actual disabled
DecodeFrame→DisableLayer path and then actual native Drain/slave command:
7B17 control reproducesActive1/Mode2/Fault6029;10E3 completesActive0/Mode0/Fault0.
Five negative READY1/2 and/orARM1 boundary cases retain Active and receive no
Drain ACK; full physical CLUT and actual native-read FSbit remain unchanged.
Enable1/Ready0/Arm0 at ReadCommand also retains Active. No ACK, FS event, palette,
or render predicate is fabricated. The fixture permits the unchanged32767-poll
production timeout to finish beyond the generic Native mailbox's3-frame helper
budget. These are selected functional state fixtures, not NTSC acceptance.

Latest10E3302B lifecycle rerun passed all fourteen all-seven paired/solo
startup/retry/debug-placement/hub/title cases,42 debug roundtrips, plus the
separate seven-boss cold/debug fixture's21 roundtrips. The actual lost-ACK
negative/positive regression and180 consume-scope/register cases also passed
again on this exact hash. Results are in
`test-boss-drain-fixed-lifecycle-summary.json`; these are PicoDrive functional
checks with Fusion GUI evidence reported separately. NTSC group4 remained
unselected and was not run. No production changes were needed during this rerun.
