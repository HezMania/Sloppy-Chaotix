from pathlib import Path
import json
r=Path.cwd();source=bytes.fromhex(json.loads((r/'exports/Chaotix Techno Tower/sprites.json').read_text())['banks']['40'][34]['pixels']);frames=json.loads((r/'exports/Chaotix Techno Tower/d8-original-scales.json').read_text())['frames'];fit=[];bad=[]
for f in frames:
 s=f['inverse'];c=4096//s;left=f['y'];h=f['height'];width=f['width'];raw=bytes.fromhex(f['pixels']);want=tuple(raw[y*width:y*width+2*c]for y in range(h));options={}
 for bias in range(s):
  mp=tuple((x*s+bias)>>8 for x in range(h))
  if max(mp)<32:options.setdefault(mp,bias)
 found=[]
 for xm,xb in options.items():
  templates=[];valid=True
  for sy in range(32):
   row=source[sy*32:(sy+1)*32];xs=min(x for x,v in enumerate(row)if v);xe=max(x for x,v in enumerate(row)if v)+1;dl=(xs-16)*256//s;dr=(xe-16)*256//s;dst=bytearray(h)
   for x in range(dr-dl):
    sx=xs+((x*s+xb)>>8)
    if sx>=xe:valid=False;break
    dst[dl-left+x]=row[sx]
   if not valid:break
   templates.append(bytes(dst[:2*c]))
  if not valid:continue
  for ym,yb in options.items():
   if tuple(templates[sy]for sy in ym)==want:found.append((xb,yb))
 if not found:bad.append(s)
 else:fit.append(dict(inverse=s,x_bias=found[0][0],y_bias=found[0][1],x_center=c,y_top=left,size=h,options=len(found)))
print('MATCHED',len(fit),'BAD',bad);print(fit[:8]);(r/'exports/Chaotix Techno Tower/d8-sampling-fit.json').write_text(json.dumps(fit,indent=2)+'\n')
