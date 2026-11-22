# Supplied button graphics

The exact supplied PNGs are stored as `artunc/Objects32X/Buttons Floor.png`
and `Buttons Wall.png`. The floor sheet has two 32x16 cells. The wall sheet
has cells at X=0 and X=32; its blank separator is not a third frame.
Only transparent padding is removed. The second cell is the pressed state.
Floor/ceiling and left/right wall orientation follow the existing model flips.
The bases retain their original anchors; Isolated Island keeps its eight-pixel
vertical origin offset. No collision sizes or activation logic are changed.

Replacement coverage: Botanic Base's pressure switches and floor buttons;
Amazing Arena's two four-direction button families; Techno Tower's four
switch directions; Isolated Island's paired pressure switches and elevator
plate. Decorative World Entrance control cabinets retain their cabinet art.

## Palette and memory ownership

`tools/button_art.py` resolves each supplied RGB555 color against the existing
immutable common-object palette. All twelve opaque colors already exist there,
including opaque black. No palette approximation or new CLUT slots are used.
The main build now creates that common palette before compiling dependent
object banks. Source extraction contracts remain original reference data;
normal bank compilation applies the supplied artwork override.

AA, CTTZ and Island store the replacement pixels as external-palette source
bank 2001 inside each existing resident bank. The bank compiler preserves those
common indices instead of allocating level-dependent colors. BBZ uses tagged
build-time pixel values to bypass its time-varying native palette allocator;
the tags are removed before writing resident pixels. All image decoding uses
the existing SDRAM pose caches. No per-frame cartridge transfers are added.

Resident packed prefixes: BBZ 39,228 bytes (25,348-byte pose cache before the
existing actor-rotation workspace), AA 31,668, CTTZ 62,348, Island 21,296.
The main SH2 payload remains 257,168 bytes. Existing allocations are retained.

## Selected validation

User selected Test 1, artwork only. The 32X candidate assembled successfully.
`tools/test_button_artwork.py` passed 136 controlled NTSC artwork cases and
49,232 opaque pixel comparisons, independently reading the supplied PNGs.
Coverage includes all affected frame families, normal/pressed states, floor/
ceiling and left/right orientation, and the four time settings in each bank.
The exact tested ROM SHA256 is in `32x/generated/test-button-artwork.json`.

Activation, linked devices, partner behavior, NTSC timing, PAL and broader
regression suites were not selected and were not run. The native Mega Drive
ROM was not rebuilt. Editor previews still represent the extracted source art.

## Marina Madness follow-up

Marina Madness now includes the supplied directional and ship-launch button poses. Its common-palette bank 1999 and selected build, artwork and gameplay results are documented in MMShipButtons.md. Earlier validation above describes the original replacement pass.
