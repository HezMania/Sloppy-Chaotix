"""Native object integration checks. Usage: test_objects.py LIBRETRO_DLL."""
import json
import struct
import sys
import subprocess

import test_sound as emulator
from test_sound import Core, OUT, address

SIZE, BASE, END = 0x4a, 0xd000, 0xf500


def instrument_allocator():
    original = emulator.test_rom
    def rom():
        data = bytearray(original())
        hook = OUT/'objects-hook.asm'
        hook.write_text(f''' org ${emulator.hook_base()+0x1000:X}
 moveq #0,d0
 move.b ($FFFFF5D0).w,d0
 beq.s done
 clr.b ($FFFFF5D0).w
 movea.w ($FFFFF5D2).w,a0
 cmpi.b #1,d0
 bne.s next
 jsr (${address('FindFreeObj'):X}).l
 bra.s result
next:
 cmpi.b #2,d0
 bne.s native
 jsr (${address('FindNextFreeObj'):X}).l
 bra.s result
native:
 jsr (${address('Create_New_Sprite3'):X}).l
result:
 seq d1
 move.b d1,($FFFFF5D8).w
 move.w a1,($FFFFF5D4).w
done:
 jmp (${emulator.hook_base():X}).l
''')
        run = subprocess.run([str(emulator.ROOT/'asm68k.exe'), '/p', '/o', 'ae-',
                              'sound/s3k/generated/objects-hook.asm,sound/s3k/generated/objects-hook.bin'],
                             cwd=emulator.ROOT, capture_output=True)
        assert run.returncode == 0, run.stdout
        data.extend(bytes((emulator.hook_base()+0x1000)-len(data)))
        data.extend((OUT/'objects-hook.bin').read_bytes())
        start = address('VBla_Music')
        struct.pack_into('>I', data, start+2, (emulator.hook_base()+0x1000))
        struct.pack_into('>I', data, 0x1a4, len(data)-1)
        struct.pack_into('>H', data, 0x18e, sum(int.from_bytes(data[i:i+2], 'big') for i in range(0x200,len(data),2)) & 65535)
        return bytes(data)
    emulator.test_rom = rom


def long(core, offset, value=None):
    if value is None:
        return core.word(offset)*65536+core.word(offset+2)
    core.word(offset, value >> 16)
    core.word(offset+2, value)


def clear_dynamic(core):
    for offset in range(BASE+32*SIZE, END):
        core.byte(offset, 0)


def spawn(core, name, subtype=0, slot=32, x=160, y=944):
    offset = BASE+slot*SIZE
    for byte in range(SIZE):
        core.byte(offset+byte, 0)
    long(core, offset, address(name))
    core.word(offset+0x10, x)
    core.word(offset+0x14, y)
    core.byte(offset+0x2c, subtype)
    return offset


def count(core, name):
    pointer = address(name)
    return sum(long(core, offset) == pointer for offset in range(BASE, END, SIZE))


def main():
    instrument_allocator()
    core = Core(sys.argv[1])
    results = {}
    try:
        core.run(720)
        core.save_frame('test-object-title.png')
        core.word(0xff84, 0)  # Primary-player fixture.
        core.buttons.add(3)
        core.run(2)
        core.buttons.clear()
        core.word(0xfe10, 0x0100)
        core.run(480)
        assert long(core, BASE) == address('SonicPlayer')
        assert core.byte(BASE+5) == 2
        assert core.word(BASE+8) == 2*0x80
        assert core.byte(BASE+4) & 0x80, 'Player sprite was not drawn'
        assert count(core, 'HUD') == 1
        assert core.word(BASE+0x10) == 80
        core.buttons.add(7)
        core.run(180)
        core.buttons.clear()
        assert core.word(BASE+0x10) > 400, 'Player did not move'
        core.save_frame('test-object-walk.png')
        results['native_player_hud_and_movement'] = True

        # Hold the player in placement mode so isolated object setup is stable.
        core.buttons.add(0)  # Genesis B
        core.run(2)
        core.buttons.clear()
        core.run(2)
        assert core.word(0xfe08) != 0, 'Debug mode did not activate'
        before = count(core, 'Rings')
        core.buttons.add(8)  # Genesis C
        core.run(2)
        core.buttons.clear()
        core.run(2)
        assert count(core, 'Rings') > before, 'Debug placement did not resolve the numeric ID to a native pointer'
        results['debug_placement'] = True
        # Objects are placed at the current camera/player position.
        x, y = core.word(BASE+0x10), core.word(BASE+0x14)
        for name, subtype, minimum in [('Bridge', 8, 7), ('SwingingPlatform', 4, 4),
                                        ('Helix', 4, 3), ('BossGreenHill', 0, 3)]:
            clear_dynamic(core)
            parent = spawn(core, name, subtype, x=x+32, y=y)
            core.run(3)
            assert count(core, name) >= minimum, (name, count(core, name))
            assert core.byte(parent+5) != 0, (name, 'not initialized')
            assert core.word(parent+8) % 0x80 == 0
            if name in ('Bridge', 'SwingingPlatform', 'Helix'):
                children = core.byte(parent+0x2c) - (name == 'Helix')
                assert 1 <= children <= 16, (name, children)
                for n in range(children):
                    index = core.byte(parent+0x2d+n)
                    assert index < 128
                    assert long(core, BASE+index*SIZE) == address(name), (name, n, index)
            results[name+'_children'] = True

        clear_dynamic(core)
        capsule = spawn(core, 'Prison', 2, x=x+32, y=y)
        core.run(2)
        assert core.byte(capsule+0x28) == 6, 'Capsule subtype initialization failed'
        results['capsule_subtype_and_priority'] = True

        # Native code pointer change switches the object immediately.
        clear_dynamic(core)
        monitor = spawn(core, 'Monitor', 0, x=x+32, y=y)
        core.run(2)
        assert core.byte(monitor+5) == 2
        assert core.word(monitor+8) == 3*0x80
        long(core, monitor, address('ExplosionItem'))
        core.byte(monitor+5, 0)
        core.run(2)
        assert long(core, monitor) == address('ExplosionItem')
        results['pointer_replacement'] = True
        # Deletion must clear exactly one $4A slot, including its final word.
        clear_dynamic(core)
        slot = spawn(core, 'NullObject', slot=126, x=x, y=y)
        core.word(slot+0x48, 0x1234)
        guard = spawn(core, 'Monitor', slot=127, x=x+32, y=y)
        core.run(2)
        assert all(core.byte(slot+n) == 0 for n in range(SIZE))
        assert long(core, guard) == address('Monitor')
        assert core.byte(guard+5) == 2
        results['exact_slot_delete_and_last_slot'] = True
        # Exhaustion, final-slot allocation and both "after current" conventions.
        for offset in range(BASE+32*SIZE, END, SIZE):
            long(core, offset, address('Obj10'))
        def allocate(command, current=BASE, expected=None):
            core.word(0xf5d2, current)
            core.byte(0xf5d0, command)
            core.run(2)
            assert core.byte(0xf5d0) == 0
            assert bool(core.byte(0xf5d8)) == (expected is not None)
            if expected is not None:
                assert core.word(0xf5d4) == expected
        allocate(1)
        allocate(2, END-SIZE)
        allocate(3, END-SIZE)
        long(core, END-SIZE, 0)
        allocate(1, expected=END-SIZE)
        allocate(2, END-SIZE, expected=END-SIZE)
        allocate(3, END-2*SIZE, expected=END-SIZE)
        allocate(3, END-SIZE)
        results['allocator_exhaustion_and_boundary_semantics'] = True
        for act in (1, 2):
            core.word(0xfe10, 0x100+act)
            core.byte(0xfe30, 0)  # no saved lamppost
            core.word(0xfe02, 1)
            core.run(480)
            assert core.byte(0xf600) == 12 and core.word(0xfe10) == 0x100+act
            assert long(core, BASE) == address('SonicPlayer')
            assert core.byte(BASE+5) == 2
            for offset in range(BASE, END, SIZE):
                pointer = long(core, offset)
                assert pointer == 0 or (pointer % 2 == 0 and pointer < 0x40000), (act, hex(offset), hex(pointer))
        results['all_three_acts_and_pool_reset'] = True
        # Enter the real act-three boss trigger through the level event handler.
        core.word(0xfe08, 2)
        core.word(BASE+0x10, 0x2a00)
        core.word(BASE+0x14, 0x280)
        core.word(0xf700, 0x2960)
        core.word(0xf704, 0x180)
        core.run(90)
        assert count(core, 'BossGreenHill') >= 3, ('Act-three event', count(core, 'BossGreenHill'), core.word(BASE+0x10), core.word(0xf700), core.byte(0xf742), core.word(0xfe08))
        results['act_three_boss_event'] = True
        (OUT/'test-objects-report.json').write_text(json.dumps(results, indent=2)+'\n')
        print(json.dumps(results))
    finally:
        core.dll.retro_unload_game()
        core.dll.retro_deinit()


if __name__ == '__main__':
    main()
