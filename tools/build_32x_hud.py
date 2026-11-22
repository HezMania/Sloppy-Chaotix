"""Build gameplay HUD graphics from the edited sprite sheet."""
from build_title_art import png_pixels
import json,hashlib


def build_hud(root, out):
    width, height, sheet = png_pixels(root/'artunc/HUD 32X.png', alpha=True)
    assert (width, height) == (176, 144)
    assert all(len(pixel) == 4 and pixel[3] in (0, 255) for row in sheet for pixel in row)

    # Fixed graphics use the 32X palette and transparent overwrite. Pre-shift
    # the odd-X version so both camera alignments can use fast word writes.
    slots = (*range(240, 256), *range(116, 128), *range(152, 160))
    colors = {}
    graphics = bytearray()
    offsets = []
    sprites = {}
    label_masks = []

    def color_index(pixel):
        r, g, b, a = pixel
        if not a:
            return 0
        red, green, blue = ((c*31+127)//255 for c in (r, g, b))
        color = 0x8000 | blue << 10 | green << 5 | red
        if color not in colors:
            assert len(colors) < len(slots), 'HUD exceeds its reserved 32X palette entries'
            colors[color] = slots[len(colors)]
        return colors[color]

    for x, y in ((8, 8), (8, 24), (8, 40), (64, 24), (64, 40),
                 (120, 24), (120, 40), (8, 104), (64, 104)):
        sprite = tuple(tuple(pixel if pixel[3] else (0, 0, 0, 0) for pixel in row[x:x+40])
                       for row in sheet[y:y+16])
        label_masks.append(bytes(bool(pixel[3]) for row in sprite for pixel in row))
        if sprite in sprites:
            offsets.append(sprites[sprite])
            continue
        sprites[sprite] = len(graphics)
        offsets.append(len(graphics))
        for align in (0, 1):
            for row in sprite:
                graphics.extend(bytes(align))
                graphics.extend(color_index(pixel) for pixel in row)
                graphics.extend(bytes(4-align))
    time_equal=label_masks[1]==label_masks[3]==label_masks[5]
    rings_equal=label_masks[2]==label_masks[4]==label_masks[6]
    warning_mask=(0x40 if time_equal else 0)|(0x20 if rings_equal else 0)
    (out/'hud-reuse-flags.asm').write_text(
        f'HudWarningReuseMask: equ ${warning_mask:02X}\n')
    (out/'hud-reuse-report.json').write_text(json.dumps(dict(
        time_warning_alpha_equal=time_equal,rings_warning_alpha_equal=rings_equal,
        warning_reuse_mask=warning_mask,
        alpha_sha256=[hashlib.sha256(mask).hexdigest() for mask in label_masks]),indent=2)+'\n')
    (out/'hud-labels.bin').write_bytes(graphics)
    (out/'hud-label-offsets.asm').write_text('        dc.w '+','.join(map(str, offsets))+'\n')

    # Big digits 0-9, colon, life digits 0-9, and debug digits 0-F.
    glyphs = [(8+n*12, 64, 16) for n in range(10)]
    glyphs += [(128, 64, 16)]
    glyphs += [(8+n*12, 88, 8) for n in range(10)]
    glyphs += [(8+n*10, 128, 8) for n in range(16)]
    # Life names extend past the original 40-pixel icon. Their final two
    # cells use the same compact blitter as the live digits.
    glyphs += [(x+offset, 104, 8) for x in (8, 64) for offset in (40, 48)]
    data = bytearray()
    descriptors = []
    for x, y, glyph_height in glyphs:
        descriptors.append(f'        dc.w {len(data)},{glyph_height}')
        data.extend(color_index(pixel) for row in sheet[y:y+glyph_height] for pixel in row[x:x+8])
    # Per-channel third name cells preserve the complete supplied 64px strips.
    for _ in range(2):
        descriptors.append(f'        dc.w {len(data)},8')
        data.extend(bytes(64))
    w,h,blue = png_pixels(root/'artunc/Objects32X/Blue Rings HUD.png', alpha=True)
    assert (w,h)==(48,16)
    for x in range(0,48,8):
        descriptors.append(f'        dc.w {len(data)},16')
        data.extend(color_index(pixel) for row in blue for pixel in row[x:x+8])
    (out/'hud-glyphs.bin').write_bytes(data)
    (out/'hud-glyphs.asm').write_text('\n'.join(descriptors)+'\n')
    return {index: color for color, index in colors.items()}
