"""Import Botanic Base 1's daytime terrain and placements from local Chaotix."""
from collections import Counter
from pathlib import Path
import json
import struct
import sys

from build_32x_sonic import nemesis
from convert_ghz_chunks import layout
from import_ttz import enigma
from merge_collision import merge, NAMES, to_sonic1_angles

ROOT = Path(__file__).resolve().parents[1]


def nemesis_encode(raw):
    """Use literal codes for frequent colors and inline codes for longer runs."""
    pixels = [n for b in raw for n in (b >> 4, b & 15)]
    colors = [color for color, _ in Counter(pixels).most_common()]
    colors += [color for color in range(16) if color not in colors]
    codes = {color: code for code, color in enumerate(colors[:15])}
    result = bytearray(struct.pack('>H', len(raw)//32))
    for color, code in codes.items():
        result.extend((0x80 | color, 4, code))
    result.append(255)
    bits = []
    cursor = 0
    while cursor < len(pixels):
        color = pixels[cursor]
        count = 1
        while count < 8 and cursor+count < len(pixels) and pixels[cursor+count] == color:
            count += 1
        if count >= 4 or color not in codes:
            bits.append(f'111111{count-1:03b}{color:04b}')
        else:
            bits.append(f'{codes[color]:04b}'*count)
        cursor += count
    stream = ''.join(bits)
    stream += '0'*(-len(stream) % 16)
    result.extend(int(stream[i:i+8], 2) for i in range(0, len(stream), 8))
    assert nemesis(result) == raw
    return result


def main():
    reference = Path(sys.argv[1]).resolve()
    source = reference/'src/stages/botanic_base'
    rom = (reference/'out/chaotix.32x').read_bytes()
    terrain = bytearray()
    blocks, chunks = [bytes(8)], [bytes(128)]
    block_ids, chunk_ids = {}, {bytes(128): 0}
    primary, secondary = [0], [0]
    source_collision = (source/'Collision (1, 2).bin').read_bytes()
    planes = {}
    for plane, width in (('FG', 64), ('BG', 4)):
        art = b''.join(nemesis((source/f'{plane} Art {name}.bin').read_bytes())
                       for name in ('Primary', 'Secondary (1, 2)'))
        tile_offset = len(terrain)//32
        terrain.extend(art)
        definitions = b''.join(enigma((source/f'{plane} Blocks {name}.bin').read_bytes())
                               for name in ('Primary', 'Secondary (1, 2)'))
        chunk_data = b''.join(enigma((source/f'{plane} Chunks {name}.bin').read_bytes())
                             for name in ('Primary', 'Secondary (1)' if plane == 'FG' else 'Secondary (1, 2)'))
        cells = enigma((source/('FG Layout (1).bin' if plane == 'FG' else 'BG Layout (1, 2).bin')).read_bytes())
        converted = {}
        for old_chunk in sorted(set(cells)):
            words = []
            for (word,) in struct.iter_unpack('>H', chunk_data[old_chunk*128:(old_chunk+1)*128]):
                old_block = word & 1023
                art_words = [((value & 0xf800) | ((value & 2047)+tile_offset))
                             for (value,) in struct.iter_unpack('>H', definitions[old_block*8:(old_block+1)*8])]
                first = source_collision[old_block] if plane == 'FG' else 0
                second = source_collision[1024+old_block] if plane == 'FG' else 0
                key = (struct.pack('>4H', *art_words), first, second)
                if key not in block_ids:
                    block_ids[key] = len(blocks)
                    blocks.append(key[0])
                    primary.append(first)
                    secondary.append(second)
                flags = (word & 0x0c00) | ((word & 0xc000) >> 2) | ((word & 0x3000) << 2)
                words.append(flags | block_ids[key])
            chunk = struct.pack('>64H', *words)
            if chunk not in chunk_ids:
                chunk_ids[chunk] = len(chunks)
                chunks.append(chunk)
            converted[old_chunk] = chunk_ids[chunk]
        planes[plane] = [[converted[cell] for cell in cells[y:y+width]] for y in range(0, len(cells), width)]
    # S1's signpost keeps simulating while it spins. Extend the exit ground
    # beyond the fixed camera's right edge so its run-off cannot become a pit.
    # Column 34 starts at $1100, outside the source camera's visible area.
    for row in planes['FG']:
        row[34] = row[33]
    assert len(blocks)*8 <= 0x1800 and len(chunks) <= 256
    used_tiles = sorted({word & 2047 for block in blocks for (word,) in struct.iter_unpack('>H', block)})
    tile_ids = {old: new for new, old in enumerate(used_tiles)}
    terrain = b''.join(terrain[old*32:(old+1)*32] for old in used_tiles)
    blocks = [struct.pack('>4H', *((word & 0xf800) | tile_ids[word & 2047]
                                  for (word,) in struct.iter_unpack('>H', block))) for block in blocks]
    assert len(terrain) <= 0x8000, 'Terrain overlaps the shared enemy art'
    shapes = [bytes(16-value for value in rom[0x22d000:0x22e000]),
              bytes(16-value for value in rom[0x22c000:0x22d000]), rom[0x22e000:0x22e100]]
    shapes = to_sonic1_angles(shapes)
    reserved = b''.join((ROOT/'collide'/name).read_bytes()
                        for name in ('GHZ.bin', 'TTZ Primary.bin', 'TTZ Secondary.bin'))
    shared, indices, remap = merge([(ROOT/'collide'/name).read_bytes() for name in NAMES],
                                   shapes, [bytes(primary), bytes(secondary)], reserved)
    outputs = {
        'artnem/BBZ Terrain.bin': nemesis_encode(terrain),
        'artunc/BBZ Terrain.bin': terrain,
        'map16/BBZ.bin': b''.join(blocks),
        'map128/BBZ.bin': b''.join(chunks).ljust(32768, b'\0'),
        'levels/bbz1.bin': layout(planes['FG'], planes['BG'], 0x8000),
        'levels/regions/bbz1.bin': layout([[0]*64 for _ in planes['FG']],
                                        [[0]*4 for _ in planes['BG']], 0x9000),
        'collide/BBZ Primary.bin': indices[0].ljust(1024, b'\0'),
        'collide/BBZ Secondary.bin': indices[1].ljust(1024, b'\0'),
        'palette/Botanic Base Day.bin': rom[0x2b34f0:0x2b3570],
        'startpos/bbz1.bin': struct.pack('>HH', 0x108, 0x670),
    }
    for name, data in zip(NAMES, shared):
        outputs['collide/'+name] = data

    from build_bbz_objects import build as build_object_art
    segments,mappings,constants,editor,art_report,dynamic,upload = build_object_art()
    for number,(destination,art) in enumerate(segments):
        outputs[f'artnem/BBZ Objects {number}.bin'] = nemesis_encode(art)
    outputs['artunc/BBZ Object Dynamic.bin'] = dynamic
    outputs['artunc/BBZ Object Mappings.bin'] = mappings
    outputs['_inc/BBZ Art Frames.asm'] = constants.encode()
    outputs['_inc/BBZ Object DMA.asm'] = upload.encode()
    outputs['_maps/BBZ Objects.asm'] = (editor+'        even\n').encode()
    outputs['artunc/BBZ Chaotix/native-art-report.json'] = (json.dumps(art_report,indent=2)+'\n').encode()

    placements = []
    original = list(struct.iter_unpack('>4H', (source/'Objects (1, Day).bin').read_bytes()[:-2]))
    # Common Sonic 1 objects retain their existing execution and respawn logic.
    for x, y, kind, subtype in original:
        if kind == 0x24:
            mask, pattern = subtype >> 8, subtype & 255
            offsets = [(0, 0)]+[struct.unpack_from('>hh', rom, 0x121a4+pattern*16+n*4)
                               for n in range(3)]
            for n, (dx, dy) in enumerate(offsets):
                if mask & (1 << n):
                    placements.append((x+dx, y+dy, 0x25, 0))
        elif kind == 0x10c:
            # Preserve shared effects. Chaotix-only combine/partner/size items
            # use the adapted effects implemented by BBZ_MonitorEffect.
            item = {0: 10, 1: 3, 2: 4, 3: 5, 4: 13, 5: 11, 6: 12, 8: 6}.get(subtype & 255, 6)
            placements.append((x, y, 0x26, item))
        elif kind == 0x164:
            placements.append((x, y, 4, subtype >> 8))
        elif kind == 0x54:
            placements.append((x, y, 0x36, 0))
        elif kind == 0x1c8:
            placements.append((x, y, 0x0d, 0))
        elif kind in (0x194, 0x1ac, 0x288):
            placements.append((x, y, {0x194: 8, 0x1ac: 9, 0x288: 10}[kind], 0))
        elif kind in (0xb0, 0xb8, 0x118):
            placements.append((x, y, {0xb0: 5, 0xb8: 6, 0x118: 7}[kind], subtype & 255))
        elif kind == 0x30:
            # Bonus entrance: unconditional Sonic 1 giant ring, awarding 50 rings.
            placements.append((x, y, 0x7a, 0))
        else:
            raise ValueError(f'Unmapped Chaotix object {kind:04X}')
    assert len(placements) <= 255
    outputs['objpos/bbz1.bin'] = b''.join(struct.pack('>HHBB', obj[0],obj[1],obj[2]|0x80,obj[3])
                                         for obj in sorted(placements))+bytes.fromhex('ffff00000000')
    for name, data in outputs.items():
        (ROOT/name).write_bytes(data)
    report = dict(source='chaotix-master', stage='Botanic Base Level 1, Day',
                  blocks=len(blocks), chunks=len(chunks), terrain_tiles=len(terrain)//32,
                  placements=len(placements), source_object_counts=dict(Counter(f'{row[2]:04X}' for row in original)),
                  collision_remap=remap)
    (ROOT/'levels/bbz1-import.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
