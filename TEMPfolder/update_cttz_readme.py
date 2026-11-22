from pathlib import Path
p=Path('README.md');raw=p.read_bytes().replace(b'Techno Tower',b'Legacy Tower')
addition=b'''

## Chaotix Techno Tower

Chaotix Techno Tower uses zone slot 6, with all five stages and independent
M/D/E/N choices. The Sonic Crackers stage remains in slot 0 as Legacy Tower.
Level select scrolls to keep all stages and their time choices accessible.

| Slot | Zone | Stages |
| --- | --- | --- |
| 0 | Legacy Tower (Sonic Crackers) | 1 |
| 1 | Green Hill | 3 |
| 2 | Botanic Base | 5 |
| 3 | Speed Slider | 5 |
| 4 | Amazing Arena | 5 |
| 5 | Marina Madness | 5 |
| 6 | Techno Tower (Chaotix) | 5 |

The port retains original native terrain, raster scrolling, animated tiles,
palette controllers and time-specific backgrounds. Unique machinery and
enemies render on the 32X using original shapes and RGB555 palettes. Existing
Sonic 1 equivalents supply rings, monitors, spikes, checkpoints and goals;
bonus stages are excluded. Electoria uses the S3K driver with Sonic 1/2 drums.

Memory, palette ownership, asset packing and validation are documented in
[32x/CTTZ.md](32x/CTTZ.md). Editable variants are listed in both SonLVL profiles.
'''
if b'## Chaotix Techno Tower'not in raw:raw+=addition
p.write_bytes(raw)
