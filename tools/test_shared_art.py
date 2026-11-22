"""Compare shared gameplay VRAM with decoded source art after level startup."""
import struct
import subprocess
import sys

import test_sound as emulator


def test_rom():
    out, root = emulator.OUT, emulator.ROOT
    (out/'shared-art-hook.asm').write_text(f''' org ${emulator.hook_base():X}
 tst.b ($FFFFF5E0).w
 beq.s done
 clr.b ($FFFFF5E0).w
 movea.l ($FFFFF5E2).w,a0
 lea ($FFFFA000).w,a4
 jsr (${emulator.address('NemDecToRAM'):X}).l
 move.l ($FFFFF5EA).w,($C00004).l
 lea ($FFFFA400).w,a1
 moveq #127,d7
copy:
 move.w ($C00000).l,(a1)+
 dbf d7,copy
done:
 jsr (${emulator.address('UpdateMusic'):X}).l
 rts
''')
    result = subprocess.run([str(root/'asm68k.exe'), '/p', '/o', 'ae-',
                             'sound/s3k/generated/shared-art-hook.asm,sound/s3k/generated/shared-art-hook.bin'],
                            cwd=root, capture_output=True)
    assert result.returncode == 0, result.stdout
    data = bytearray((root/'s1built.bin').read_bytes())
    struct.pack_into('>I', data, emulator.address('VBla_Music')+2, emulator.hook_base())
    data.extend((out/'shared-art-hook.bin').read_bytes())
    struct.pack_into('>I', data, 0x1a4, len(data)-1)
    struct.pack_into('>H', data, 0x18e, sum(int.from_bytes(data[i:i+2], 'big') for i in range(0x200,len(data),2)) & 65535)
    return bytes(data)


def main():
    emulator.test_rom = test_rom
    core = emulator.Core(sys.argv[1])
    try:
        core.run(720)
        core.word(0xff84, 0)  # Primary-player fixture.
        core.buttons.add(3)
        core.run(2)
        core.buttons.clear()
        core.run(480)
        for act, zone in enumerate((0, 0x100, 0x101, 0x102)):
            if act:
                core.word(0xfe10, zone)
                core.word(0xfe02, 1)
                core.run(480)
            assert core.byte(0xf600) == 12 and core.word(0xfe10) == zone
            for name, vram in [('Nem_Hud',0xd940), ('Nem_Lives',0xfa80), ('Nem_Ring',0xf640),
                               ('Nem_Lamp',0xf400), ('Nem_Points',0xf2e0)]:
                source = emulator.address(name)
                core.word(0xf5e2, source >> 16)
                core.word(0xf5e4, source)
                command = ((vram & 0x3fff) << 16) | (vram >> 14)
                core.word(0xf5ea, command >> 16)
                core.word(0xf5ec, command)
                core.byte(0xf5e0, 1)
                core.run(2)
                assert core.byte(0xf5e0) == 0
                expected = bytes(core.byte(0xa000+i) for i in range(256))
                actual = bytes(core.byte(0xa400+i) for i in range(256))
                assert any(expected) and actual == expected, (act+1, name)
            core.save_frame(f'test-shared-art-act-{act+1}.png')
            print(f'Zone/act {zone:04X}: HUD, lives, rings, checkpoint and points art match source graphics')
    finally:
        core.dll.retro_unload_game()
        core.dll.retro_deinit()


if __name__ == '__main__':
    main()
