"""Live lift boarding, standing, passenger ownership and busy NTSC/PAL rides."""
import ctypes as C
import json
import os
import re
import struct
import sys
import traceback
from pathlib import Path

import test_sound as emulator
from test_32x_sonic import address

ROOT = Path(__file__).resolve().parents[1]
P1, P2, LIFT = 0xD000, 0xD000 + 16 * 0x4A, 0xD000 + 60 * 0x4A
X, Y = 0x900, 0x500


def scenario(region):
    emulator.test_rom = lambda: (ROOT / 'sonic-engine.32x').read_bytes()
    core = emulator.Core(ROOT / 'tools/32x/picodrive_libretro.dll', region=region)
    core.run(720)
    core.buttons.add(3)
    core.run(2)
    core.buttons.clear()
    core.run(480)

    def long(a, v):
        core.word(a, v >> 16)
        core.word(a + 2, v)

    def blank(a):
        for i in range(0x4A):
            core.byte(a + i, 0)

    def object_at(a, label, x, y, subtype=0):
        blank(a)
        long(a, address(label))
        core.word(a + 16, x)
        core.word(a + 20, y)
        core.byte(a + 0x2C, subtype)

    def camera(y):
        core.word(0xF700, X - 160)
        core.word(0xF704, y - 128)
        core.word(0xF76E, (X - 160) & 0xFF80)
        core.word(0xF5B4, (y - 128) & 0xFF80)

    def fixture(mode=0, subtype=0):
        core.buttons.clear()
        core.buttons2.clear()
        core.word(0xFF84, mode)
        core.word(0xFE10, 0x201)
        core.word(0xFE02, 1)
        core.run(480)
        core.byte(0xF744, 1)
        camera(Y)
        for slot in range(32, 128):
            blank(0xD000 + slot * 0x4A)
        # Empty only this live fixture's terrain, leaving shipping assets intact.
        # Real player movement and the real object's collision remain enabled.
        for row in range(core.word(0x8004)):
            ptr = core.word(0x8008 + row * 4)
            for col in range(core.word(0x8000)):
                core.byte(ptr + col, 0)
        for p in (P1, P2):
            core.word(p + 16, X + 120)
            core.word(p + 20, Y - 60)
            core.word(p + 0x18, 0)
            core.word(p + 0x1A, 0)
            core.word(p + 0x1C, 0)
            core.byte(p + 0x2A, 2)
            core.byte(p + 0x33, 0)
            core.word(p + 0x34, 0)
        if mode & 1:
            long(P2, address('TTZ_Return'))  # independent stationary passenger
        object_at(LIFT, 'BBZZ_TransportLift', X, Y, subtype)
        core.run(3)

    def standing_y(p, lift_y=Y):
        return lift_y - 10 - core.byte(p + 0x1E)

    def settle(p=P1, x=X):
        core.word(p + 16, x)
        core.word(p + 20, standing_y(p) - 24)
        core.word(p + 0x1A, 0x200)
        core.byte(p + 0x2A, 2)

    def run_to_board():
        for _ in range(45):
            core.run(1)
            if core.byte(LIFT + 0x34):
                return
        raise AssertionError(('Did not board from above', region, core.word(P1 + 20), core.byte(P1 + 0x2A)))

    def observe_floor():
        # Sample after the lift's callback, within the same 68000 update.
        # retro_run can stop between moving the lift and positioning its riders.
        observer = 0xD000 + 127 * 0x4A
        code = struct.pack('>17H',
            0x3038, P1 + 20,     # move.w (player Y).w,d0
            0x7200,             # moveq #0,d1
            0x1238, P1 + 0x1E,  # move.b (height).w,d1
            0xD041,             # add.w d1,d0
            0x0640, 10,         # addi.w #10,d0
            0x9078, LIFT + 20,   # sub.w (lift Y).w,d0
            0x8168, 0x30,       # or.w d0,$30(a0): latch any disagreement
            0x5268, 0x32,       # addq.w #1,$32(a0)
            0x4E71, 0x4E71, 0x4E75)
        for offset, value in enumerate(code):
            core.byte(0xF5C0 + offset, value)
        blank(observer)
        long(observer, 0xFFF5C0)
        return observer

    # Tails lands and waits under real gravity while Sonic is still outside.
    fixture(1)
    long(P1, address('TTZ_Return'))
    long(P2, address('TailsFollower'))
    core.buttons2.add(5)  # manual Down holds the partner still, without a lock
    settle(P2)
    core.run(20)
    assert core.word(P2 + 20) == standing_y(P2) and core.byte(P2 + 0x2A) & 8
    for _ in range(30):
        core.run(1)
        assert core.word(P2 + 20) == standing_y(P2)
        assert core.byte(LIFT + 0x34) == 0 and core.byte(P2 + 0x2A) & 8
        assert not core.word(0xF568) and not core.word(0xF56A)
    long(P1, address('SonicPlayer'))
    settle()
    run_to_board()
    assert core.word(0xF56A) == LIFT, 'The waiting partner was not included'

    # Landing is enough in each selection, including a missing/occupied partner.
    boarded = []
    for mode, partner in ((0, 'absent'), (2, 'absent'), (1, 'distant'), (1, 'nearby'), (1, 'occupied'),
                          (3, 'distant'), (3, 'nearby'), (3, 'occupied')):
        fixture(mode)
        settle()
        if partner == 'nearby':
            core.word(P2 + 16, X - 24)
            core.word(P2 + 20, standing_y(P2) + 2)
            core.word(P2 + 0x1A, 0x100)
        if partner == 'occupied':
            core.word(0xF56A, 0xD094)
        other_position = (core.word(P2 + 16), core.word(P2 + 20))
        run_to_board()
        assert core.word(0xF568) == LIFT
        expected = LIFT if partner == 'nearby' else 0xD094 if partner == 'occupied' else 0
        assert core.word(0xF56A) == expected, (mode, partner, 'wrong passenger')
        observer = observe_floor()
        for tick in range(400):
            camera(core.word(LIFT + 20))
            core.run(1)
            assert not core.word(observer + 0x30), (mode, partner, tick, 'Rider left the floor')
            if core.byte(LIFT + 0x34) == 5:
                break
        else:
            raise AssertionError('Incomplete lift journey')
        assert core.word(LIFT + 20) == Y + 704
        assert core.word(observer + 0x32) >= 350, 'Floor observer did not execute throughout the ride'
        blank(observer)
        assert core.word(0xF568) == 0
        assert core.word(0xF56A) == (0xD094 if partner == 'occupied' else 0)
        if mode & 1 and partner != 'nearby':
            assert (core.word(P2 + 16), core.word(P2 + 20)) == other_position, 'Moved a non-passenger'
        core.run(20)
        assert core.word(P1 + 20) == standing_y(P1, Y + 704), 'Lost arrival floor'
        core.buttons.add(8)  # A: jump off after release
        core.run(2)
        core.buttons.clear()
        assert core.byte(P1 + 0x2A) & 2 and core.word(P1 + 0x1A) & 0x8000, 'Controls did not return'
        boarded.append((mode, partner))

    # Walking in from the side catches the base; touching the underside does not.
    fixture()
    core.word(P1 + 16, X + 68)
    core.word(P1 + 20, standing_y(P1))
    core.word(P1 + 0x18, 0xFC00)
    core.word(P1 + 0x1C, 0xFC00)
    core.byte(P1 + 0x2A, 0)
    core.buttons.add(6)
    run_to_board()
    core.buttons.clear()
    fixture()
    core.word(P1 + 16, X)
    core.word(P1 + 20, Y + 40)
    core.word(P1 + 0x1A, 0xFC00)
    core.run(12)
    assert not core.byte(LIFT + 0x34) and not core.word(0xF568), 'Captured from underneath'

    # A partner cannot depart without the controlled character and strand them.
    fixture(1)
    core.word(P2 + 16, X)
    core.word(P2 + 20, standing_y(P2) + 2)
    core.word(P2 + 0x1A, 0x100)
    core.run(10)
    assert core.byte(P2 + 0x2A) & 8 and core.word(P2 + 20) == standing_y(P2)
    assert not core.byte(LIFT + 0x34) and not core.word(0xF56A)

    # All thirteen original route durations/directions work with one rider.
    routes = ((88, 8), (72, 8), (71, -8), (88, 8), (72, 8), (72, 8),
              (56, 8), (88, 8), (88, 8), (72, 8), (88, 8), (71, -8), (72, -8))
    for subtype, (duration, speed) in enumerate(routes):
        fixture(0, subtype)
        settle()
        run_to_board()
        travel = 0
        for _ in range(400):
            camera(core.word(LIFT + 20))
            old_y = core.word(LIFT + 20)
            core.run(1)
            new_y = core.word(LIFT + 20)
            if new_y != old_y:
                assert new_y - old_y == speed, (subtype, old_y, new_y)
                travel += 1
            if core.byte(LIFT + 0x34) == 5:
                break
        assert travel == duration and core.word(LIFT + 20) == Y + duration * speed, subtype
        assert core.byte(LIFT + 0x34) == 5 and not core.word(0xF568), subtype

    # Busy ride: real players, shield, original enemy and explosion output.
    fixture(1)
    long(P2, address('TailsFollower'))
    for p, dx in ((P1, 16), (P2, -16)):
        core.word(p + 16, X + dx)
        core.word(p + 20, standing_y(p) + 2)
        core.word(p + 0x1A, 0x100)
    run_to_board()
    assert core.word(0xF56A) == LIFT
    core.byte(0xFE2C, 1)
    object_at(0xD000 + 6 * 0x4A, 'ShieldItem', X, Y)
    core.dll.retro_serialize_size.restype = C.c_size_t
    size = core.dll.retro_serialize_size()
    state = C.create_string_buffer(size)
    listing = (ROOT / '32x/generated/sh2.lst').read_text()
    counter = int(re.search(r'^([0-9A-F]+)[^\n]*\bPresentedFrames:', listing, re.M)[1], 16) & 0x3FFFF

    def presented():
        assert core.dll.retro_serialize(state, size)
        raw = state.raw
        offset = 12
        while offset + 5 < size:
            kind, length = struct.unpack_from('<BI', raw, offset)
            offset += 5
            if kind == 36:
                b = raw[offset + counter:offset + counter + 4]
                return int.from_bytes(bytes((b[1], b[0], b[3], b[2])), 'big')
            offset += length
        raise AssertionError('Missing renderer RAM')

    core.run(4)
    first = previous = presented()
    start = core.word(0xFE04)
    held = longest = 0
    for tick in range(360):
        y = core.word(LIFT + 20)
        camera(y)
        enemy = 0xD000 + 120 * 0x4A
        object_at(enemy, 'DisplaySprite', X + 100, y - 64)
        long(enemy + 12, address('Map_BBZObjects'))
        core.byte(enemy + 4, 0x44)
        core.byte(enemy + 7, 32)
        core.byte(enemy + 0x22, 16 + tick // 6 % 12)
        core.word(enemy + 8, 3 * 0x80)
        if tick % 80 == 0:
            object_at(enemy + 0x4A, 'ExplosionItem', X - 100, y - 64)
        core.run(1)
        current = presented()
        held = held + 1 if current == previous else 0
        longest = max(longest, held)
        previous = current
    updates = (core.word(0xFE04) - start) & 65535
    assert updates == 360, ('Lift dropped gameplay updates', region, updates)
    assert longest <= 1, ('Lift held presentation twice', region, longest)
    assert core.byte(LIFT + 0x34) == 5 and not core.word(0xF568) and not core.word(0xF56A)
    result = dict(boarding_cases=boarded,waiting_floor=True,arrival_floor=True,walk_on=True,
                  underside_rejected=True,partner_cannot_depart_alone=True,
                  non_passengers_unchanged=True,controls_released=True,
                  original_routes=len(routes),
                  busy_ride_updates=updates,video_frames=360,presented_frames=previous-first,
                  longest_renderer_hold=longest)
    (ROOT / f'32x/generated/test-bbz-lift-{region}.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    try:
        print('REPORT ' + json.dumps(scenario(sys.argv[1] if len(sys.argv) > 1 else 'auto')), flush=True)
        os._exit(0)
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
