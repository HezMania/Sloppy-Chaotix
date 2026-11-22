"""Destroyed source enemies stay gone locally and respawn after leaving the area."""
import json, os, struct, sys, traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address

ROOT = Path(__file__).resolve().parents[1]


def scenario(region):
    emulator.test_rom = lambda: (ROOT / 'sonic-engine.32x').read_bytes()
    c = emulator.Core(ROOT / 'tools/32x/picodrive_libretro.dll', region=region)
    c.run(720); c.buttons.add(3); c.run(2); c.buttons.clear(); c.run(480)
    idle, explosion = address('TTZ_Return'), address('ExplosionItem')
    state_base = address('v_objstate') & 65535
    def long(a, v=None):
        if v is None: return c.word(a) << 16 | c.word(a + 2)
        c.word(a, v >> 16); c.word(a + 2, v)
    def camera(x, y):
        c.word(0xF700, x); c.word(0xF704, y)
    def find(identity, handler):
        return [a for a in range(0xD000 + 32*0x4A, 0xF500, 0x4A)
                if c.byte(a + 0x47) == identity and long(a) == handler]
    cases = []
    # All five levels, including a flower, boxing robot and bee placement.
    for level, kind, handler in ((1, 9, 'BBZFlower'), (2, 10, 'BBZPunchBot'),
                                 (3, 9, 'BBZFlower'), (4, 0x30, 'BBZZ_Bee'),
                                 (5, 8, 'BBZSpikeBall')):
        c.word(0xFF84, 0); c.word(0xFE10, 0x200 + level - 1); c.word(0xFE02, 1); c.run(480)
        c.byte(0xF744, 1); long(0xD000, idle)
        placements = list(struct.iter_unpack('>HHBB', (ROOT / f'objpos/bbz{level}.bin').read_bytes()))
        index, (x, y, obj, subtype) = next((i, v) for i, v in enumerate(placements) if v[2] & 127 == kind)
        identity = index + 1; y &= 4095
        cx, cy = max(0, x - 160), max(0, y - 96)
        c.word(0xD010, x); c.word(0xD014, y - 96)
        camera(cx, cy); c.run(12)
        enemies = find(identity, address(handler))
        assert len(enemies) == 1, (level, handler, enemies)
        enemy = enemies[0]
        assert c.byte(state_base + 2 + identity) & 128
        # Execute the actual defeat path from the player's callback, once.
        code = struct.pack('>HIHHHIH', 0x20BC, idle, 0x43F8, enemy, 0x4EB9, address('React_Enemy'), 0x4E75)
        for i, value in enumerate(code): c.byte(0xF5C0 + i, value)
        c.byte(0xFE2D, 1); c.byte(0xD020, 2)
        long(0xD000, 0xFFF5C0); c.run(3)
        assert long(enemy) == explosion, (level, 'Defeat did not create explosion', hex(long(enemy)))
        c.run(90)
        assert not find(identity, address(handler)), (level, 'Enemy returned before rescan')
        for dx, dy in ((0, 0), (32, 0), (0, 32), (-32, 0), (0, -32)):
            camera(max(0, cx + dx), max(0, cy + dy))
            c.word(0xF76E, 0xFFFF); c.run(8)
            assert not find(identity, address(handler)), (level, 'Destroyed enemy resurrected locally', dx, dy)
            assert c.byte(state_base + 2 + identity) & 128
        camera(cx + 1024, cy); c.run(12)
        assert not c.byte(state_base + 2 + identity) & 128, 'Outside-area flag was not reset'
        camera(cx, cy); c.run(12)
        assert len(find(identity, address(handler))) == 1, (level, 'Enemy did not return after leaving area')
        cases.append(dict(level=level, enemy=handler, local_rescans=5))
    result = dict(cases=cases, actual_defeat_path=True, no_immediate_respawn=True, return_after_leaving=True)
    (ROOT / f'32x/generated/test-bbz-respawn-{region}.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    try:
        print('REPORT ' + json.dumps(scenario(sys.argv[1] if len(sys.argv) > 1 else 'auto')), flush=True); os._exit(0)
    except BaseException: traceback.print_exc(); sys.stderr.flush(); os._exit(1)
