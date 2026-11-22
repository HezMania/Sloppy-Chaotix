"""Read canonical terrain words independently of the runtime dictionary decoder."""
import re
import struct
from pathlib import Path


def canonical_rows(root: Path, zone: str, address):
    source = (root / f'_inc/{zone} Archive.asm').read_text()
    path = re.search(zone + r'_SharedRows: incbin "([^"]+)"', source)[1]
    raw = (root / path).read_bytes()
    offsets = sorted({int(x) for x in re.findall(zone + r'_SharedRows\+(\d+)', source)} | {0})
    locations = {address(f'{zone}_DictChunk_{i}'): offset for i, offset in enumerate(offsets)}

    def word(chunk_pointer, offset):
        # Resolve only the chunk identity through the listing. Expected pixels
        # come from the unchanged canonical 512-byte rows, never dictionary data.
        return struct.unpack_from('>H', raw, locations[chunk_pointer] + offset)[0]

    return word
