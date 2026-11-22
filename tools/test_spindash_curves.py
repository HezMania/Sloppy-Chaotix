"""Shared imported-angle compatibility and real charged-dash curve traversal."""
import ctypes as C
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as emulator

ROOT = Path(__file__).resolve().parents[1]


def source_profiles():
    rom = (ROOT.parent / 'chaotix-master/out/chaotix.32x').read_bytes()
    normal = (ROOT / 'collide/Collision Array (Normal).bin').read_bytes()
    rotated = (ROOT / 'collide/Collision Array (Rotated).bin').read_bytes()
    angles = (ROOT / 'collide/Angle Map.bin').read_bytes()
    checked = set()
    for name in ('bbz1-import.json', 'bbz-zone-import.json'):
        remap = json.loads((ROOT / 'levels' / name).read_text())['collision_remap']
        for old, new in remap.items():
            old = int(old)
            if not old: continue
            n = bytes(16-v for v in rom[0x22D000 + old*16:0x22D000 + (old+1)*16])
            r = bytes(16-v for v in rom[0x22C000 + old*16:0x22C000 + (old+1)*16])
            a = rom[0x22E000 + old]
            expected = 255 if a == 0 and n == r == bytes([16]*16) else a & 254 if a != 255 else a
            assert normal[new*16:new*16+16] == n and rotated[new*16:new*16+16] == r
            assert angles[new] == expected, (old, new, a, angles[new], expected)
            checked.add(new)
    assert all(a == 255 or not a & 1 for a in angles), 'A real slope still uses an S1 sentinel bit'
    # Green Hill's already compatible original angles must not be altered.
    ghz_angles = (ROOT.parent / 'Sonic 1/collide/Angle Map.bin').read_bytes()
    assert all(angles[i] == ghz_angles[i] for i in set((ROOT / 'collide/GHZ.bin').read_bytes()))
    return len(checked)


def scenario(region):
    profiles = source_profiles()
    emulator.test_rom = lambda: (ROOT / 'sonic-engine.32x').read_bytes()
    c = emulator.Core(ROOT / 'tools/32x/picodrive_libretro.dll', region=region)
    c.run(720); c.buttons.add(3); c.run(2); c.buttons.clear(); c.run(480); __import__("test_level_entry").enter_stage(c,0)
    c.dll.retro_serialize_size.restype = C.c_size_t
    size = c.dll.retro_serialize_size(); state = C.create_string_buffer(size)
    listing = (ROOT / '32x/generated/sh2.lst').read_text()
    counter = int(re.search(r'^([0-9A-F]+)[^\n]*\bPresentedFrames:', listing, re.M)[1], 16) & 0x3FFFF
    def presented():
        assert c.dll.retro_serialize(state, size)
        raw = state.raw; offset = 12
        while offset + 5 < size:
            kind, length = struct.unpack_from('<BI', raw, offset); offset += 5
            if kind == 36:
                b = raw[offset + counter:offset + counter + 4]
                return int.from_bytes(bytes((b[1], b[0], b[3], b[2])), 'big')
            offset += length
        raise AssertionError('Missing renderer RAM')
    cases = []
    for mode in (0, 2, 1, 3):
        c.buttons.clear(); c.word(0xFF84, mode); c.word(0xFE10, 0x201); c.word(0xFE02, 1); c.run(480)
        c.byte(0xFE2D, 1)  # exclude enemy damage from the terrain regression
        c.buttons.add(5); c.run(5)
        for _ in range(9):
            c.buttons.add(8); c.run(1); c.buttons.discard(8); c.run(1)
        assert c.byte(0xD02D) and c.word(0xD02E) >= 0x700
        c.buttons.clear(); c.run(1)
        crossed = vertical = False
        highest = 4095
        zero_speed_on_curve = []
        start = c.word(0xFE04)
        first = previous = presented(); held = longest = 0
        for tick in range(280):
            c.run(1)
            current = presented()
            held = held + 1 if current == previous else 0
            longest = max(longest, held); previous = current
            x, y, speed = c.word(0xD010), c.word(0xD014), c.word(0xD01C)
            angle, status = c.byte(0xD026), c.byte(0xD02A)
            if 1900 <= x <= 2020 and 1380 < y < 1620:
                crossed = True
                if speed == 0: zero_speed_on_curve.append((tick, x, y, angle, status))
                if 0xBC <= angle <= 0xCA and not status & 2: vertical = True
            if x > 1900: highest = min(highest, y)
        updates = (c.word(0xFE04) - start) & 65535
        assert crossed and vertical and highest < 1400, (mode, 'Did not climb the full curve', highest, vertical)
        assert not zero_speed_on_curve, (mode, 'Curve stopped the dash', zero_speed_on_curve)
        assert updates >= 279, ('Curve gameplay timing', mode, region, updates)
        assert longest <= 1, ('Curve presentation held twice', mode, region, longest)
        cases.append(dict(mode=mode, climbed_curve=True, vertical_section=True, highest_y=highest,
                          gameplay_updates=updates, video_frames=280,
                          presented_frames=previous-first, longest_renderer_hold=longest))
    result = dict(source_profiles=profiles, source_heights_preserved=True, ghz_angles_preserved=True, cases=cases)
    (ROOT / f'32x/generated/test-spindash-curves-{region}.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    try:
        print('REPORT ' + json.dumps(scenario(sys.argv[1] if len(sys.argv) > 1 else 'auto')), flush=True); os._exit(0)
    except BaseException: traceback.print_exc(); sys.stderr.flush(); os._exit(1)
