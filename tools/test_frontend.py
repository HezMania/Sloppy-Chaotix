"""Crackers splash, reference title and menu integration tests. Pass a core DLL."""
import json
import sys
import struct

import test_sound as emulator
from build_title_art import png_pixels


def close(core):
    core.dll.retro_unload_game()
    core.dll.retro_deinit()


def tap(core, button, frames=2):
    core.buttons.add(button)
    core.run(frames)
    core.buttons.clear()
    core.run(24)


def classify(rgb):
    return 2 if sum(rgb) > 384 else int(any(rgb))


def verify_title(core):
    assert core.byte(0xf600) == 4 and core.word(0xa822) == 0
    target = emulator.OUT/'test-crackers-title.png'
    core.save_frame(target.name)
    width, height, actual = png_pixels(target)
    rw, rh, reference = png_pixels(emulator.ROOT/'artunc/Crackers/Title.png')
    assert (width, height) == (rw, rh) == (320, 224)
    # Mega Drive output quantizes white/gray; all pixel positions must match.
    assert all(classify(a) == classify(b) for ar, br in zip(actual, reference) for a,b in zip(ar,br)), 'Title geometry differs from the supplied image'


def main():
    dll, results = sys.argv[1], {}
    original_rom = emulator.test_rom
    # Force each original splash sequence in the in-memory test ROM only.
    for variant in (0, 4):
        def rom():
            data = bytearray(original_rom())
            pattern = bytes.fromhex('0240000431c0a806')
            assert data.count(pattern) == 1
            data = data.replace(pattern, bytes.fromhex(f'31fc{variant:04x}a8064e71'))
            struct.pack_into('>H', data, 0x18e, sum(int.from_bytes(data[i:i+2], 'big') for i in range(0x200,len(data),2)) & 65535)
            return bytes(data)
        emulator.test_rom = rom
        core = emulator.Core(dll)
        try:
            for _ in range(600):
                core.run(1)
                if core.byte(0xf600)==0 and core.word(0xa800)==4:break
            else:raise AssertionError('Splash did not initialize')
            counts = []
            for frame in range(90):
                core.run(4)
                if core.byte(0xf600) == 0:
                    core.save_frame(f'test-sega-{variant}-{frame}.png')
                    _, _, rows = png_pixels(emulator.OUT/f'test-sega-{variant}-{frame}.png')
                    count = sum(any(rgb) for row in rows for rgb in row)
                    counts.append(count)
                    if count > 500 and frame % 5 == 0:
                        core.save_frame(f'test-crackers-sega-{variant}.png')
            assert len(set(counts)) > 8 and max(counts) > 2000, (variant, counts)
            core.run(360)
            verify_title(core)
            results[f'sega_animation_{variant//4+1}_and_title'] = True
        finally:
            close(core)
    emulator.test_rom = original_rom

    core = emulator.Core(dll)
    try:
        # Wait for splash initialization; ROM checksum time scales with ROM size.
        for _ in range(300):
            core.run(1)
            if core.byte(0xf600) == 0 and core.word(0xa800) == 4:
                break
        else:
            raise AssertionError("Splash did not initialize")
        tap(core, 3)
        core.run(90)
        verify_title(core)
        results['start_skips_splash'] = True
        tap(core, 5)  # Down skips disabled 2P START.
        assert core.word(0xa820) == 2
        tap(core, 4)
        assert core.word(0xa820) == 0
        core.word(0xa820, 1)
        tap(core, 3)
        assert core.byte(0xf600) == 4 and core.word(0xa822) == 0
        results['two_player_entry_unavailable'] = True
        core.word(0xa820, 2)
        tap(core, 3)
        assert core.word(0xa822) == 2
        assert core.word(0xa826) == 0x81
        tap(core, 7)
        assert core.word(0xa826) == 0x82
        core.audio.clear()
        tap(core, 8)
        core.run(120)
        assert any(core.audio), 'Sound test produced no audio'
        core.save_frame('test-crackers-options.png')
        _, _, rows = png_pixels(emulator.OUT/'test-crackers-options.png')
        assert sum(sum(rgb) > 600 for row in rows for rgb in row) > 200, 'Option text was not visible'
        tap(core, 0)  # B returns to the reference title.
        verify_title(core)
        results['options_sound_test_and_return'] = True
    finally:
        close(core)

    for choice in range(9):
        core = emulator.Core(dll)
        try:
            core.run(720)
            tap(core, 5)
            tap(core, 5)
            assert core.word(0xa820) == 3
            tap(core, 3)
            assert core.word(0xa822) == 1
            core.save_frame('test-crackers-select.png')
            _, _, rows = png_pixels(emulator.OUT/'test-crackers-select.png')
            assert sum(sum(rgb) > 600 for row in rows for rgb in row) > 200, 'Level select text was not visible'
            for _ in range(choice):
                tap(core, 5)
            tap(core, 3)
            core.run(480)
            expected=0 if choice==0 else 0x100+choice-1 if choice<4 else 0x200+choice-4
            assert core.byte(0xf600) == 12 and core.word(0xfe10) == expected,(choice,hex(core.word(0xfe10)))
            assert core.byte(0xd005) == 2 and core.byte(0xd004) & 0x80
            results[f'select_entry_{choice}'] = True
        finally:
            close(core)
    core = emulator.Core(dll, region='pal')
    try:
        core.run(720)
        verify_title(core)
        results['pal_title'] = True
    finally:
        close(core)
    (emulator.OUT/'test-frontend-report.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps(results))


if __name__ == '__main__':
    main()
