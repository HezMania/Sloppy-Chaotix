"""Reconstruct exact original UV sampling axes from independent SH2 probes.

Run capture_cttz_d8_reference.py --all-flips and capture_cttz_d8_uv.py x/y
against the read-only original snapshot first. This does not render with engine
code or assume that duplicate RGB colors identify source texel coordinates.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'exports/Chaotix Techno Tower'
xp=json.loads((OUT/'d8-uv-probe-x.json').read_text())['frames'];yp=json.loads((OUT/'d8-uv-probe-y.json').read_text())['frames'];refs=json.loads((OUT/'d8-original-scales-flips.json').read_text())['frames'];tile=bytes.fromhex(json.loads((OUT/'sprites.json').read_text())['banks']['40'][34]['pixels']);maps=[]
for x,y in zip(xp,yp):
 uv=[(b-1)*32+a-1 if a else -1 for a,b in zip(bytes.fromhex(x['pixels']),bytes.fromhex(y['pixels']))]
 f=next(f for f in refs if f['inverse']==x['inverse']and f['flip']==x['flip'])
 assert bytes(tile[i]if i>=0 else 0 for i in uv).hex()==f['pixels']
 maps.append({k:x[k]for k in('inverse','flip','x','y','width','height')}|{'uv':uv})
axes=[]
for inverse in range(256,497,2):
 c=4096//inverse;h=2*c+1;bias=4095-c*inverse;axis=[(i*inverse+bias)>>8 for i in range(h)]
 if inverse>256 and inverse%32==0:
  f=next(f for f in maps if f['inverse']==inverse and not f['flip'])
  axis=[next(v//32 for v in f['uv'][y*f['width']:(y+1)*f['width']]if v>=0)for y in range(h)]
 if inverse==256:axis=list(range(32));h=32
 axes.append(axis)
 for flip in range(4):
  top=-c-1 if inverse>256 else -16;pixels={}
  for dx in(c,-c):
   for y,sy in enumerate(axis):
    if flip&2:sy=31-sy
    for x,sx in enumerate(axis):
     v=tile[sy*32+sx];xx=dx+top+x
     if flip&1:xx=-xx-1
     if v:pixels[xx,top+y]=v
  f=next(f for f in refs if f['inverse']==inverse and f['flip']==flip)
  expected={(f['x']+i%f['width'],f['y']+i//f['width']):v for i,v in enumerate(bytes.fromhex(f['pixels']))if v}
  assert pixels==expected,(inverse,flip)
(OUT/'d8-exact-uv-maps.json').write_text(json.dumps(maps,separators=(',',':'))+'\n');(OUT/'d8-sampling-axes.json').write_text(json.dumps(axes,separators=(',',':'))+'\n')
print('PASS 484 exact original images; deduplicated axes',sum(map(len,{bytes(a)for a in axes})),'bytes')
