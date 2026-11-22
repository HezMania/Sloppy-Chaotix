from pathlib import Path
p=Path('tools/test_world_music.py');s=p.read_text().replace('[0x35,0x28,0x08,0x35]','[0x35,0x26,0x46,0x25]').replace("'HyperHyper',0x28","'HyperHyper',0x26").replace("'EveningStar',0x08","'EveningStar',0x46").replace("'Moonrise',0x35","'Moonrise',0x25");p.write_text(s)
