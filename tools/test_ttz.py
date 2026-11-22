"""Techno Tower import and native object gameplay checks. Pass a core DLL."""
import json
import sys
import test_sound as em


def main():
    manifest = json.loads((em.ROOT/'levels/ttz-import.json').read_text())
    # Import fingerprints are archival; editable terrain may differ after SonLVL saves.
    assert (em.ROOT/'map128/TTZ.bin').stat().st_size == 32768
    assert (manifest['objects'], manifest['chunks']) == (24, 81)
    core = em.Core(sys.argv[1])
    try:
        core.run(720)
        core.buttons.add(3)
        core.run(2)
        core.buttons.clear()
        core.run(480)
        assert core.byte(0xf600) == 12 and core.word(0xfe10) == 0
        assert core.byte(0xd005) == 2
        assert (core.word(0xd010), core.word(0xd014)) == (0xcd, 0xe4c)
        core.run(120)
        assert core.word(0xd014) == 0xe4c, 'Starting floor is not stable'
        assert any(core.audio), 'TTZ music is silent'
        core.save_frame('test-techno-tower.png')
        baseline = bytes(core.byte(0xd000+i) for i in range(0x4a))
        def spawn(label, kind, dx, dy):
            for i, value in enumerate(baseline):
                core.byte(0xd000+i, value)
            for i in range(32*0x4a, 128*0x4a):
                core.byte(0xd000+i, 0)
            core.word(0xfe08, 0)
            core.word(0xf700, 0x2d)
            core.word(0xf704, 0xdf0)
            obj = 0xd000+32*0x4a
            pointer = em.address(label)
            core.word(obj, pointer >> 16)
            core.word(obj+2, pointer)
            core.word(obj+0x10, core.word(0xd010)+dx)
            core.word(obj+0x14, core.word(0xd014)+dy)
            core.byte(obj+0x2c, kind)
        def signed(value):
            return value-65536 if value & 0x8000 else value
        for kind, dx, dy in [(0,16,0), (2,0,24), (5,12,12), (6,-12,12), (15,0,24)]:
            spawn('TTZSpring', kind, dx, dy)
            core.run(2)
            vx, vy = signed(core.word(0xd018)), signed(core.word(0xd01a))
            if kind == 0:
                assert vx > 0x800, (kind, vx, vy)
            elif kind in (2, 15):
                assert vy < -0x800, (kind, vx, vy)
            else:
                assert vy < -0x800 and (vx < -0x800 if kind == 6 else vx > 0x800), (kind, vx, vy)
        spawn('TTZSpikes', 21, 0, 0)
        core.word(0xfe20, 1)
        core.run(4)
        assert core.byte(0xd005) in (4,6), 'Spikes did not hurt Sonic'
        # Reload before testing debug at the top of the tall level.
        core.word(0xfe02, 1)
        core.run(480)
        core.buttons.add(0)
        core.run(2)
        core.buttons.clear()
        assert core.word(0xfe08) and core.word(0xd014) > 0x800
        core.word(0xd014, 0xffe)
        core.buttons.add(5)
        core.run(3)
        core.buttons.clear()
        assert core.word(0xd014) == 0xfff, hex(core.word(0xd014))
        result = dict(terrain_loaded=True, default_start=True, floor_collision=True,
                      music=True, spring_directions=True, spike_damage=True, tall_level_debug=True)
        (em.OUT/'test-ttz-report.json').write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result))
    finally:
        core.dll.retro_unload_game()
        core.dll.retro_deinit()


if __name__ == '__main__':
    main()
