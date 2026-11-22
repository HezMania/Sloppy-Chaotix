from pathlib import Path
p=Path('TEMPfolder/fit-cttz-d8-sampler.py');s=p.read_text().replace('v=row[sx]','\n    if sx>=32:print("OVERRUN",s,y,sy,x,xs,xe,left,right,sx);raise SystemExit\n    v=row[sx]');p.write_text(s)
