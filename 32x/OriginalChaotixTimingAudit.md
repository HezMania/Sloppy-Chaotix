# Original Chaotix CTTZ rendering baseline

This audit compares original game behavior in the existing PicoDrive harness. It does not change Sonic Engine's requirement for synchronized NTSC gameplay and presentation.

## Unmodified original fight

`tools/measure_original_cttz_cadence.py` loads a state reached through the original Techno Tower Act 5 camera trigger and boss introduction. It forces US NTSC, disables frameskip and 68000 overclock, and retains original game and SH2 code. Guided rolling player contacts change player positions/state only; boss health, phases, cooldowns and rendering are not patched.

The report is `32x/generated/original-cttz-ntsc-cadence.json`. Across 1,437 video frames, the original game accepted 1,437 gameplay VBlanks but submitted/presented 1,361 rendered frames. The stationary phase accounted for 600 updates and 585 presentations; eight real damage contacts accounted for 421 updates and 421 presentations; the initial defeat phase accounted for 129 updates and 70 presentations. These are observations of this emulator/core configuration, not a hardware timing claim.

The source particle list remained empty during this run, despite two source Mode 5 object frames. Consequently this run does **not** establish the original busy-particle throughput. A separate frozen-simulation emitter probe also produced no particles and is diagnostic only; no particle performance conclusion is drawn from it.

## Original scheduling

Reference `chaotix-master/src/main.asm`:

- `StageLoop`, around line 7042, clears bit 7 of `byte_FFFFD1`, waits for the VBlank handler to set it, and then updates players and stage objects once. It does not run catch-up updates.
- `VInt_StageInit`, around line 7066, returns early if that flag remains set; accepted updates increment `word_FFE004`.
- `FlushMarsColors`, around line 4092, checks whether the SH2 command port is available. It increments `word_FFE006` only when ready and submits the queued frame-swap command when `byte_FFFCE7` is set.
- `DrawObjects`, line 898, sorts objects into depth layers and sends their rendering commands through `QueueMarsDrawCmds`/the DREQ FIFO.

The fixture records both counters and the actual framebuffer selection bit. Gameplay and rendering therefore have separate observed cadence.

## Techno Tower body 55:51

The original live SDRAM has bank 55's frame table at `06024D18`, frame 51 at `06030780`, and the bank ending at `0603578C`: 68,212 bytes including the table and source span frames. All 52 bank-55 frame pointers are resident SDRAM addresses.

Frame 51 is 252 by 80 pixels: 80 full-width spans, 20,160 opaque pixels, no transparent pixels, 41 indexed colors. Its resident representation is 20,492 bytes: a frame bounding box, per-span bounds/Y, native 8-bit CLUT indices and terminator. The ROM source `src/mars/sprites/055.asm`, Frame051, is compressed; the original resource loader has already expanded it before drawing.

The actual body actor uses raw rendering mode 0, bank 55, frame 51, and unity scales `0100/0100`. Native `DrawMarsSprite_NoScale` emits SH2 command 1. The original SH2 DREQ dispatch at binary offset `09B8` routes that command through `0A54` to the unity span copier at `1F18`. This copier clips span extents and uses word loads/stores in its specialized flip loops. It does not perform our current per-row packed-index decoding or a per-pixel palette lookup.

This suggests a concrete optimization: reserve space for this original expanded opaque pose and use a direct clipped copy path. It requires an explicit SDRAM ownership change: the original full bank already exceeds our private 64 KiB bank allowance, before shader code/workspace. It cannot be achieved by simply expanding the existing compressed bank in place.

Other original resource pointers can point into ROM: banks 54, 56 and 57 do so in the inspected state. This describes the retail renderer; it does not authorize per-frame cartridge art transfers in Sonic Engine.

## Emulator limits

The measured DLL is identified by SHA256 in the JSON report. Its precise upstream commit has not been established. Current upstream source is useful for identifying model limits, but is not proof of the exact DLL's behavior:

- [32X scheduling and clock conversion](https://github.com/libretro/picodrive/blob/master/pico/32x/32x.c) uses clock multipliers and idle/poll detection; state loading explicitly wakes processors because poll state is not serialized.
- [32X memory implementation](https://github.com/libretro/picodrive/blob/master/pico/32x/memory.c) documents memory wait ranges, directly maps SDRAM read aliases, and approximates framebuffer status polling. Comments describing hardware latency do not establish that every DRC memory instruction pays that latency.
- [SH2 dynamic compiler](https://github.com/libretro/picodrive/blob/master/cpu/sh2/compiler.c) assigns instruction costs and can add handler costs. Generic direct-memory accesses must be distinguished from handler-mediated accesses when interpreting performance.
- [Core options](https://github.com/libretro/picodrive/blob/master/platform/libretro/libretro_core_options.h) describe DRC as less accurate than the interpreter. These results therefore remain emulator observations, not cycle-exact hardware validation.

## Tests performed

- Original source scheduling and live resident frame-format inspection.
- Unmodified original CTTZ NTSC cadence: eight real damage contacts, stationary fight and defeat sequence; report saved.
- Isolated Mode 5 diagnostic: no particles observed; busy-particle baseline remains unverified.
- No Sonic Engine timing threshold or production artwork/storage policy changed.
