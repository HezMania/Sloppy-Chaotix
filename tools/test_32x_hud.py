"""Check live 32X HUD colors, formatting and erasure in the emulator."""
import json
import os
import subprocess
import sys
import traceback

import test_sound as emulator
from build_title_art import png_pixels
from test_32x import CORE, ROOT, OUT, hud_matches
from test_32x_sonic import address, pixels


def scenario(region):
    from pathlib import Path
    emulator.test_rom = lambda: Path(os.environ.get('ENGINE_TEST_ROM', str(ROOT/'sonic-engine.32x'))).read_bytes()
    core = emulator.Core(CORE, region=region)
    _, _, sheet = png_pixels(ROOT/'artunc/HUD 32X.png', alpha=True)
    core.run(720);__import__("test_32x_sonic").wait_mapped_title(core)
    core.buttons.add(3)
    core.run(2)
    core.buttons.clear()
    core.run(480); __import__("test_level_entry").enter_stage(core,0)
    hud = 0xd000+0x4a
    display = address('DisplaySprite')
    for slot in (0, 16, 17):
        core.word(0xd000+slot*0x4a, display >> 16)
        core.word(0xd002+slot*0x4a, display & 65535)
    core.byte(0xf744, 1)
    core.word(0xfffa, 0)
    core.byte(0xfe1e, 0)
    hud_address = address('HUD')
    checked = 0

    def glyph(expected, source_x, source_y, x, y, height):
        for dy in range(height):
            for dx in range(8):
                red, green, blue, alpha = sheet[source_y+dy][source_x+dx]
                if alpha:
                    r, g, b = ((c*31+127)//255 for c in (red, green, blue))
                    expected[y+dy][x+dx] = r << 11 | (g*2+1) << 5 | b

    def decimal(expected, value, count, x, y, small=False, zeros=False):
        text = str(value).zfill(count) if zeros else str(value).rjust(count)
        for digit in text:
            if digit != ' ':
                glyph(expected, 8+int(digit)*12, 88 if small else 64, x, y, 8 if small else 16)
            x += 8

    for camera_x in range(16):
        # Exercise both byte alignments and all four longword alignments of
        # the horizontally scrolling texture, including a shrinking counter.
        core.word(0xf700, camera_x)
        core.word(hud, 0)
        core.word(hud+2, 0)
        core.run(4)
        baseline = pixels(core)
        core.word(hud, hud_address >> 16)
        core.word(hud+2, hud_address & 65535)
        core.run(4)
        fixtures = ((123456, 987, 98, 5, 43), (999999, 999, 99, 9, 59),
                    (0, 0, 0, 0, 0), (7, 1, 1, 1, 2))
        for score, rings, lives, minute, second in fixtures:
            core.word(0xfe26, score >> 16)
            core.word(0xfe28, score & 65535)
            core.word(0xfe20, rings)
            core.byte(0xfe12, lives)
            core.byte(0xfe23, minute)
            core.byte(0xfe24, second)
            core.run(4)
            expected = [row[:] for row in baseline]
            decimal(expected, score, 6, 56, 8)
            glyph(expected, 8, 64, 104, 8, 16)
            decimal(expected, minute, 1, 56, 24)
            glyph(expected, 128, 64, 64, 24, 16)
            decimal(expected, second, 2, 72, 24, zeros=True)
            decimal(expected, rings, 3, 64, 40)
            decimal(expected, lives, 2, 48, 208, small=True)
            actual = pixels(core)
            for x, y, width, height in ((56, 8, 56, 16), (56, 24, 32, 16),
                                         (64, 40, 24, 16), (48, 208, 16, 8)):
                for dy in range(height):
                    for dx in range(width):
                        assert actual[y+dy][x+dx] == expected[y+dy][x+dx], (
                            'Live HUD pixel mismatch', camera_x, score, rings,
                            lives, x+dx, y+dy, hex(actual[y+dy][x+dx]),
                            hex(expected[y+dy][x+dx]))
                        checked += 1

    # Debug renders player coordinates above camera coordinates, in hex.
    core.word(0xfffa, 0x100)
    core.run(4)
    actual = pixels(core)
    expected = [row[:] for row in baseline]
    for value, x, y in ((core.word(0xd010), 56, 8), (core.word(0xd014), 88, 8),
                        (core.word(0xf700), 56, 16), (core.word(0xf704), 88, 16)):
        for digit in f'{value:04X}':
            glyph(expected, 8+int(digit, 16)*10, 128, x, y, 8)
            x += 8
    for y in range(8, 24):
        for x in range(56, 120):
            assert actual[y][x] == expected[y][x], ('Debug HUD pixel mismatch', x, y)
            checked += 1
    core.save_frame(f'test-live-hud-{region}.png')
    (OUT/f'test-live-hud-{region}.png').write_bytes(
        (emulator.OUT/f'test-live-hud-{region}.png').read_bytes())
    # Cached labels must survive actors crossing them and moving away again.
    core.word(0xfe10, 0x100)
    core.word(0xfe02, 1)
    core.run(480)
    core.byte(0xf744, 1)
    core.word(0xd000, display >> 16)
    core.word(0xd002, display & 65535)
    for slot in (16, 17):
        core.word(0xd000+slot*0x4a, 0)
        core.word(0xd002+slot*0x4a, 0)
    core.word(0xd00a, 0x8780)
    core.byte(0xd022, 8)
    core.byte(0xd020, 0)
    core.byte(0xd026, 0)
    core.byte(0xd02a, 0)
    for x, y in ((40, 24), (192, 96), (40, 208), (192, 96)):
        core.word(0xd010, core.word(0xf700)+x)
        core.word(0xd014, core.word(0xf704)+y)
        core.run(6)
        assert hud_matches(core, sheet, 8, 8, 8), 'Cached score label was erased by Sonic'
        assert hud_matches(core, sheet, 8, 104, 200, width=56), 'Cached life icon/name was erased by Sonic'
    return dict(counter_pixels=checked, camera_alignments=16, normal_and_debug=True,
                original_sheet_colors=True, shrinking_counters_erase=True,
                hud_over_player=True)


def main():
    if len(sys.argv) > 1:
        try:
            print('REPORT '+json.dumps(scenario(sys.argv[1])), flush=True)
            os._exit(0)
        except BaseException:
            traceback.print_exc()
            sys.stderr.flush()
            os._exit(1)
    reports = {}
    for region in ('auto', 'pal'):
        result = subprocess.run([sys.executable, __file__, region], cwd=ROOT,
                                capture_output=True, text=True)
        assert result.returncode == 0, result.stdout+result.stderr
        reports[region] = json.loads(next(line[7:] for line in result.stdout.splitlines()
                                         if line.startswith('REPORT ')))
        print(region, reports[region], flush=True)
    (OUT/'test-live-hud-report.json').write_text(json.dumps(reports, indent=2)+'\n')


if __name__ == '__main__':
    main()

