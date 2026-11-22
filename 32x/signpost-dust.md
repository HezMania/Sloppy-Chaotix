# Supplied signpost and spindash dust on the 32X

The signpost uses the supplied five-view spin sheet and seven character faces.
The existing animation sequence, trigger logic and completion logic are retained.
The final portrait is selected from the current leader identity. Sonic/Tails and
Knuckles/Tails load both possible faces; the four solo Sonic-clone placeholders
load the supplied Mighty, Vector, Charmy or Espio face. Selecting a placeholder
does not replace its playable Sonic-clone graphics or life HUD.

The spindash dust uses all seven 48x48 cells from the supplied sheet, retaining
its two source colors. Only transparent canvas margins are omitted from storage.
The existing two-update-per-frame animation is retained. The two existing dust
objects follow their leader/follower role and face in the parent's direction.
Their shared foot origin accounts for Tails' four-pixel shorter standing radius.
The hybrid path queues dust on the 32X and skips native tile DMA. Native-only
builds retain the previous fallback assets and renderer.

## Sources and representation

- `artunc/Objects32X/Signpost Spin.png`: supplied file, 240x56.
- `artunc/Objects32X/Signpost Characters.png`: supplied file, 384x56.
- `artunc/Objects32X/Spindash Dust.png`: supplied file, 336x48.
- `tools/signpost_art.py`: lossless common-art encoding and supplied frame views.
- `tools/build_32x_objects.py`: shared primitive/model definitions.

No artwork or lettering is synthesized. Opaque pixels use the supplied RGB
colors converted to RGB555. The side-on sign view is an exact horizontal mirror
of its supplied opposite view. The shared 24-pixel-wide post base preserves the
complete foot. The new 56-pixel-tall sign retains the old bottom world position;
its top is eight pixels higher than the old 48-pixel sprite.

## Palette and memory ownership

Existing common RGB555 assignments are retained in `Common Palette Slots.json`.
The common allocator reuses exact RGB555 colors instead of consuming free entries
for aliases. Signpost-only portrait colors occupy a 16-entry private pool, loaded
with the selected character bank. Knuckles' supplied HUD colors are reused exactly
where they match its supplied sign portrait. Each clone has its own exact palette
and water-plan selection. No per-frame cartridge art transfers are introduced.

Exact actor-color aliases use the existing resident pixel-pair lookup tables.
Marina Madness additionally aliases constant source colors to identical immutable
common entries only when all 20 original palettes agree; source RGB555 values
remain unchanged. The temporary water palette cannot tint every additional sign
color within its 256 entries. Signpost-exclusive entries retain their dry colors.
Consequently, signposts placed underwater in Debug Mode are not fully tinted.
Existing underwater actor/common-object colors retain their existing treatment.

Common codecs 5 and 6 add resident byte-LZ4 and local palette-pair-LZ4 options,
chosen only when smaller than the existing codecs. The shared raw 6,656-byte
ring/monitor prefix is preserved. Shield decoding keeps its separate 2,304-byte
buffer; other common decoded images are bounded at 1,920 bytes, enforced by the
producer. Character portrait slots total 1,320 bytes: 844 for the selected face
and 476 for Tails. Transition copy lists also use cartridge-only scratch records
in the unused padding beyond Legacy Tower's 46,080-byte backdrop. Gameplay cache
capacities and rotation buffers are retained.

Final resident payload: 257,924 bytes, below the existing 258,048-byte limit.
No memory or timing threshold was relaxed. Future asset additions will need
further storage planning; there are 124 payload bytes remaining.

## Selected tests and results

The user selected Test 1 only for each request. The build completed with zero
errors and the existing empty Island_RasterFine4 warning. The final candidate
passed 264 artwork/animation cases, comparing 200,046 opaque source pixels in
an NTSC PicoDrive artwork fixture:

- 146 signpost cases: all five native frame IDs for all seven supplied faces,
  all four sprite orientations, and both resident leader identities in each pair.
- 98 dust image cases: all seven source frames, both horizontal facings, for all
  seven character choices.
- 20 production dust-callback cases: full seven-frame cycles, parent X/foot Y,
  leader and follower roles where present, and no native dust DMA request.

The opposite-leader artwork fixture selects the existing identity field; it
is not a gameplay leader-swap regression. The dust callback fixture sets charging
state directly; it does not test controller charging/release behavior. The source
pixel fixtures isolate artwork and do not establish normal gameplay speed.

Not selected/run: signpost trigger/results/camera-lock regressions, spindash
charging/release and swap behavior, busy-scene or NTSC timing benchmarks, broader
shared-renderer regressions, native-only ROM rebuild, or an underwater placement
artwork check. No full-speed claim is made from a successful build or these tests.

Reports: `generated/signpost-dust-verification.json` and the seven
`generated/test-signpost-dust-<character>.json` files. Fixture:
`tools/test_signpost_dust_art.py`.
