"""One-time TTZ importer: python tools/import_ttz.py PATH_TO_CRACKERS.

Normal builds use local editable assets. Reimporting replaces TTZ terrain edits.
No backup files are made. Source/reference files are only read.
"""
from pathlib import Path
import hashlib
import json
import shutil
import struct
import sys

from convert_ghz_chunks import layout

ROOT = Path(__file__).resolve().parents[1]


def enigma(data):
    """Decode the original Enigma word stream with starting art tile zero."""
    width, flags = data[0], data[1]
    increment, literal = struct.unpack_from('>HH', data, 2)
    cursor = 48
    def bits(count):
        nonlocal cursor
        value = 0
        for _ in range(count):
            value = (value << 1) | ((data[cursor//8] >> (7-cursor%8)) & 1)
            cursor += 1
        return value
    def inline():
        value = 0
        for n in range(4,-1,-1):
            if flags & (1 << n):
                value |= bits(1) << (n+11)
        return (value+bits(width)) & 65535
    words = []
    while True:
        if bits(1) == 0:
            mode, count = bits(1), bits(4)+1
            if mode:
                words.extend([literal]*count)
            else:
                words.extend((increment+n) & 65535 for n in range(count))
                increment = (increment+count) & 65535
        else:
            mode, count = bits(2), bits(4)+1
            if mode == 3:
                if count == 16:
                    break
                words.extend(inline() for _ in range(count))
            else:
                first = inline()
                step = (0,1,-1)[mode]
                words.extend((first+step*n) & 65535 for n in range(count))
    return struct.pack('>'+str(len(words))+'H', *words)


def prepare(source):
    """Return merged native blocks/chunks and the two byte-cell planes."""
    blocks, primary, secondary = [bytes(8)], [0], [0]
    block_ids, chunks, chunk_ids, planes = {}, [bytes(128)], {bytes(128):0}, {}
    collision1 = (source/'collide/TTZ Primary.bin').read_bytes()
    collision2 = (source/'collide/TTZ Secondary.bin').read_bytes()
    foreground_tiles = int.from_bytes((source/'Art/Nemesis/Attraction/8x8 - TTZ FG.nem').read_bytes()[:2], 'big') & 32767
    for plane, width in [('FG',16), ('BG',12)]:
        cells = enigma((source/f'levels/TTZ {plane}.eni').read_bytes())
        definitions = enigma((source/f'map128/TTZ {plane}.eni').read_bytes())
        graphics = enigma((source/f'map16/TTZ {plane}.eni').read_bytes())
        mapping = {}
        for old in sorted(set(cells)):
            words = []
            for word in struct.unpack_from('>64H', definitions, old*128):
                block = word & 1023
                key = (plane,block)
                if key not in block_ids:
                    art = struct.unpack_from('>4H', graphics, block*8)
                    if plane == 'BG':
                        art = tuple((v & 0xf800) | ((v & 2047)+foreground_tiles) for v in art)
                    data = struct.pack('>4H', *art)
                    first = collision1[block] if plane == 'FG' else 0
                    second = collision2[block] if plane == 'FG' else 0
                    if data == bytes(8) and first == second == 0:
                        index = 0
                    else:
                        index = len(blocks)
                        blocks.append(data)
                        primary.append(first)
                        secondary.append(second)
                    block_ids[key] = index
                words.append((word & 0xfc00) | block_ids[key])
            chunk = struct.pack('>64H', *words)
            if chunk not in chunk_ids:
                chunk_ids[chunk] = len(chunks)
                chunks.append(chunk)
            mapping[old] = chunk_ids[chunk]
        planes[plane] = [[mapping[n] for n in cells[y:y+width]] for y in range(0,len(cells),width)]
    assert len(blocks)*8 <= 0x1800 and len(chunks) <= 256
    return blocks, chunks, primary, secondary, planes, block_ids


def main():
    source = Path(sys.argv[1]).resolve()
    assert source != ROOT
    blocks, chunks, primary, secondary, planes, mapping = prepare(source)
    outputs = {
        'map16/TTZ.bin': b''.join(blocks),
        'map128/TTZ.bin': b''.join(chunks).ljust(32768,b'\0'),
        'levels/ttz.bin': layout(planes['FG'],planes['BG'],0x8000),
        'levels/regions/ttz.bin': layout([[0]*16 for _ in range(32)],[[0]*12 for _ in range(32)],0x9000),
        'collide/TTZ Primary.bin': bytes(primary).ljust(1024,b'\0'),
        'collide/TTZ Secondary.bin': bytes(secondary).ljust(1024,b'\0'),
        'startpos/ttz.bin': struct.pack('>HH',0xcd,0xe50),
        'palette/Techno Tower Zone.bin': (source/'Palettes/PalPrimaryColours.bin').read_bytes()[32:64]+(source/'Palettes/PalTechnoTowerZone.bin').read_bytes(),
    }
    for name in ['Collision Array (Normal).bin','Collision Array (Rotated).bin']:
        data = (source/'collide'/name).read_bytes()
        assert all(value <= 16 for value in data)
        outputs['collide/TTZ '+name] = bytes(16-value for value in data)
    outputs['collide/TTZ Angle Map.bin'] = (source/'collide/Angle Map.bin').read_bytes()
    from merge_collision import merge, NAMES, to_sonic1_angles
    collision_root = ROOT/'collide'
    shared, remapped, _ = merge(
        [(collision_root/name).read_bytes() for name in NAMES],
        to_sonic1_angles([outputs['collide/TTZ '+name] for name in NAMES]),
        [outputs['collide/TTZ Primary.bin'], outputs['collide/TTZ Secondary.bin']],
        (collision_root/'GHZ.bin').read_bytes())
    for name, data in zip(NAMES, shared):
        outputs['collide/'+name] = data
        del outputs['collide/TTZ '+name]
    outputs['collide/TTZ Primary.bin'], outputs['collide/TTZ Secondary.bin'] = remapped
    raw = (source/'objpos/TTZ.bin').read_bytes()
    placements = []
    for i in range(0,len(raw)-2,8):
        x,y,code,_ = struct.unpack_from('>4H',raw,i)
        kind = code//4
        assert kind in (0,2,5,6,15,21,22,25)
        placements.append((x,struct.pack('>HHBB',x,y,4 if kind<21 else 3,kind)))
    outputs['objpos/ttz.bin'] = b''.join(value for _,value in sorted(placements))+bytes.fromhex('ffff00000000')
    for name,data in outputs.items():
        (ROOT/name).write_bytes(data)
    for plane in ['FG','BG']:
        shutil.copyfile(source/f'Art/Nemesis/Attraction/8x8 - TTZ {plane}.nem', ROOT/f'artnem/TTZ {plane}.bin')
    for name in ['Springs','Spikes Vertical','Spikes Horizontal']:
        shutil.copyfile(source/f'Art/Nemesis/Common/{name}.nem', ROOT/f'artnem/TTZ {name}.bin')
    for file in (source/'Art/Uncompressed/Animated').glob('TTZ*'):
        shutil.copyfile(file,ROOT/'artunc'/file.name)
    report = {'source':'scrackers-disasm-main','blocks':len(blocks),'chunks':len(chunks),
              'foreground':[16,32],'background':[12,32],'objects':len(placements),
              'block_mapping':{f'{plane}:{old}':new for (plane,old),new in mapping.items()},
              'fingerprints':{name:hashlib.sha256(data).hexdigest() for name,data in outputs.items()}}
    (ROOT/'levels/ttz-import.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'TTZ: {len(blocks)} blocks, {len(chunks)} chunks, {len(placements)} objects')


if __name__ == '__main__':
    main()
