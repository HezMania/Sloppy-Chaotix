from pathlib import Path
import json
r=Path.cwd();p=bytes.fromhex(json.loads((r/'exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34]['pixels']);frames=json.loads((r/'exports/Chaotix Techno Tower/d8-original-scales.json').read_text())['frames']
for f in frames:
 s=f['inverse']
 if s%32 or s==256:continue
 h=f['height'];c=4096//s;raw=bytes.fromhex(f['pixels']);w=f['width'];maps={}
 for bias in range(s):
  m=tuple((i*s+bias)>>8 for i in range(h))
  if max(m)<32:maps.setdefault(m,bias)
 found=[]
 for xm,xb in maps.items():
  for ym,yb in maps.items():
   if all(p[ym[y]*32+xm[x]]==raw[y*w+x] for y in range(2,h-2)for x in range(2,2*c-2)):found.append((xb,yb,xm,ym))
 print('PHASE',s,'interiormatches',len(found))
 if found:
  xb,yb,xm,ym=found[0];print('bias',xb,yb,'X',xm,'Y',ym)
