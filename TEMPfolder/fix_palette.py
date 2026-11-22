from pathlib import Path
p=Path('tools/build_32x_world.py');s=p.read_text().replace('SLOTS[-6:]','SLOTS[-4:]+[234,235]');s=s.replace('assert not set(hardware)&set(SLOTS[-4:]+[234,235])','assert not set(hardware)&set(SLOTS[-4:])');p.write_text(s)
p=Path('tools/build_combi_banks.py');s=p.read_text().replace('remap={0:0};free=','used.update((234,235)) # shared Sonic/Tails red shades used by catcher previews\n remap={0:0};free=');p.write_text(s)
