# Boss presentation pipeline audit

Status: read-only design audit; no pipeline is implemented or accepted. The strict gameplay/presentation thresholds remain unchanged.

## Feasible scheduling model

A boss-only queue can overlap immutable captured frame N on the SH2s with native simulation N+1. Native Mega Drive display data for N must be committed at the same VBlank as the 32X framebuffer for N. This adds one presentation interval of latency to the present serial schedule; it does not reduce gameplay or display cadence. With approximately11ms native work and13.67ms rendering, serial scheduling cannot fit16.67ms, while overlapping stages can in principle fit if each stage, including capture/transport, stays below that interval. This is an architectural opportunity, not a performance result.

Keep separate ownership for live simulation, captured pending frames, and the presented frame. A slot needs an encounter epoch and frame ticket, explicit native-snapshot-ready and GPU-queued/ready state, and release only after the corresponding native commit and physical framebuffer latch. Two pending native slots are needed: one can remain owned by N while N+1 is assembled. Initial pipeline filling and transitions must happen behind the existing loading/fade barrier.

The current early `Mars_Publish` in `_inc/DeformLayers.asm` occurs before scanline generation and `BuildSprites`. It can start the GPU using final actor/camera/object data while the native side finishes the same slot's SAT/scroll/VDP snapshot. That slot must not become presentable until both halves are complete.

## Native RAM ownership

| Address | Size | Assessment |
|---|---:|---|
| FF3C00..FF5FFF |9,216B | Strongest common boss queue candidate, conditional on the existing all-encounter maximum chunk119 proof including mutable selector/Kai remaps. Chunk119 ends immediately before3C00. |
| FF6000..FF7B7F |7,040B | Original source chunk mirror/query state; live controller ownership, unavailable. |
| FF7B80..FF7FFF |1,152B | Audited high native chunks unused in live boss scenes; suitable control/header/counters. Transition loading clears it. Do not combine with the unadopted RAM-hot diagnostic. |
| FF9000..FF9BFF |3,072B | Not a common free region: AA's resident native animation atlas owns all3,072B. CTTZ owns2,048B from9000; its custom arena skips ordinary animation, but that does not free AA's ownership. |
| FF9C00..FF9EFF |768B | Boss VScroll, geometry IDs, palette pending/high/low caches, geometry scratch and original boss work; unavailable. |

`v_loopregions` aliases9000, and Sonic's loop lookup is gated to GHZ/obsolete SLZ, but the AA/CTTZ animation atlas ownership independently prevents a universal9000 allocation. Other zones also load/clear this area during transitions.

A conservative uncompressed per-slot display snapshot is roughly2.1KB: up to640B SAT,896B line-scroll data,256B dry/water palettes,128B VScroll, camera/flags/register values and a small header. The128-record 32X pose stream adds768B plus player/HUD/stage metadata if a native pending copy is needed. This leaves about1.6KB per4.6KB slot for recorded VDP jobs in a double-buffered3C00..6000 region. Actual worst-case job bounds must be counted before committing this layout; two-slot fitting is not yet proved. AA uploads only4B HScroll, but a common slot should support the full896B path.

## Work that must be separated from presentation

Native VBlank is not currently a pure commit operation. In `sonic.asm`, VBlank writes VSRAM before dispatching VBla08; VBla08/0C then read inputs, run `BBZ_AnimateEarly`, upload CRAM/HScroll/SAT and player patterns, duplicate live cameras/scroll flags, and run terrain streaming/HUD/DPLC/raster work. A pipeline must retain real-time input/audio processing while separating generation from frame-owned display commits.

- Generate animation/palette state once per simulation frame. BBZ/AA animation work currently executes in VBlank and mutates timers/state as well as writing VRAM. Running it later against live N+1 state cannot recreate N.
- Capture SAT, HScroll, palettes, VSRAM/VDP register state and every mutable DMA source. The arena audit identified C700/C780 row scratch and CF80 column scratch that are repeatedly overwritten. Deferring pointers into these buffers is unsafe; record their bytes while generating N.
- Source raster callbacks in `_inc/Chaotix Boss Source.asm` read and clear `CB_Work+$22` command blocks. The selector callback emits two control/data pairs; later callbacks emit up to8 pairs or20 entries with two tile writes each. Capture/translate those commands and acknowledge the producer at capture time. A delayed callback must not clear live N+1 commands.
- `CB_WriteSourceBlock` changes the native/source chunk data used for future collisions. Native terrain row/column commands for N must be generated before N+1 mutates these maps, or use an immutable snapshot. Delaying only camera flags and then streaming from live maps is incorrect.
- Kai's MD terrain camera is distinct from the player/32X camera. Capture `CB_TerrainScroll`/its derived scroll data as well as the player packet camera; do not substitute one for the other.
- `Players_VBlank` performs dust/tails/tail pattern uploads, not character-profile publication. Pending graphics flags must be captured/acknowledged once or proved inactive in these encounters. Committing N must not clear future N+1 requests. DPLC and debug HUD paths also require capture or an explicit drain barrier.

## 32X palette and transport constraints

32X CLUT is shared by front and back buffers. An overlapped render of N+1 must stage its palette RGB values and commit them with N+1's display latch; applying C021/white-flash/profile palette changes during rendering would recolor front frame N early. Existing player palette commit-after-swap behavior is relevant, but boss, player and HUD ownership must all refer to the same frame ticket. Renderer-side memory accounting must include this staging.

The current global COMM8 latest-command validity predicate and unconditional native `Mars_ConsumeFrame` are serial-protocol constructs. Queued N must remain valid while N+1 is transported without being silently discarded. Replace the ownership model with an immutable ticket/epoch validation scheme; simply bypassing `FrameStillCurrent` is not a solution. Acknowledgement that rendering is queued is distinct from the physical framebuffer latch used for the matching MD commit.

The slave currently receives pose transfers while idle. Stable13.67ms rendering can leave time before the next16.67ms producer publication, but spikes and character-profile requests must not force transfer timeouts. FIFO cancellation remains unresolved and is not approved as a prerequisite or shortcut.

## Required barriers and failure behavior

- Level load/retry, title/hub exit and selector-to-Kai transitions must drain or explicitly cancel old tickets before SDRAM art-bank replacement or FF0000..7FFF chunk loading. Those operations overwrite the proposed queue region.
- Preserve pause, frame-step and debug semantics: finish the last captured frame once, hold it, then resume with consistent tickets. Large debug camera jumps need a cold/full terrain refresh barrier rather than deferred incremental streaming against an unrelated view.
- Leader swaps/death takeover can remain ordinary per-frame snapshots if all character art remains resident and profile/palette ownership is frame-tagged. Any bank replacement requires a drain barrier. Audio and input must continue to service physical VBlanks; they must not wait behind display DMA or GPU readiness.
- No slot may be reused before both consumers release it. Queue-full behavior cannot overwrite/drop simulation snapshots to obtain a passing presentation count. Sustained GPU work above16.67ms still needs optimization; buffering only absorbs bounded latency spikes.

Before implementation, finish the exact VDP job-size bound, SH2 snapshot/palette memory plan, encounter-epoch protocol and startup/exit sequence. Then validate source graphics, controls, all transition/debug paths and the same strict busy timing checks, including a long window without state serialization.
