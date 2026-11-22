"""Supplied 64px life strips, loaded by transition-only party profiles."""
from build_title_art import png_pixels

NAMES = ('Mighty', 'Vector', 'Charmy', 'Espio')


def artwork(root, base, fixed):
    sheets = {}
    for species, name in enumerate(NAMES, 3):
        width, height, pixels = png_pixels(root / 'artunc/Players/LifeIcons' / (name + '.png'), alpha=True)
        assert (width, height) == (64, 16), name
        assert all(p[3] in (0, 255) for row in pixels for p in row), name
        sheets[species] = [[0 if not p[3] else 0x8000 | sum(((v*31+127)//255) << s for v,s in zip(p[:3], (0,5,10))) for p in row] for row in pixels]
    # The upper shared CLUT has unused entries outside actor and object banks.
    # Prefer immutable existing HUD/object colors, never changing their values.
    mapping = {0: 0}
    free = iter(i for i in range(184,220) if i not in fixed)
    palette = {}
    for color in sorted({v for rows in sheets.values() for row in rows for v in row} - {0}):
        matches = [i for i in sorted(fixed) if i >= 96 and base[i] == color]
        slot = matches[0] if matches else next(free)
        mapping[color] = slot
        palette[slot] = color
    result = {}
    for species, rows in sheets.items():
        pixels = [[mapping[v] for v in row] for row in rows]
        label = b''.join(bytes(align) + bytes(row[:40]) + bytes(4-align) for align in (0,1) for row in pixels)
        name = b''.join(bytes(row[x:x+8]) for x in (40,48,56) for row in pixels[:8])
        # Existing lives/count drawing owns the lower name row. Supplied art
        # must not contain lettering outside that established upper row.
        assert not any(v for row in pixels[8:] for v in row[40:])
        result[species] = dict(label=label, name=name, palette={i:palette[i] for i in set(v for row in pixels for v in row) if i})
    return result
