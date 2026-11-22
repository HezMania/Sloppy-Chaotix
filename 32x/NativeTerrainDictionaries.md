# Native terrain dictionaries

The canonical editable zone archives and their expanded row files remain the
source of truth. `tools/build_native_row_dictionaries.py` derives ROM storage
for Speed Slider, Amazing Arena, Techno Tower and Marina Madness. No tile,
palette, layout or collision-index changes are part of this transformation.

Each chunk has eight word indices naming its 64-byte top/bottom tile-row pairs.
AA, CTTZ and MM retain contiguous 64-byte pairs. SSZ additionally deduplicates
the exact eight-byte 16×16 tile blocks: a pair contains eight long byte offsets,
and `SSZ_RowBlocks` stores the original two top and two bottom tile words.
Long offsets preserve the existing four-byte horizontal stride. Neither format
requires decompression or RAM allocation during gameplay.

`Terrain_GetRowPair`, `Terrain_CopyStrip` and `Terrain_GatherColumn` consume
these formats. Dedicated boss replacement arenas retain contiguous pairs and
use their own pair pool. Native VBlank row/column buffers retain their existing
ownership at C700..C7FF and the existing column scratch locations. All 32X
artwork remains in the resident object banks; these dictionaries describe the
Mega Drive terrain plane only.

The current generated report records 414,976 bytes saved. SSZ block lookup adds
work to the native streaming loops, so the final integrated candidate requires
the existing strict NTSC busy, slope and synchronized-presentation tests.

Validation reads the assembled ROM and reconstructs every canonical source
word (`tools/verify_native_row_dictionaries.py`). The MM row/column fixtures
also derive expected words directly from the unchanged expanded archive,
independently of the runtime dictionary decoder. Passing resource checks alone
does not establish gameplay or timing performance.
