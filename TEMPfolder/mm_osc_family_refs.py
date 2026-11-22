import re
from pathlib import Path
family=list(Path('_incObj').glob('15*.asm'))+[Path('_incObj/18 Platforms.asm')];names=set()
for p in family:names.update(re.findall(r'^([A-Za-z_]\w*):',p.read_text(),re.M))
print('labels',len(names));out=[]
for p in[Path('sonic.asm')]+list(Path('_inc').glob('*.asm'))+list(Path('_incObj').glob('*.asm')):
 if p in family:continue
 for i,l in enumerate(p.read_text(encoding='latin1').splitlines()):
  op=l.split(';')[0]
  if re.search(r'\b(?:jsr|jmp|bsr|bra|b[a-z]{2})\b',op,re.I)and names.intersection(re.findall(r'[A-Za-z_]\w*',op)):out.append((str(p),i+1,op.strip()))
print(out)
