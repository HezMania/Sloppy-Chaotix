"""Convert the supplied 320x224 title PNG to native Mega Drive tiles and map.

Uses only Python's standard library. Run manually after editing Title.png.
"""
from pathlib import Path
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]/'artunc/Crackers'


def png_pixels(path, *, alpha=False):
    data = path.read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    cursor, compressed = 8, bytearray()
    while cursor < len(data):
        length = struct.unpack_from('>I', data, cursor)[0]
        tag, payload = data[cursor+4:cursor+8], data[cursor+8:cursor+8+length]
        if tag == b'IHDR':
            width, height, depth, kind, _, _, interlace = struct.unpack('>IIBBBBB', payload)
            assert depth == 8 and kind in (2, 6) and interlace == 0
        elif tag == b'IDAT':
            compressed.extend(payload)
        cursor += 12+length
    channels = 4 if kind == 6 else 3
    stride = width*channels
    raw, previous, rows, cursor = zlib.decompress(compressed), bytes(stride), [], 0
    for _ in range(height):
        filter_type = raw[cursor]
        row = bytearray(raw[cursor+1:cursor+1+stride])
        cursor += stride+1
        for x in range(stride):
            a = row[x-channels] if x >= channels else 0
            b = previous[x]
            c = previous[x-channels] if x >= channels else 0
            if filter_type == 0: prediction = 0
            elif filter_type == 1: prediction = a
            elif filter_type == 2: prediction = b
            elif filter_type == 3: prediction = (a+b)//2
            else:
                assert filter_type == 4
                p = a+b-c
                distances = [abs(p-a), abs(p-b), abs(p-c)]
                prediction = [a,b,c][distances.index(min(distances))]
            row[x] = (row[x]+prediction) & 255
        rows.append([tuple(row[x:x+(channels if alpha else 3)]) for x in range(0, stride, channels)])
        previous = row
    return width, height, rows


def main():
    width, height, pixels = png_pixels(ROOT/'Title.png')
    assert (width, height) == (320, 224)
    levels = [0, 52, 87, 116, 144, 172, 206, 255]
    indices = [[min(range(8), key=lambda n: abs(levels[n]-sum(rgb)/3)) for rgb in row] for row in pixels]
    tiles, lookup, mappings = [], {}, bytearray()
    for ty in range(28):
        for tx in range(40):
            tile = bytes((indices[ty*8+y][tx*8+x]<<4) | indices[ty*8+y][tx*8+x+1]
                         for y in range(8) for x in range(0,8,2))
            if tile not in lookup:
                lookup[tile] = len(tiles)+128
                tiles.append(tile)
            mappings.extend(struct.pack('>H', lookup[tile]))
    palette = [n*0x222 for n in range(8)] + [0]*7 + [0xeee]
    (ROOT/'Title Tiles.bin').write_bytes(b''.join(tiles))
    (ROOT/'Title Map.bin').write_bytes(mappings)
    (ROOT/'Title Palette.bin').write_bytes(struct.pack('>16H', *palette))
    print(f'Title: {len(tiles)} unique tiles, 40x28 map')


if __name__ == '__main__':
    main()
