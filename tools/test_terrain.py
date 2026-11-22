"""Verify every converted GHZ block against the original conversion fingerprints."""
import hashlib
import json
from pathlib import Path
import struct
import sys
import argparse
import subprocess

from convert_ghz_chunks import to_s1

ROOT = Path(__file__).resolve().parents[1]


def emulate_reader(dll, chunks, secondary):
    """Exercise the assembled sensor adapter on every block, on both planes."""
    import test_sound as emulator
    out = emulator.OUT
    hook = out/'terrain-hook.asm'
    hook.write_text(f''' org ${emulator.hook_base():X}
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 move.b ($FFFFD004).w,-(sp)
 move.b ($FFFFD4A4).w,-(sp)
 lea ($FFFFD000).w,a0
 bset #6,($FFFFD4A4).w
 move.b #$40,($FFFFF5C4).w
 lea ($FF0000).l,a1
 moveq #0,d0
 move.w ($FFFFF5C2).w,d0
 adda.l d0,a1
 lea ($FFFFA000).w,a5
 moveq #63,d7
next:
 bclr #6,4(a0)
 jsr (${emulator.address('ReadCollisionBlock128'):X}).l
 move.w d0,(a5)+
 bset #6,4(a0)
 jsr (${emulator.address('ReadCollisionBlock128'):X}).l
 move.w d0,(a5)+
 lea ($FFFFD4A0).w,a0
 jsr (${emulator.address('ReadCollisionBlock128'):X}).l
 move.w d0,(a5)+
 lea ($FFFFF5C0).w,a0
 jsr (${emulator.address('ReadCollisionBlock128'):X}).l
 move.w d0,(a5)+
 lea ($FFFFD000).w,a0
 addq.l #2,a1
 dbf d7,next
 move.b (sp)+,($FFFFD4A4).w
 move.b (sp)+,($FFFFD004).w
done:
 rts
''')
    result = subprocess.run([str(ROOT/'asm68k.exe'), '/p', '/o', 'ae-',
                             'sound/s3k/generated/terrain-hook.asm,sound/s3k/generated/terrain-hook.bin'],
                            cwd=ROOT, capture_output=True)
    assert result.returncode == 0, result.stdout
    def rom():
        data = bytearray((ROOT/'s1built.bin').read_bytes())
        vblank = emulator.address('VBla_Music')
        data[vblank+2:vblank+6] = struct.pack('>I', emulator.hook_base())
        data.extend((out/'terrain-hook.bin').read_bytes())
        struct.pack_into('>I', data, 0x1a4, len(data)-1)
        struct.pack_into('>H', data, 0x18e, sum(int.from_bytes(data[i:i+2], 'big') for i in range(0x200,len(data),2)) & 65535)
        return bytes(data)
    emulator.test_rom = rom
    core = emulator.Core(dll)
    try:
        core.run(720)
        core.word(0xff84, 0)  # Reader instrumentation uses the partner graphics buffer.
        core.buttons.add(3)
        core.run(2)
        core.buttons.clear()
        core.word(0xfe10, 0x0100)
        core.run(240)
        assert core.byte(0xf600) == 12
        for start in range(0, len(chunks), 128):
            core.word(0xf5c2, start)
            core.byte(0xf5c0, 1)
            core.run(4)
            assert core.byte(0xf5c0) == 0
            for n in range(64):
                offset = start+n*2
                word = struct.unpack_from('>H', chunks, offset)[0]
                back = secondary.get(offset, word & 0xfff) | ((word & 0xc000) >> 2)
                assert core.word(0xa000+n*8) == to_s1(word), hex(offset)
                assert core.word(0xa002+n*8) == to_s1(back), hex(offset)
                assert core.word(0xa004+n*8) == to_s1(back), ('Tails loop plane',hex(offset))
                assert core.word(0xa006+n*8) == to_s1(word), ('32X object primary plane',hex(offset))
        print('Emulated collision adapter: all 16384 blocks passed for both players and 32X objects')
    finally:
        core.dll.retro_unload_game()
        core.dll.retro_deinit()


def plane(data, background=False, base=0x8000):
    fg_w, bg_w, fg_h, bg_h = struct.unpack_from('>4H', data)
    width, height = (bg_w, bg_h) if background else (fg_w, fg_h)
    assert 0 < width <= 200 and 0 < height <= 64
    rows = []
    for y in range(32):
        pointer = struct.unpack_from('>H', data, 8 + y*4 + 2*background)[0]
        if y >= height:
            assert pointer == 0, 'Unused native layout rows must be null'
            continue
        offset = pointer - base
        assert 136 <= offset and offset + width <= len(data)
        rows.append(data[offset:offset+width])
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('dll', nargs='?')
    parser.add_argument('--reader-only', action='store_true', help='Test compiled readers after intentional terrain edits')
    args = parser.parse_args()
    report = json.loads((ROOT/'levels/conversion-checks.json').read_text())
    chunks = (ROOT/'map128/GHZ.bin').read_bytes()
    definitions = (ROOT/'collide/GHZ secondary blocks.bin').read_bytes()
    assert definitions[-4:] == b'\xff\xff\0\0'
    secondary = dict(struct.iter_unpack('>HH', definitions[:-4]))
    assert len(secondary) == report['secondary_collision_overrides']
    assert len(chunks) == 32768
    assert chunks[:128] == bytes(128)
    assert len(set(chunks[i:i+128] for i in range(0, 32768, 128))) == report['unique_chunks']
    if args.reader_only:
        assert args.dll, '--reader-only requires an emulator DLL'
        emulate_reader(args.dll, chunks, secondary)
        return
    for act, expected in report['stages'].items():
        data = (ROOT/f'levels/ghz{act}.bin').read_bytes()
        fg, bg = plane(data), plane(data, True)
        regions = plane((ROOT/f'levels/regions/ghz{act}.bin').read_bytes(), base=0x9000)
        assert len(fg) == expected['fg_height'] and len(fg[0]) == expected['fg_width']
        assert (len(regions), len(regions[0])) == (len(fg), len(fg[0]))
        for rows, behind, key in [(fg, False, 'visual_blocks_sha256'),
                                  (fg, True, 'alternate_collision_blocks_sha256'),
                                  (bg, False, 'background_blocks_sha256')]:
            digest = hashlib.sha256()
            for y in range(len(rows)*8):
                for x in range(len(rows[0])*8):
                    index = rows[y//8][x//8]
                    offset = index*128+(y%8)*16+(x%8)*2
                    native = struct.unpack_from('>H', chunks, offset)[0]
                    if behind:
                        native = secondary.get(offset, native & 0xfff) | ((native & 0xc000) >> 2)
                    digest.update(struct.pack('>H', to_s1(native)))
            assert digest.hexdigest() == expected[key], f'Act {act}: {key}'
        print(f'Act {act}: all visual, background and alternate collision blocks preserved')
    if args.dll:
        emulate_reader(args.dll, chunks, secondary)


if __name__ == '__main__':
    main()
