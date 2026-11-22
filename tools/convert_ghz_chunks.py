"""One-time conversion: SOURCE_MAP256 SOURCE_LEVELS OUTPUT_ROOT.

Inputs are original S1 Kosinski chunks and ghz1/2/3/bg.bin layouts.
Normal builds use the converted editable assets, without these inputs.
"""
from pathlib import Path
import hashlib
import json
import struct
import sys


def kos_decode(raw):
    pos, bits, left = 2, int.from_bytes(raw[:2], "little"), 16
    out = bytearray()

    def bit():
        nonlocal pos, bits, left
        b = bits & 1
        bits >>= 1
        left -= 1
        if not left:
            bits = int.from_bytes(raw[pos:pos+2], "little")
            pos += 2
            left = 16
        return b

    while True:
        if bit():
            out.append(raw[pos])
            pos += 1
            continue
        if not bit():
            length = (bit() << 1 | bit()) + 2
            offset = raw[pos] - 256
            pos += 1
        else:
            lo, hi = raw[pos:pos+2]
            pos += 2
            offset = ((hi & 0xF8) << 5 | lo) - 8192
            length = hi & 7
            if not length:
                length = raw[pos]
                pos += 1
                if not length:
                    break
                if length == 1:
                    continue
                length += 1
            else:
                length += 2
        for _ in range(length):
            out.append(out[len(out)+offset])
    return bytes(out)


def to_s3(w):
    assert not w & 0x8400, "GHZ must use <=1024 blocks and S1 solidity"
    return (w & 0x3FF) | ((w & 0x1800) >> 1) | ((w & 0x6000) >> 1) | ((w & 0x6000) << 1)


def to_s1(w):
    return (w & 0x3FF) | ((w & 0x3C00) << 1)


def read_s1(path):
    raw = path.read_bytes()
    w, h = raw[0]+1, raw[1]+1
    assert len(raw) == 2+w*h, path
    return [list(raw[2+y*w:2+(y+1)*w]) for y in range(h)]


def layout(fg, bg, base):
    """Native S3K 4KB header/row-pointer layout; unused row pointers are zero."""
    out = bytearray(4096)
    struct.pack_into(">4H", out, 0, len(fg[0]), len(bg[0]), len(fg), len(bg))
    cursor = 8+32*4
    blank = base+cursor
    cursor += 256
    for plane, rows in enumerate([fg, bg]):
        pointers = []
        for row in rows:
            pointers.append(base+cursor)
            out[cursor:cursor+len(row)] = bytes(row)
            cursor += len(row)
        assert cursor <= 4096, "S3K layout capacity exceeded"
        for y in range(32):
            row = y
            ptr = pointers[row] if row < len(rows) else 0
            struct.pack_into(">H", out, 8+y*4+plane*2, ptr)
    return bytes(out)


def main():
    source, levels, dest = map(Path, sys.argv[1:4])
    data = kos_decode(source.read_bytes())
    assert len(data) % 512 == 0
    old = [bytes(512)] + [data[i:i+512] for i in range(0, len(data), 512)]
    chunks, ids, quarters = [bytes(128)], {bytes(128): 0}, []
    for c in old:
        q = []
        for y0 in [0, 8]:
            for x0 in [0, 8]:
                words = [struct.unpack_from(">H", c, y*32+x*2)[0]
                         for y in range(y0, y0+8) for x in range(x0, x0+8)]
                small = struct.pack(">64H", *(to_s3(w) for w in words))
                if small not in ids:
                    ids[small] = len(chunks)
                    chunks.append(small)
                q.append(ids[small])
        quarters.append(q)
    assert len(chunks) <= 256, "Extend chunk IDs before exceeding 256 definitions"

    def split(rows, regions=False):
        return [[v for c in row for v in ([c, c] if regions else quarters[c & 127][y*2:y*2+2])]
                for row in rows for y in range(2)]

    def digest(rows, behind):
        out = bytearray()
        for y in range(len(rows)*16):
            for x in range(len(rows[0])*16):
                c = rows[y//16][x//16]
                n = c & 127
                if c & 128 and behind:
                    n += 1
                    if n == 0x29:
                        n = 0x51
                offset = (y%16)*32+(x%16)*2
                out.extend(old[n][offset:offset+2])
        return hashlib.sha256(out).hexdigest()

    inputs = {a: read_s1(levels / f"ghz{a}.bin") for a in [1, 2, 3]}
    # Merge the two GHZ loop paths into native primary/secondary solidity.
    # Original secondary shapes differ at ten cells; keep only their ID/flips.
    assert len(chunks) == 230
    overrides = []
    for q in range(4):
        primary = bytearray(chunks[0xC0+q])
        alternate = chunks[0xC4+q]
        for cell in range(64):
            a = struct.unpack_from(">H", primary, cell*2)[0]
            b = struct.unpack_from(">H", alternate, cell*2)[0]
            struct.pack_into(">H", primary, cell*2, (a & 0x3FFF) | ((b & 0x3000) << 2))
            if (a & 0xFFF) != (b & 0xFFF):
                overrides.append(((0xC0+q)*128+cell*2, b & 0xFFF))
        chunks[0xC0+q] = bytes(primary)
    del chunks[0xC4:0xC8]
    def remap(n):
        return n-4 if n >= 0xC4 else n
    # Removed definitions are collision-only; they must never be visible.
    for rows in inputs.values():
        for row in rows:
            for value in row:
                assert not any(0xC4 <= n <= 0xC7 for n in quarters[value & 127])
    quarters = [[remap(n) for n in group] for group in quarters]
    (dest / "map128").mkdir(exist_ok=True)
    (dest / "levels/regions").mkdir(exist_ok=True)
    (dest / "collide").mkdir(exist_ok=True)
    (dest / "map128/GHZ.bin").write_bytes(b"".join(chunks).ljust(0x8000, b"\0"))
    (dest / "collide/GHZ secondary blocks.bin").write_bytes(
        b"".join(struct.pack(">HH", *entry) for entry in overrides) + b"\xff\xff\0\0")
    bg = read_s1(levels / "ghzbg.bin")
    report = {"chunk_size": 128, "unique_chunks": len(chunks), "chunk_capacity": 256,
              "original_256_chunks": len(old)-1, "secondary_collision_overrides": len(overrides), "stages": {}}
    for act, fg in inputs.items():
        (dest / f"levels/ghz{act}.bin").write_bytes(layout(split(fg), split(bg), 0x8000))
        (dest / f"levels/regions/ghz{act}.bin").write_bytes(layout(
            split(fg, True), [[0]*len(split(bg)[0]) for _ in split(bg)], 0x9000))
        report["stages"][str(act)] = {
            "fg_width": len(fg[0])*2, "fg_height": len(fg)*2,
            "visual_blocks_sha256": digest(fg, False),
            "alternate_collision_blocks_sha256": digest(fg, True),
            "background_blocks_sha256": digest(bg, False)}
    (dest / "levels/conversion-checks.json").write_text(json.dumps(report, indent=2)+"\n")
    print(f"Converted GHZ: {len(old)-1} old chunks -> {len(chunks)} 128px chunks")


if __name__ == "__main__":
    main()
