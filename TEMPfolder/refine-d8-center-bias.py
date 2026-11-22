from pathlib import Path
p=Path('TEMPfolder/fit-d8-uniform-centers.py');s=p.read_text().replace('bias=4096-c*s','bias=(4095-c*s)if s!=256 else 0');p.write_text(s)
