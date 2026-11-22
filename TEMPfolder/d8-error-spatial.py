from pathlib import Path
import json
r=Path.cwd();p=bytes.fromhex(json.loads((r/'exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34]['pixels']);frames=json.loads((r/'exports/Chaotix Techno Tower/d8-original-scales.json').read_text())['frames'];fail=[]
for f in frames:
 s=f['inverse'];c=4096//s;left=f['y'];h=f['height'];bias=4096-c*s;out={}
 for dx in(c,-c):
  for y in range(h):
   sy=(y*s+bias)>>8
   for x in range(h):
    sx=(x*s+bias)>>8;v=p[sy*32+sx]
    if v:out[dx+left+x,left+y]=v
 e={(f['x']+i%f['width'],f['y']+i//f['width']):v for i,v in enumerate(bytes.fromhex(f['pixels']))if v}
 n=sum(out.get(k,0)!=e.get(k,0)for k in out.keys()|e.keys())
 if n:
  fail.append((s,n,len(out),len(e)))
  if s==258:
   from collections import Counter
   bad=[k for k in out.keys()|e.keys()if out.get(k,0)!=e.get(k,0)]
   print('ERRORXS',Counter(x for x,y in bad),'YS',Counter(y for x,y in bad))
print('FAILS',len(fail),fail[:20])
