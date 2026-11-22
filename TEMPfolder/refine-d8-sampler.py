from pathlib import Path
p=Path('TEMPfolder/fit-cttz-d8-sampler.py');s=p.read_text().replace('bias=4095-c*s','bias=(top*s)&255').replace('sx=xs+(x*s>>8)','sx=xs+((x*s+((left*s)&255))>>8)');p.write_text(s)
