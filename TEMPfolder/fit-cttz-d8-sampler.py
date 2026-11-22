from pathlib import Path
import json
root=Path.cwd();src=json.loads((root/'exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34];pix=bytes.fromhex(src['pixels']);frames=json.loads((root/'exports/Chaotix Techno Tower/d8-original-scales.json').read_text())['frames']
fail=[]
for f in frames:
 s=f['inverse'];c=4096//s;top=-((4096+s-1)//s);height=4096//s-top;bias=(top*s)&255
 expected={(f['x']+i%f['width'],f['y']+i//f['width']):v for i,v in enumerate(bytes.fromhex(f['pixels']))if v};out={}
 for off in(c,-c):
  for y in range(height):
   sy=((y*s+bias)>>8)if s!=256 else y
   row=pix[sy*32:(sy+1)*32];xs=min(x for x,v in enumerate(row)if v);xe=max(x for x,v in enumerate(row)if v)+1
   left=(xs-16)*256//s;right=(xe-16)*256//s
   for x in range(right-left):
    sx=xs+((x*s+((left*s)&255))>>8);
    if sx>=32:print("OVERRUN",s,y,sy,x,xs,xe,left,right,sx);raise SystemExit
    v=row[sx]
    if v:out[off+left+x,top+y]=v
 bad=sum(out.get(k,0)!=expected.get(k,0)for k in out.keys()|expected.keys())
 if bad:fail.append((s,bad,len(out),len(expected)))
print('FAILS',len(fail),fail[:20])
