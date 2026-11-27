# Native boss VDP capture and replay

This is an unpublished experimental backend. Its overlap mode remains disabled by default, and the additional boss level-select entries remain gated. Correct capture/replay does not establish NTSC speed.

`_inc/Chaotix Boss MD Capture.asm` owns exact VDP jobs for the custom SSZ, CTTZ and Kai arenas. It captures the outer VSRAM write, selected CRAM palette, horizontal scroll, native SAT, interrupt registers, terrain DMA payloads, and direct Nemesis DPLC output. `_inc/Chaotix Boss Raster Capture.asm` captures the original source raster command lists and their original acknowledgement behavior. The normal frame now runs its source raster callback once after DPLC, matching the existing loading-frame callback order.

Two native slots are FF3C00 and FF4E00, each $1200 bytes. Their common $40-byte headers are defined by `32x/boss-pipeline-native-abi.asm`; commands begin at+$40. Every record owns its actual bytes. Its header contains an even byte length, VDP autoincrement and exact encoded destination command; length$FFFF denotes a register write. No pointer into changing row/column scratch, layouts or source chunks is replayed later.

The MD fields in the common slot header are:

| Offset | Owned value |
| --- | --- |
| +$0C | Total occupied bytes, including common header |
| +$0E | Final legacy DMA source low 16 after transfer |
| +$10 | Original DMA source high bank |
| +$12 | DMA register-literal validity |
| +$14 | Original native VDP command latch |

Replay uses DMA from resident slot RAM, preserves record order/autoincrement, then restores those legacy DMA registers and the native command-latch side effect. The source-address values are register literals, never future memory reads. Record bounds are checked before any payload write; overflow is a visible fault rather than permission to overwrite adjacent owners.

Control storage FF7D00..7D7F is exclusively MD capture state. Test byte FF7D7E=1 requests same-frame capture/replay; count word FF7D1A and error word FF7D18 expose execution and failure. These below-$8000 RAM offsets require absolute-long addressing. Ordinary scenes must never interpret their native chunk data as queue ownership. FF7FF0..FF7FFF remains reserved for diagnostics.

`BP_MD_Begin(a0=slot)`, `BP_MD_End` and `BP_MD_Replay(a0=slot)` are the native lifecycle API. In overlap mode, VBlank first commits the MD slot matching the actual physical framebuffer-bank latch. New production begins only for the exact uploaded slot with its NativeReady bit set. If no visual owner is ready, input/music continue while palette, terrain, DPLC and raster producers retain their pending work. EndCapture publishes the completed owned MD stream without replaying the new frame immediately.

The same-frame RAM-DMA milestone on candidate E7FF4AD4 passed 33 independent comparisons: 11 each for SSZ, CTTZ and Kai, including forced foreground/background row and column flags. Comparisons cover all physical VRAM, CRAM, VSRAM, the actual 32 VDP registers from PicoDrive's VIDEO chunk 8, and native source/camera/palette/scroll/SAT workspaces. PicoDrive chunk 7 is emulator/audio state, not VDP registers. These controlled state-save tests are correctness checks only. The separate slot-bound test proves atomic rejection and outside canaries. Reports are `32x/generated/test-boss-md-capture-{3,5,7}.json` and `test-boss-md-slot-bounds.json`.

Strict unsaved timing, ticket/epoch ownership, palette synchronization, full queue/backpressure, debug and transition barriers remain separate acceptance requirements. The earlier ordinary-scene corruption diagnostic was traced to a test changing stage ownership during an in-flight publication. Deferring stage requests to the native callback boundary restores the unchanged five-zone player oracle (201,672 source pixels); static assembly alone was not used to close that investigation.

The JP1 build now dispatches custom encounters 3/5/7 to their dedicated arena deformation routine. This was a functional routing correction: the earlier override existed only in the unused Revision 0 deformation file. Existing Egg/BBZ/AA/Selector routes remain their MM/BBZ/AA/World routines.

Scroll experiments remain off by default. FF7D7C=1 selects CTTZ's uniform full-plane horizontal mode ($8B00) with four owned H-scroll bytes. C929 passed nine attack/camera/forced-stream comparisons (645,120 actual MD pixels), including active capture assertions for the exact four-byte FC00 record and owned mode register. This did not establish NTSC speed.

FF7D7A=1 restores SSZ's original column algorithm: retail sub_888422 decrements four counters by 1/2/3/4 once per simulation update, and the original unk_9BC872 table selects rates 4x6, 1x4, 3x6 and 2x4 across twenty columns. The native counters occupy FF7D40..7D4B, inside the existing exclusive control range. They initialize on entry/retry and do not advance on a duplicate deformation call for the same update. The actual 68000 oracle independently decodes the retail pointer table and verifies all eighty VSRAM bytes, duplicate updates, wrap and preserved registers.

FF7D7B=1 is currently only a diagnostic transport gate on encounter7, not a source-faithful Kai implementation. The audited 8BC6AE/8BC6C4 routines belong to Selector Obj2_0110, not Kai Obj2_0010; their mode contract is: source mode $0C uses $8B04 and eighty owned column VSRAM bytes; source mode $04 selects $8B00 with global V scroll and four H-scroll bytes; mode $08 selects $8B03 line scrolling. The camera mode is a byte offset into the original BRA.w dispatch table. Those Selector attack callbacks select these modes. Historical candidate376775 left Kai camera mode zero because native metadata omitted the original InitStageCamera seed. Candidate45EA2D seeds0104; live Kai then uses owned four-byte VSRAM/H-scroll with8B00. Its separate8937xx attack controller still requires its own source audit; Selector010C callbacks are not Kai evidence. The diagnostic column flags do not alter the original 32X field artwork. Candidate 3767754D passed nine controlled cases per encounter with physical eighty-byte VSRAM values, owned $8B04/80-byte VSRAM/four-byte H-scroll records, and exact direct/captured MD pixels (645,120 each). The encounter7 oracle explicitly selects mode $0C to test transport; it does not establish that Kai uses that mode. The earlier attribution to Kai was incorrect and is withdrawn. Reports: test-boss-ssz-columns.json and test-boss-column-scroll-{3,7}.json. These state-save checks establish correctness, not performance.

A separate later regression was traced by FC8499→F542 bisection to cumulative ordinary-scene VBlank overhead from the scroll experiments. Restoring only the new H-scroll predicates or only the VSRAM column predicates did not close it; the ROM-only control restoring the complete old VSRAM direct routine and bypassing both new H-scroll checks passed the unchanged five-zone player oracle. The source fix gives encounter0 an immediate original four-byte VSRAM write and its existing H-scroll path before boss-specific checks. Candidate 45EA2D87 passes all 201,672 player source pixels, 63 frames, 32 rotations, 32 mirrors and exact player/native-marker phase in all five zones. Boss capture paths remain available; this ordinary regression result is not a boss NTSC-speed result.

Candidate45EA2D live Kai mode04 is now observed throughout the busy1800-frame window with owned4B H-scroll/global4B VSRAM/8B00. It still fails strict timing (1,327 updates/presentations in1,800 video frames, maximumhold2); all1,800 atomicMD/fullticket checks pass, with32realringcandidates per player and no I/O timeouts. This is improved throughput, not full-speed acceptance.

The native capture copy now moves complete sixteen-byte groups with a word tail, retaining the original bounds check before any write and original outgoing register/CCR behavior (including odd legacy callers). The isolated C28D576A control passes 144 actual68000 old/new comparisons across lengths, offsets, flags, exact/overflow cases, every owned byte and canary; all33 fullVBlank hardware/source equivalence cases also pass. A matched B9E6 control measures the128-byte palette capture at4–5 scanlines versus3 for the new copy. This small VBlank saving is not an NTSC acceptance result.

Canonical source candidate1A7008E6 loads PackedFrame intoR2 at06000900 before the DecodeFrame BSR at06000902, with a NOP in its delay slot. ActualROM literal decoding proves the source address06002600. The earlier009406 ROM-only delay-slot experiment is withdrawn: a PC-relative load in a branch delay slot was not a valid control. The normal source build passes the unchanged five-zone player oracle, and strengthened actualCOMM tests verify decoded owned camera/layer as well as ticket/epoch/CLUT ownership. The complete cold/debug ownership prototype in that candidate remains under separate gameplay validation.

ROM packing now also owns the dynamic tail after Knuckles native code and before the fixed SH2 image atA0000. The new sixth archive hole starts at CB_PackedKnuxTailStart, so a future Knuckles-code change is reflected by the layout pass rather than overwriting that code. CandidateC3C61CE5 reclaims3,912 bytes at9F0B8..A0000; byte comparison proves all80000..9E978 sound/transition data unchanged and all new tail assets replace only priorFF padding. Final archive verification checks every relocated byte. No new per-frame cartridge artwork transfers are introduced.

The read-only installed-arena RAM audit on C3C61CE5 finds native chunk extents FF0880/FF0900/FF0C00 for SSZ/CTTZ/Kai, with live layout maxima16/17/23. FF2000..3BFF remains zero through settle and720 further live frames in each scene. Kai source terrain writes map through a native chunk-remap table whose maximum15 remains below that gap. The separate original-source chunk mirror starts atFF6000. This audit proposes no ownership change: transition loaders explicitly clear FF0000..7FFF and all other boss arenas are excluded. See audit-boss-custom-chunk-ram.json.

Diagnostic native ownership now routes all seven encounters, while opt-in, menu gating and publication defaults remain unchanged. Egg stage snapshots select resident bank9 explicitly and always use the original complete acknowledged-pair wire; stale delta/FIFO diagnostic flags cannot change that policy. The owned backend selects the original source scroll contract without requiring separate manual scroll bytes. Selector's World line producer selects mode0108 except while its original camera-bit0 attack owns mode010C.

MM's fourteen-byte prebuilt animation DMA commands are decoded into owned payload bytes, with legacy final DMA/latch values retained. World/MM/BBZ dictionary-column streams capture their80-byte stride and restore-two commands; source DMA-register preparation is withheld until replay. Selector's World8C shadow/highlight write, computed during simulation, is retained as a pending value and emitted into that frame's owned MD record. Successful drain/next entry invalidate unsealed pending values.

Candidate498DAAF2 passes all77 complete MD hardware comparisons (eleven per encounter, including forced foreground/background row/column jobs): physicalVRAM/CRAM/VSRAM/all32VDP registers plus original producer/source effects match exactly. Peak slot sizes are Egg2080, BBZ1876, SSZ1796, AA656, CTTZ1804, Selector1436 and Kai1812, below4608. Five additional controlled CPU/VDP cases prove the World8C writer leaves physical state unchanged before ownership replay and produces the exact final direct-mode registers. These tests use state saves for correctness and do not establish NTSC speed or cold/debug gameplay acceptance. See test-boss-all-seven-md.json and test-boss-world-mode-owned.json.

The structural prototype3482A56A separates sealed GPU input from MD records. BPN_MDStreamOffset=$400 leaves descriptor/HUD/stage/poses (maximum end$368 including FIFO padding) below the MD stream, so NativeReady may authorize MD capture without overwriting input still awaiting an actual GPU receipt. Common state/header fields remain explicitly owned and mutable; the GPU input itself is unchanged. The MD limit remains slot+$1200, giving3,584 bytes of record capacity. ARM still requires actual GPU readiness, full ticket/epoch/bank matching and its acknowledged transaction; physicalMD replay remains tied to the real framebuffer latch.

All77 controlled hardware/source comparisons pass on3482A56A with absolute slot peaks3,040/2,836/2,756/1,616/2,764/2,396/2,772. The unchanged ordinary five-zone player oracle also passes201,672 source pixels. Replay now preserves the incoming live software VDP latch across an old frame's hardware replay, rather than copying an old slot's historical latch into a newer producer. Capture extent arithmetic zero-extends the unsigned length and rejects32-bit wrap for both sign-extended and24-bit native RAM aliases. Prefix/wrap/overlap and asynchronous lifecycle tests remain separate gates, not inferred from the77 comparisons. Strict NTSC acceptance remains outstanding.
# Main-owned capture diagnostic validation

The `boss-main-md-credits-v2` research artifact (`25174f576d78b4623f9499364432750b59532a645303a65eb2c2df0ab5ad1e3c`) preserves the existing shared/private graphics payload. Main capture is opt-in and is not an NTSC performance acceptance.

The extracted production producer body matches the original VBlank producer across 77 final hardware/source-state cases. The correctness harness reassembles that body with equivalent absolute calls because its production fallthrough consumes the enclosing ownership wrapper's saved registers. The enabled scope is encounters 3/5/7 only; all 33 cases in that scope additionally prove physical VRAM/CRAM/VSRAM/registers remain unchanged before replay. Calling Egg's body outside that scope exposes an early DMA-source register write and is not supported main-capture activation. A separate actual-IRQ fixture preserves the active stream, cursor, slot, bounds and payload across 20 interruptions, including enable/debug/pause/scene eligibility changes. All seven actual COMM/full-ticket/CLUT tests pass.

Native-art fallback masks 0–14 (Sonic, dust, Tails body and tail flags) match original VRAM, CRAM, VSRAM and all VDP registers, with flag clears and no physical writes before replay. Mask 15 exceeds the existing 4608-byte slot and is a bounded rejection, not supported capture: the sticky error is set without crossing the slot. No slot capacity was increased. Normal Hybrid32X level paths bypass Sonic's native loader for both player slots outside debug, Tails body/tail native loaders for level mode, and native dust loading unconditionally. Debug/non-level transitions therefore remain subject to the existing drain/ownership barriers rather than an all-four-fallback support claim.

## Current adapter checkpoint (5447)

The frozen `boss-md-capture-adapters-v2` artifact is SHA256 `544726695082fab862ca503da94349ba1a4e6c7d9dcd29863832ae341b2dbf1b`. It includes the BBZ redraw-only tile adapter, AA full-row capture and transitive World/BBZ/MM streaming bus guards, with the source menu gate and main-capture defaults disabled. Main-owned capture eligibility remains encounters 3/5/7. Later adapter checks supersede the earlier Egg early-DMA limitation, but the forced pending MM row on 5447 still exposes a caller-side Z80 bus reassertion; its narrow guard is a follow-up source change, not yet a proved artifact. No all-seven main eligibility is implied.

Hash-matched 1,800-video normal/busy results are SSZ 1797/1144 updates, CTTZ 1335/997 and Kai 1800/1719. Presentations are respectively 1797/1144, 1334/996 and 1800/1719. Only Kai normal meets the unchanged strict thresholds; all busy cases remain release blockers. The experimental preview 64A87 passed root-reported actual menu/Start/retry routes for all seven with debug OFF. That routing result does not establish complete combat or full speed.

## BBZ scroll-key prototype ownership

The scoped BBZ cache reserves FF7D50..7D77 for production keys/counters.
Generated key FF7D50..57 and successfully sealed key FF7D58..5F each store
{epoch,X,BGY,magic}. The keys are not a replacement for frame ownership.
Only encounter2/act4, owned Mode2/main-capture/FIFO, nondebug/nonpause may
reuse them. The MD path requires active main capture, current epoch, valid
keys and exact eight-byte equality. On a hit it omits the unchanged896-byte
H-scroll payload but retains original DMA completion literals, software latch
83 and CCR.X=0. A new sealed key is published only after Error0 EndCapture
sets MDReady; credit initialization/cold/drain invalidate both keys.

Three diagnostic tools formerly wrote this production range. They now own
FF7D80..7DA7 only: work7D84/version7DA4 and canaries7D80/7DA6, below strict
observer7FA0. The capture-copy CPU oracle checks these canaries. Original
source chunks end7B7F, and production/strict diagnostics do not use the new
range. Historical immutable diagnostic ROMs retain their old addresses and
must not be combined with this prototype.

The192-byte static compound pointer map moved byte-exactly to96B30..96BF0,
verified FF in the original sound image. build_sound rejects MusicSodaPopEnd
beyond96B30 or any nonFF source byte through96C00. All audio outside owned
code/map holes is compared byte-exactly. Key routines end953F4 below the
95400 profiler; DMA/reset helpers end96FFA below97000; native data ends
3B1D16 below3B1D20 with10 FF bytes. The unchanged minimum-eight-byte padding
guard remains. No capacity, SH2 limit or stack boundary was increased.

BC96 is a negative exactness control: its generation hit tail returned wrong
CCR for an eight-aligned background Y. Corrected A4BEC541 has matching shared
and private payloads from CDCE; rendering/hardware parity and strict results
remain separate from its native generation/capture ABI proofs.
