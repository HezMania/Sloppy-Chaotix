"""End-area locks require end objects in the current act's placements."""
import struct
import subprocess
import sys
import test_sound as em


def main():
    base = em.hook_base()
    hook = em.OUT/'end-lock-hook.asm'
    hook.write_text(f''' org ${base:X}
 tst.b ($FFFFF5B0).w
 beq.s done
 move.b ($FFFFF5B0).w,d0
 clr.b ($FFFFF5B0).w
 cmpi.b #2,d0
 beq.s boss
 jsr (${em.address('SignpostArtLoad'):X}).l
 bra.s snapshot
boss:
 jsr (${em.address('DLE_GHZ3boss'):X}).l
snapshot:
 move.w ($FFFFF728).w,($FFFFF5B2).w
 move.b ($FFFFF7AA).w,($FFFFF5B4).w
done:
 jsr (${em.address('UpdateMusic'):X}).l
 rts
''')
    args = [str(em.ROOT/'asm68k.exe'), '/p', '/o', 'ae-',
            'sound/s3k/generated/end-lock-hook.asm,sound/s3k/generated/end-lock-hook.bin']
    result = subprocess.run(args, cwd=em.ROOT, capture_output=True)
    assert result.returncode == 0, result.stdout
    shipping = (em.ROOT/'s1built.bin').read_bytes()
    for zone, remove, expected in [(0,False,0),(0x100,False,1),(0x100,True,0),(0x102,False,2),(0x102,True,0)]:
        def rom():
            data = bytearray(shipping)
            if remove:
                table = em.address('ObjPos_Index')
                entry = table + (zone >> 8)*16 + (zone & 255)*4
                offset = table + struct.unpack_from('>h', data, entry)[0]
                while data[offset:offset+2] != b'\xff\xff':
                    if data[offset+4] & 127 in (0x0d,0x3e):
                        data[offset+4] = 0
                    offset += 6
            struct.pack_into('>I', data, em.address('VBla_Music')+2, base)
            data.extend((em.OUT/'end-lock-hook.bin').read_bytes())
            struct.pack_into('>I', data, 0x1a4, len(data)-1)
            struct.pack_into('>H', data, 0x18e, sum(int.from_bytes(data[i:i+2], 'big') for i in range(0x200,len(data),2)) & 65535)
            return bytes(data)
        em.test_rom = rom
        core = em.Core(sys.argv[1])
        try:
            core.run(720)
            core.buttons.add(3)
            core.run(2)
            core.buttons.clear()
            core.word(0xfe10, zone)
            core.run(480)
            assert core.byte(0xf5a4) == expected, (zone, remove, core.byte(0xf5a4))
            core.word(0xfe08, 0)
            core.word(0xf728, 0)
            core.byte(0xfe1e, 1)  # time counter enabled
            core.word(0xf700, 0x2960 if zone == 0x102 else core.word(0xf72a)-0x100)
            core.byte(0xf5b0, 2 if zone == 0x102 else 1)
            core.run(1)
            assert core.byte(0xf5b0) == 0
            if zone == 0x102:
                assert bool(core.byte(0xf5b4)) == bool(expected), (zone, remove, core.byte(0xf5b4))
            else:
                assert bool(core.word(0xf5b2)) == bool(expected), (zone, remove, core.word(0xf5b2))
            print(f'Zone {zone:04X}, end objects {"removed" if remove else "original"}: PASS')
        finally:
            core.dll.retro_unload_game()
            core.dll.retro_deinit()


if __name__ == '__main__':
    main()
