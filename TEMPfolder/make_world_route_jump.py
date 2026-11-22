from pathlib import Path
p=Path('TEMPfolder/world_roulette_probe4.py');s=p.read_text().replace("  if c.word(0xD010)>2900:c.buttons.add(8)","  if not c.byte(0xD02A)&2 and 8 not in c.buttons:c.buttons.add(8)\n  else:c.buttons.discard(8)");Path('TEMPfolder/world_roulette_probe4b.py').write_text(s)
