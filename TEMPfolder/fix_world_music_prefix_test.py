from pathlib import Path
p=Path('tools/test_world_music.py');s=p.read_text().replace("+prefix+'_DACLoop:'", "+'World'+prefix+'_DACLoop:'");p.write_text(s)
