"""Real damage, simultaneous partner pickup, and worst-size ring bursts."""
import ctypes as C
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address

ROOT = Path(__file__).resolve().parents[1]


class RenderState:
    def __init__(self, core):
        self.core = core
        core.dll.retro_serialize_size.restype = C.c_size_t
        self.size = core.dll.retro_serialize_size()
        self.buffer = C.create_string_buffer(self.size)
        listing = Path(os.environ.get('ENGINE_TEST_SH2_LISTING',str(ROOT / '32x/generated/sh2.lst'))).read_text()
        self.labels = {name: int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':', listing, re.M)[1], 16) & 0x3ffff
                       for name in ('PresentedFrames', 'ObjectFrameCount', 'ObjectFrame')}

    def sample(self):
        assert self.core.dll.retro_serialize(self.buffer, self.size)
        raw = self.buffer.raw; offset = 12
        while offset + 5 < self.size:
            kind, length = struct.unpack_from('<BI', raw, offset); offset += 5
            if kind == 36:
                data = raw[offset:offset+length]
                ram = bytearray(length); ram[::2] = data[1::2]; ram[1::2] = data[::2]
                def word(name): return struct.unpack_from('>I', ram, self.labels[name])[0]
                count = word('ObjectFrameCount')
                models = [struct.unpack_from('>H', ram, self.labels['ObjectFrame']+i*6+4)[0] & 255 for i in range(count)]
                return word('PresentedFrames'), models
            offset += length
        raise AssertionError('Missing renderer RAM')


def scenario(region, mode=1):
    emulator.test_rom = lambda: (ROOT/'sonic-engine.32x').read_bytes()
    c = emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll', region=region)
    def long(a, value=None):
        if value is None: return c.word(a)<<16 | c.word(a+2)
        c.word(a, value>>16); c.word(a+2, value)
    def blank(a):
        for n in range(0x4a): c.byte(a+n, 0)
    c.run(720); c.buttons.add(3); c.run(2); c.buttons.clear(); c.run(480)
    state = RenderState(c); results = []
    ring = address('RingLoss'); player = 0xd000; partner = player+16*0x4a
    for level in (0, 0x100, *range(0x200, 0x205)):
        c.word(0xff84, mode); c.word(0xfe10, level); c.word(0xfe02, 1); c.run(480)
        # A real hurt callback creates the burst and applies the pickup delay.
        c.word(0xfe20, 99); c.byte(0xfe2c, 0); c.byte(0xfe2d, 0); c.word(player+0x34, 0)
        original = long(player)
        code = struct.pack('>HIHHHIH', 0x20bc, original, 0x45f8, partner, 0x4eb9, address('HurtSonic'), 0x4e75)
        for i, v in enumerate(code): c.byte(0xf5c0+i, v)
        long(player, 0xfff5c0)
        start = previous_update = c.word(0xfe04)
        first = previous = state.sample()[0]; held = longest = peak = 0; stalls = []; native_stalls = []
        for frame in range(360):
            c.run(1); current, models = state.sample()
            held = held+1 if current == previous else 0; longest = max(longest, held)
            if held: stalls.append(frame)
            now = c.word(0xfe04)
            if now == previous_update: native_stalls.append(frame)
            previous_update = now; previous = current
            active = [a for a in range(0xd940, 0xf500, 0x4a) if long(a) == ring]
            peak = max(peak, len(active))
            assert all(c.byte(a+5) in (0,2,4,6,8) for a in active), 'Ring entered an invalid routine'
        result = dict(level=level, updates=(c.word(0xfe04)-start)&65535,
                      presented=previous-first, longest_hold=longest, peak_rings=peak,
                      stalls=stalls, native_stalls=native_stalls)
        results.append(result)
    # Both characters collide before the object's callback. Exactly one may
    # claim it, including when a previously built candidate list contains it.
    c.word(0xfe10, 0x200); c.word(0xfe02, 1); c.run(480)
    idle = address('TTZ_Return'); react = address('ReactToItem')
    long(player, idle); long(partner, idle); c.run(4); c.byte(0xf744, 1)
    for a in range(0xd940, 0xf500, 0x4a): blank(a)
    a = 0xd940; long(a, ring); c.byte(a+5, 2); c.byte(a+4, 0xc4)
    c.byte(a+7, 8); c.byte(a+0x28, 0x47); c.byte(a+0x1e, 8)
    c.word(a+8, 3*0x80); long(a+12, address('Map_Ring'))
    c.word(a+16, c.word(player+16)); c.word(a+20, c.word(player+20))
    for p in (player, partner):
        c.word(p+16, c.word(a+16)); c.word(p+20, c.word(a+20)); c.word(p+0x34, 0)
    c.word(0xfe20, 0); c.byte(address('v_ani3_time')&65535, 255)
    # Independent calls deliberately use the full scan (positions invalidate
    # the cached candidates). Save a0 around the partner's call.
    code = struct.pack('>HIHIHHHHIHHH', 0x20bc, idle, 0x4eb9, react,
                       0x2f08, 0x41f8, partner, 0x4eb9, react, 0x205f, 0x4e75, 0x4e71)
    for i,v in enumerate(code): c.byte(0xf5c0+i,v)
    for off in (0,4): c.word(0xa200+off, 0xffff)
    long(player, 0xfff5c0); c.run(8)
    assert c.word(0xfe20) == 1, ('Both players must collect a ring only once', c.word(0xfe20))
    c.run(90)
    report = dict(region=region, mode=mode, simultaneous_pickup=True, cases=results)
    suffix=f'-mode{mode}' if mode!=1 else ''
    (ROOT/f'32x/generated/test-ring-loss-{region}{suffix}.json').write_text(json.dumps(report, indent=2)+'\n')
    for row in results:
        assert row['peak_rings'] == 32, row
        assert row['updates'] >= 359, row
        assert row['longest_hold'] <= 1, row
    return report


if __name__ == '__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto',int(sys.argv[2]) if len(sys.argv)>2 else 1)), flush=True); os._exit(0)
    except BaseException: traceback.print_exc(); sys.stderr.flush(); os._exit(1)
