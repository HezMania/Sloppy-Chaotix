"""One-time import of BBZ time variants; never rewrites daytime or terrain edits.

Normal builds consume the resulting local assets, without the reference project.
Run explicitly to add missing assets; existing files are intentionally retained.
"""
import json, re, struct
from pathlib import Path
from import_botanic_zone import EXTRA

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT.parent / 'chaotix-master'
TIMES = ('Morning', 'Day', 'Evening', 'Night')


def convert(original):
    placements = []
    for x, y, kind, subtype in original:
        if kind == 0x24:
            mask, pattern = subtype >> 8, subtype & 255
            assert mask < 16 and pattern < 32
            obj, sub = 0x0e + (pattern >> 4), (mask << 4) | (pattern & 15)
        elif kind == 0x10c:
            obj, sub = 0x26, {0:10, 1:3, 2:4, 3:5, 4:13, 5:11, 6:12, 8:6}.get(subtype & 255, 6)
        elif kind == 0x164:
            obj, sub = 4, subtype >> 8
        elif kind in (0x54, 0x58, 0x5c, 0x60):
            # Original up/down/right/left spikes reuse the engine's 32X spikes.
            obj, sub = 0x36, 0x10 if kind in (0x5c, 0x60) else 0
            y |= {0x54:0, 0x58:0x8000, 0x5c:0, 0x60:0x4000}[kind]
        elif kind == 0x1c8:
            obj, sub = 0x0d, 0
        elif kind in (0x194, 0x1ac, 0x288):
            obj, sub = {0x194:8, 0x1ac:9, 0x288:10}[kind], 0
        elif kind in (0xb0, 0xb8, 0x118):
            obj, sub = {0xb0:5, 0xb8:6, 0x118:7}[kind], subtype & 255
        elif kind == 0x30:
            obj, sub = 0x7a, 0
        elif kind == 0x210:
            continue  # Original no-op, with no graphics or collision.
        else:
            obj, sub = EXTRA[kind], subtype & 255
        placements.append((x, y, obj | 128, sub))
    assert len(placements) <= 255
    return b''.join(struct.pack('>HHBB', *v) for v in sorted(placements)) + bytes.fromhex('ffff00000000')


def main():
    rom = (REF / 'out/chaotix.32x').read_bytes()
    source = (REF / 'src/main.asm').read_text()
    report = []
    def add(path, data):
        target = ROOT / path
        if not target.exists():
            target.write_bytes(data)
    for level in range(1, 6):
        for time, name in enumerate(TIMES):
            original_name = 'Sunset' if time == 2 else name
            objects = (REF / f'src/stages/botanic_base/Objects ({level}, {original_name}).bin').read_bytes()
            original = list(struct.iter_unpack('>4H', objects[:-2]))
            entry = 0x2b32b0 + level * 8 + time * 2
            palette = entry + struct.unpack_from('>h', rom, entry)[0]
            if time != 1:
                add(f'palette/Botanic Base {level} {name}.bin', rom[palette:palette+128])
                add(f'objpos/bbz{level}-{name.lower()}.bin', convert(original))
            report.append(dict(level=level, time=name, source_time=original_name,
                               source_palette=palette, source_objects=original))
    for suffix, name in (('M','Morning'), ('D','Day'), ('S','Evening'), ('N','Night'),
                         ('45S','Evening 4-5'), ('5M','Morning 5')):
        block = source.split('MarsPal_BotanicBase' + suffix + ':', 1)[1]
        words = []
        for line in block.splitlines():
            match = re.match(r'\s*dc\.w\s+(.+)', line)
            if match:
                words.extend(int(v.strip().replace('$', '0x'), 0) for v in match[1].split(','))
            if len(words) == 32:
                break
        assert len(words) == 32
        add(f'palette/BBZ 32X {name}.bin', struct.pack('>32H', *words))
    add('levels/bbz-times-import.json', (json.dumps(report, indent=2)+'\n').encode())
    print('Imported missing BBZ time palettes/placements; existing edits retained.')


if __name__ == '__main__':
    main()
