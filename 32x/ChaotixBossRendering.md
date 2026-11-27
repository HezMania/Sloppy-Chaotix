# Resident Chaotix boss rendering

Original compressed sprites are decoded by the reference ROM's own SH2 loader in an isolated in-memory reference instance (`tools/import_boss_sprites.py`). Reference files stay read-only. Normal builds consume the local decoded source contracts and compile them with `tools/build_32x_bosses.py`. No gameplay artwork comes from cartridge ROM after encounter entry.

| Encounter bank | Packed bytes | Models (including common rings) | Decoded cache bytes |
|---|---:|---:|---:|
| bbz | 42572 | 59 | 44532 |
| ssz | 44720 | 47 | 42384 |
| aa | 46528 | 50 | 40576 |
| cttz | 72096 | 72 | 23200 |
| final | 42580 | 41 | 44524 |
| kai | 63888 | 80 | 23216 |

All six banks use the existing 64-byte Egg bank header ABI. Each carries two private SH2 kernels and state blocks. Ordinary banks split geometry and sprites at screen Y112. Kai fields split at Y180 while scaled poses use their visible midpoint. BBZ, SSZ, AA, CTTZ and the selector prepare both geometry and sprites in original object order and divide each visible bounding box at its midpoint. The slave alone prepares and decodes each scaled pose, publishes its state (96 bytes normally, 112 bytes in prepared-all banks with viewport bounds) in an uncached mailbox, and waits for acknowledgment before reusing decoded memory. The master draws above the selected cut and the slave below it, with independent raster scratch. Source front-pass rendering stays on the slave. Common rings retain their original common palette indices; AA stores the eight ring frames as resident raw models to avoid first-use decoding. Aligned unity rows, including horizontal flips, bypass the intermediate sampling buffer while retaining transparent-pixel tests and alignment-safe copies. The actor rotation caches keep their separate 6,144 bytes. SSZ source86/frame34 uses two exact80-row slices; CTTZ source55/frame51 is one original252-by80 resident raw image. Shared source-canvas phase preserves fractional sampling and flips. A zero source scale defaults to unity to prevent unbounded sampling.

Bank header offset44 points to the1024-byte blank workspace. Offset56 points to the palette initialization flag and dirty-rectangle union; it is not general workspace. The particle header occupies blank workspace+16..71 and original RNG state starts at+128. Both kernels share that uncached workspace. The prepared-pose mailbox occupies blank+512..639 (flag at512, state at528; the final16 bytes are prepared-all viewport bounds); it does not overlap particles or RNG. The master resets the dirty union once restoration is complete, even when the preceding frame had no rectangles, before releasing either drawing pass. Both processors complete framebuffer writes before acknowledging a prepared pose. A previous diagnostic used offset56 and overwrote instructions; it is invalid performance evidence.

Source mode5 uses the original2048-particle capacity and original RNG/trajectory math in compact8-byte records. During active debris, the slave reserves16KB at StageMaskSpace, leaving6144 bytes in the first decoded-pose span plus the resident bank's tail. Cache ownership changes reset all pose cursors; expiration releases the pool and restores22528 bytes. Normal frames reserve no particle pool. Particle poses fit the reduced contiguous spans; large source canvases are sliced without changing pixels. No per-frame artwork transfer is added. C424 updates/draws particles after actors and other object layers; C425 spawns from a preceding model/flip metadata record. Kai's original mode0B field instead uses resident original sector/quad tables and the native top/bottom geometry passes.

## Palette ownership

Boss banks own CLUT0..95. Mutable source indices60..127 each retain independent slots, even if initial colors match; exact immutable common colors may share a slot. Source60 is unused/transparent in the final bank and does not consume a slot. The final bank owns all95 opaque slots. Source pixel indices and lower15 RGB555 bits are preserved. Existing player, HUD and common-object indices above95 are unchanged.

Metadata record C021 carries source index in X and RGB555 in Y. The palette hook processes synchronized records before drawing, mapping through the resident source-index map. Native target colors0..127 live at9D00..9DFF,128..159 at9CC0..9CFF, pending bits at9CA0..9CB3 and resource mode at9CB4. Changes that do not fit the128-record frame remain pending. Source command7/$1961 selects an additional resident bank25 variant with palette offset97. Black and white fades update cached RGB555 values through the same synchronized metadata path. Kai uses an actual retail encounter snapshot for its bank113 palette96..130; its earlier intro bank107 is resident but intro behavior is outside the standalone main-fight controller.

## Geometry ownership

Native mesh ID-to-resident-catalog selections occupy9C80..9C9F; unchanged source upload writes receive scratch9E00..9E7F. Original CTTZ points include two initial plates (9/10 vertices) and eleven fragment meshes; the final encounter has five source meshes. These immutable original XY vectors and original Q14 sine table stay in the resident bank. The SH2 retains the existing rotation/perspective calculation. Every kernel has private expanded16-vertex projection and polygon scratch. Native logic selects catalog entries by the original relocated source pointer; it does not perform per-vertex 68000 projection or substitute Egg Barrier triangles.

CB_SourceFrame selects original source-bank/frame models. Scaled packets use C480|modelID; unity scale is implicit, and other scales use a preceding C001 inverse-Q8 record. Missing source frames retain carry until the caller branches, so an absent compound piece cannot become an out-of-range model. Kernels also check model IDs before reading descriptors. Generic polygons use explicit C427/C428/C429 selectors for three/four/five vertices. Preceding vertex metadata tags C201|(sourceColor<<1) carry the full original color independently of the opcode. Axis-aligned rectangles use C426 and two records. Meshes use C42A with preceding three-angle/catalogID metadata carrying the same color tag. This separation prevents source colors32..38 or255 from being mistaken for rings, palette commands, viewport changes or scaled sprites. Six-vertex source polygons split into two source-exact quads before using this reserved subtype. Lost rings keep the existing special record32 and select resident compressed common ring models.

## Source compression and validation

SSZ body86:34 uses two exact80-row slices with monochrome row-run prefixes (descriptor flag2). Unity rasterization draws original opaque runs; nonunity transforms and particle births retain the original compressed pixels. CTTZ body55:51 uses resident raw8-bit pixels (flag4), with no pose-cache allocation or decompression, including original Mode5 particle births. Hot poses55:0/24 use lossless indexed row streams (flag3), expanded into CPU-private256-byte rows. Each nonconstant row chooses the smaller original packed-index representation or exact local-color runs (row mode6: a five-bit palette index and three-bit length code, with an explicit byte for lengths8..255). Widths are at most252; the final eight-pixel group may fill ignored padding up to256 bytes. Four resident trailing stream bytes bound the final packed read. Only original width pixels are sampled or emitted as particles.

Kai eligible poses use lossless nibble caches (flag1), retaining their exact local CLUT-index palettes. The shared palette-pair table occupies blank0..511, mailbox512..623, source rows624..815 and816..1007, and last-palette key1008..1011. Palette preparation and cache invalidation precede publication; acknowledgment precedes reuse. The original field uses relocated original clipping and Q8 edge raster code, shared immutable sector/quad tables and reciprocal data.

Candidate28ef6ac5 passes all2336 original sprite cases:1,272,167 opaque RGB555 comparisons and1,208,189 transparent framebuffer checks. The original Kai field independently passes12,596 original opaque pixels and48,844 transparent pixels. CTTZ's104 independent Q16 polygon/layer cases pass7,454,720 RGB555 comparisons, including priority/LIFO composition. Resource checks cover all six banks, exact palettes, source pixels, row formats, mesh vectors, ownership and alignment. These stationary fixtures disable obsolete-frame discard in memory and establish no NTSC timing claim.

Strict actual-entry and busy-fight tests remain failing for several encounters. On28ef6ac5 CTTZ produces587 gameplay updates and10 presentations in600 video frames, with maximum hold482; measured average graphics duration is22.8ms. Its prepared pipeline improves the earlier39.7ms result but does not meet NTSC. Kai's latest measured strict run produces600 updates/551 presentations with maximum hold17; this also fails. No thresholds or synchronization predicate have been weakened. New menu entries remain gated and the published ROM is unchanged pending complete gameplay and performance validation. Detailed test artifacts live in32x/generated and TEMPfolder; later candidate results supersede these recorded measurements.

The direct unity RLE prototypee0f97452 passed1536 clipped sprite cases and104 independent geometry/layer cases, but measured25.35ms per render versus21.97ms for ordinary mixed-row expansion. It was removed. The earlier mixed-row candidate1f9b0d9a passes512 original sprite cases and104 geometry/layer cases; strict timing still fails (587 updates,11 presentations, maximum hold487 in600 video frames). Neither visual correctness nor smaller resident data establishes NTSC speed.

Candidate5c54295d tested uncached cross-CPU mutable inputs without per-pose cache purges. Its512 sprite,104 geometry/layer and eight actual ring cases passed, but average rendering remained22.01ms versus21.97ms. The variant was removed; normal cache-coherence ownership remains unchanged. Failed optimization artifacts are retained only as separate immutable research builds.

CTTZ source55:0 uses a lossless four-pixel word dictionary (row mode7). Earlier measured candidates used this representation for the body; the current body is raw resident artwork. Each stream starts with row offsets followed by a four-byte-aligned dictionary of up to255 exact pixel words. Row headers carry mode7 and source height; byte IDs select dictionary words and FF introduces four literal bytes. The FF comparison uses an unsigned register comparison rather than a sign-extended8-bit immediate. Dictionary tails are padded only in private row scratch; original dimensions, alpha and Mode5 pixel birth order stay unchanged. Source55:24 retains mixed indexed/run rows. The compiler audits actual resident row modes and emits only the required0/1/6/7 decoders. The resource check independently verifies that audited mode set against resident streams.

The CTTZ prepared master no longer carries unreachable source-packet parsing or mesh projection code. It retains its raster, private state/edges and coherent mailbox entry. Candidatea66c8af9 passes512 sprite and104 independent geometry/layer cases after this1140-byte reduction. Candidate12c0f1dc additionally passes1536 center/edge sprite cases and104 geometry/layer cases with early unity-XY span setup and alignment-safe mirrored long loads. It retains the original path for other scales, including repeated source rows. Performance validation remains separate.

Candidate12c0f1dc still fails actual NTSC timing:588 gameplay updates and7 presentations in600 video frames, maximum hold199, average18.61ms per completed graphics pass. Its source-exact fast paths improve the earlier18.98ms result but do not satisfy full-speed synchronized presentation.

Prepared-all rendering now covers SSZ and AA as well as CTTZ. The source CPU retains vertex ownership until both CPUs acknowledge each draw; the master owns separate edge scratch and derives its reciprocal table from its own kernel base. Clipped edge initialization advances through every skipped segment, fixing the previous extra84 pixels at row112. The original Egg Barrier bank is unchanged.

Candidatec28bf59f SSZ passes912 source cases,104 independent shape/layer cases and both ordinary/monochrome Mode5 tests, including full2048-particle capacity and real framebuffer writes. Its actual graphics duration improves from15.09ms to10.16ms, but strict timing still fails (379 gameplay updates,221 presentations, maximum hold8 in600 video frames). Candidate0fce852b AA passes1008 source cases,104 shape/layer cases and Mode5 tests for both source banks; its timing remains separately measured. The generalized particle fixture keeps its prior SSZ defaults and selects other encounters only through an explicit environment option.

Candidate0fce852b AA normal paired entry passes600 updates/600 presentations with no held frame. Its two32-ring bursts retain600 gameplay updates, but596 presentations fail the unchanged minimum598 requirement; maximum hold1 does not override that failure. The measured normal graphics pass averages3.23ms. ACK-reassert candidate178e03a4 does not resolve SSZ or CTTZ timing (SSZ381 updates/219 presentations/maximum hold8; CTTZ588/7/199). These are diagnostics, not accepted releases.

The common player fixture now classifies Sonic motion using580 independently reconstructed sprite pixels rather than animated background pixels sharing Sonic's palette. Its synchronization/alternation assertions remain unchanged; Tails contributes594 independent sprite pixels. It also explicitly opts the debug-preview fixture into the existing debug-entry gate. The unchanged published-ROM NTSC baseline passes all five tested zones,63 source frames,32 rotations,32 mirrors,201672 sprite-pixel checks, restoration, clipping, foreground rules, flashing, native debug preview and Tails-only checks. The new boss candidate must pass separately after shared protocol changes.

## Current memory rebalance and exact recipe proof

The actor rotation caches now have four decoded slots each, retaining every source pose. Sonic/Knuckles own6760 bytes and Tails/cloned followers own5264 bytes. Knuckles and clone grouping is regenerated for four slots rather than truncating art. Common player, underwater, clone and synchronization regressions remain required before adoption.

Ordinary resident bank files/copies remain70720 bytes with64576 art bytes. Only CTTZ boss bank13 owns72768 art bytes; the global render allocation is78912 bytes including6144 rotation-cache bytes. The rotation region begins after the enlarged art capacity. The particle pipeline uses each bank's actual capacity; raw images bypass its reduced decoded-pose spans. No gameplay cartridge transfer is introduced.

Candidate0fc2b7bc proves the current two80-row SSZ slices and unsplit raw CTTZ body:912 SSZ and1536 CTTZ center/edge source cases, both104 independent geometry/layer cases, and both full2048-particle lifecycle/framebuffer checks pass. The corresponding strict tests fail: SSZ506 gameplay updates/93 presentations/maximum hold103; CTTZ591/13/512 over600 video frames. These exact visual results establish no NTSC acceptance. A subsequent boot-poll diagnostic changes synchronization only and remains under investigation. Clone-palette and ordinary-player synchronization checks also remain unresolved.

## Exact Kai ring-floor shortcut under validation

The original Kai primary collision index contains1024 zero bytes. Lost rings
use this primary index even when their native render flag selects32X artwork;
only the two player records may select a secondary collision plane. Every
possible block therefore resolves to the empty collision shape. The exact
two-tile native sensor result is `31-((ringY+8)&15)`, including negative and
wrapped coordinates. This is an empty-index result, not an assumed flat floor.

The shortcut requires encounter7 and the exact `CB_Kai_Primary` pointer.
Replacement indices retain the existing full solver. The normal boss builder
and resource/parity fixtures reject changes to the all-zero source index. No
RAM, graphics or palette allocation is added. Validation compares the actual
68000 result with unchanged `FindFloorNative`, including a replacement-index
Kai grid covering all256 shared shapes, both flips, every column and the
overhang/full-height boundary phases. Timing acceptance remains separate.

Candidate9f9d5abf passes204800 actual68000 floor comparisons, including all six
new arenas, AA and replacement-index Kai synthetic grids, and ordinary
TTZ/SSZ/CTTZ ring-dispatch fallbacks. Its compiled guard and live Kai primary
pointer are asserted. A fixed-input16-query diagnostic reduces32.02 to7.25
scanlines including identical setup; this is not full-speed gameplay evidence.

## SSZ panel command prototype

The twelve source state2/substate6 actors are visual rectangles. Their original
six-byte table entries contain signed byte extents and signed word offsets;
their vertex cache at source30..3F has no gameplay consumer. Initialization,
actor allocation and all other source fields remain original. State4 raster
and state8 platform caches are separate and retain their native routines.

The prototype replaces the two-record rectangle with one resident command:
world base X/Y and tag `C440+(source26>>1)|depth`. The SSZ private kernel holds
the original72-byte table, reconstructs the original ordered signed-word world
corners, and uses the existing exact rectangle rasterizer and source-color121
mapping. It adds no gameplay RAM or palette ownership. Both table and code
remain in the transition-loaded SSZ SDRAM bank. The unused original vertex
expansion is retained as a test reference. This is not yet an NTSC acceptance
claim; full framebuffer/CLUT parity and live timing are separate checks.

The rejected adjacent-packet experiment coalesced canonical world100/110
panels into tagC462, X=twelve-bit panel mask and Y=0. A different packet,
origin or depth breaks the run. The first single-to-mask conversion uses the
exact dirty-pair writer; subsequent bits belong to that already-dirtied current
frame record. All panel actors and state updates still run. The private kernel
renders every selected original rectangle in source color121; these same-color
rectangles commute, while intervening foreground/palette records remain barriers.
Its48-byte temporary state per CPU resided inside the SSZ bank, not native RAM.

Candidate482f80bf passes1962 actual native writer/capacity/barrier cases,
17 original-vertex framebuffer/CLUT/order cases and252 original single-panel
initialization/camera/wrap cases (19,281,920 pixel comparisons combined).
The captured GPU list is checked for the completeFFF mask; live C800 is a
producer buffer and may be partway through the next update. Resource checks
retain all original models/colors. These proofs establish correctness of the
experiment, not NTSC performance or release readiness. Matched strict results
showed no gameplay improvement: normal1094 updates/1093 presentations versus
the one-record baseline1094/1094, and busy900/900 for both over1800 video
frames. The batch production helper/dispatch was removed; immutable482f80bf
and its diagnostic fixtures preserve the rejected experiment.

## Full-FIFO writer latch prototype

Native control7BF4 is an owned word, `BPN_FullRecordFlag`. A successful
BeginNative reservation enables it only for configured OwnerMagic/Mode2,
UseFIFO and encounters2..7. All64 dirty pairs and the dirty word are set
before publishing the flag. Full FIFO uploads consume the complete owned
pose payload, so per-record changed-pair discovery adds no information.
The fast writer still stores each original six-byte record and preserves the
original GPR/CCR/X result; legacy, Egg and delta-only updates use exact tracking.

The latch ends at pose/descriptor sealing, EndNative, drain or cold entry;
ARM/physical identity faults also clear it. FIFO/mode selection belongs to the
configured epoch and cannot be changed during a reserved simulation. Its
control word is outside the actor/collision region and adds no graphics RAM.
This remains a performance prototype until the unchanged live tests pass.
# Rejected mirrored indexed-word experiment

The isolated B77B1656 CTTZ prototype reversed decoded four-pixel dictionary words directly into the overwrite framebuffer, retaining exact two-byte tails and all alignment fallbacks. It passed 3,072 original source/alpha cases, 104 independent geometry/layer cases, and the word/RAW/deduplicated-row particle birth and lifecycle proofs. Actual counters confirmed approximately 48,435 mirrored rows took the direct path after the priming interval.

Its strict 1,800-frame normal/busy results were 1,320/994 updates versus the matching 27CCC baseline's 1,310/997; both failed the unchanged target. A small diagnostic busy GPU mean reduction did not establish a useful gameplay-speed gain. The 36-byte production growth was therefore reverted; the original 72,712-byte CTTZ bank, source metadata and both kernel listings were restored exactly. The B77B artifact and functional/performance reports remain research evidence, not an adopted optimization.

The 5C4479CE compound prototype keeps CTTZ body pixels in raw 8bpp rows and shares four identical rows through a resident 16-bit row-offset table (descriptor5). Drawing and dissolution select the original source row before the existing flip/scale/clipping or particle traversal. The CTTZ header alone grows to68 bytes; offset64 owns a bank-relative capture callback. A332-byte immutable catalogue and the callback reside inside the72,644-byte bank. Normal decoded cache owns22,016 bytes plus124 resident-tail bytes; particle-active cache owns5,632 plus124. The512-byte palette shadow,2,048-particle capacity and original stack bounds do not change.

Eligible static CTTZ compounds reserve exactly their original N packet positions. Two descriptor records and N−2 zero tags replace native expansion; CaptureObjects reconstructs the original records in forward submission order before bucket construction. Unknown/RAM lists, unsupported modes and insufficient capacity use the legacy native path. ObjectCommitted remains owned by BP_Pending until expansion returns; a real next-BIND rejection test verifies that CAPTURED alone does not release it. The initial B5C41D29 prototype clobbered MACL and is a retained negative; 5C4479CE uses shift/add address arithmetic and passes the preserved-register proof.

5C4479CE passes1,282 actual SH2 expansion cases,1,536 rendered source/alpha cases,104 independent geometry/layer cases and8,192 exact flipped particle births with full lifecycle/framebuffer/palette checks. The matching strict1,800-frame normal/busy results remain1,365/1,003 updates and presentations, so this is not full-speed acceptance.

The8CBD73CC bucket-layout prototype retains128 nodes and16 heads. Each four-byte node stores an unsigned ObjectFrame byte offset and an unsigned next-node index+1; zero ends a list. The32-bit heads also store index+1. Both readers reconstruct the uncached node/frame addresses explicitly, so no truncated absolute pointers or address-boundary assumptions are introduced. Stable insertion, metadata classification and bucket traversal order remain unchanged. Shared payload falls from258,476 to258,004 bytes; each private master grows20 bytes. The reclaimed472 bytes are unused headroom in this prototype.

An actual SH2 comparison against the immutable5C4479CE pointer-node implementation passes616 cases across11 ordinary/boss banks, all256 low-byte tags,16 priority/overlay selectors and counts through128, including source immutability and unused-node canaries. All seven frame/CLUT protocol tests pass. Visual checks pass2,336 private sprite cases, five banks'520 independent Q16 geometry/layer cases, original Kai field pixels/transparency, and Egg sprite/polygon/cockpit layering. The generic Kai Q16 fixture lacks a prior reference artifact; no new reference was generated from this candidate. These checks establish layout equivalence, not NTSC timing.

The6DF3A6E7 bank13 cache prototype uses the existing512-byte metadata allocation as32 sorted key/pointer entries(256B),32 capacity/age pairs(128B), and128B of slave-only temporary state. Other banks retain64 entries. Allocation selects the smallest fitting hole in either existing owned span; when necessary it evicts the entry with the oldest modulo16-bit presentation age. Only metadata shifts, never artwork. Existing prepared-job ACK ownership still blocks replacement while the master reads a pose. No stack space, particle capacity, render capacity or SDRAM allocation is added. The shared payload remains258,480 bytes below the unchanged258,560-byte guard.

Actual SH2 tests pass3,210 LRU calls including age wrap/ties,32-entry pressure, split spans and all retained pixel data after every call;1,710 ordinary-cache calls preserve64-entry behavior. An actual transition seeded with64 stale ordinary entries proves count0 before bank13's first decode and clean first-span accounting. The preceding ADEC prototype left a stale diagnostic first-span extent;6DF resets it when entering an empty cache. A forced900-byte cache test holds the master's832-byte pose for12 video frames, verifies immutable pixels/metadata, then releases the real ACK and completes READY/ARM/physical presentation. Source/geometry, full2,048-particle lifecycle and all seven frame/CLUT protocol proofs pass. The earlier ADEC timing results(1,379 normal and1,006 busy updates per1,800 video frames) failed and regressed the matching dynamic-compound baseline; functional proof does not establish a performance benefit or release acceptance.

The LRU strategy was subsequently removed from the active source; the2F circular allocator is restored. The6DF binary/source and standalone LRU helper remain archived research controls. The8CBD compact bucket layout and validated compound expansion remain separate retained changes.

The rejected EABAAB45 hardware-cleanup experiment required the existing master-only AutoClearMode1, explicit physically committed Active2 ownership and width≥64.420 isolated SH2 cases passed110,100,480 full framebuffer-byte checks across all seven banks, with unchanged front bank/CLUT, page boundaries, stack/PR/R4, and CPU fallback for Active0/1 or invalid modes. Diagnostic four-call CTTZ clear totals were11 WDT ticks for CPU versus27 for auto-fill at308×116 pixels;512×240 was34 versus93. Strict normal/busy timing also regressed, so the marker2 lifecycle, early-layout5 cleanup and private hardware gate were all reverted. The attempted9B version without the Active2 gate failed cold priming; a two-byte CPU-only control and the scoped EABA gate closed that failure. The rejected path's full interrupted-Drain lifecycle proof was not completed. Only the independently audited unreachable K1 clear entry is reduced to RTS/NOP; K0 clearing keeps its original CPU behavior.
