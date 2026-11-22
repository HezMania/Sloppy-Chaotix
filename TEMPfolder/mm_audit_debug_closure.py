from pathlib import Path
import re
files=['sonic.asm','Variables.asm']+[str(p).replace('\\','/')for folder in('_inc','_incObj')for p in Path(folder).glob('*.asm')]+[str(p).replace('\\','/')for p in Path('32x').glob('*68k.asm')]
labels={};edges={}
for path in files:
 code=Path(path).read_text(encoding='latin1');labels[path]=set(re.findall(r'^([A-Za-z_]\w*):',code,re.M));targets=set()
 for l in code.splitlines():
  op=l.split(';')[0].strip()
  if re.search(r'\b(?:jsr|jmp|bsr|bra|b[a-z]{2}|dc\.[wl]|equ)\b',op,re.I)or re.search(r'\bmove\.l\s+#',op,re.I):targets.update(re.findall(r'[A-Za-z_]\w*',op))
 edges[path]=targets
cs={'_incObj/15 Swinging Platforms (part 1).asm','_incObj/15 Swinging Platforms (part 2).asm','_incObj/18 Platforms.asm'}
print('initial',set().union(*(labels[p]for p in cs)))
for n in range(6):
 names=set().union(*(labels.get(p,set())for p in cs));more={p for p in files if p.lower()!='_inc/object pointers.asm'and edges[p]&names}-cs
 print(n,[(p,sorted(edges[p]&names))for p in sorted(more)]);cs.update(more)

