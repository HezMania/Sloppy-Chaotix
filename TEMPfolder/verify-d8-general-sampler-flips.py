from pathlib import Path
import json,collections
r=Path.cwd();p=bytes.fromhex(json.loads((r/'exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34]['pixels']);frames=json.loads((r/'exports/Chaotix Techno Tower/d8-original-scales-flips.json').read_text())['frames'];bad=collections.Counter();cases=[]
for f in frames:
 s=f['inverse'];flip=f['flip'];c=4096//s;left=f['y'];h=f['height'];bias=(4095-c*s)if s!=256 else 0;out={}
 for dx in(c,-c):
  for y in range(h):
   sy=(y*s+bias)>>8
   if flip&2:sy=31-sy
   for x in range(h):
    sx=(x*s+bias)>>8;v=p[sy*32+sx]
    xx=dx+left+x
    if flip&1:xx=-xx-1
    if v:out[xx,left+y]=v
 e={(f['x']+i%f['width'],f['y']+i//f['width']):v for i,v in enumerate(bytes.fromhex(f['pixels']))if v};n=sum(out.get(k,0)!=e.get(k,0)for k in out.keys()|e.keys())
 if n:bad[flip]+=1;cases.append((s,flip,n))
print('FAILED',bad,cases[:20]);print('nonbinaryfails',[v for v in cases if v[0]%32])
