from pathlib import Path
import json,struct,collections
r=Path.cwd();height=(r/'collide/Collision Array (Normal).bin').read_bytes();angles=(r/'collide/Angle Map.bin').read_bytes();out=[]
for n in range(1,6):
 stem=f'CTTZ{n}-MD';chunks=(r/f'map128/{stem} Full.bin').read_bytes();layout=(r/f'levels/{stem.lower()}.bin').read_bytes();indices=(r/f'collide/{stem} Primary.bin').read_bytes();w,_,h,_=struct.unpack_from('>4H',layout);points=[]
 for cy in range(h):
  p=struct.unpack_from('>H',layout,8+cy*4)[0]-0x8000
  for cx in range(w):
   chunk=layout[p+cx]
   for j,(word,)in enumerate(struct.iter_unpack('>H',chunks[chunk*128:(chunk+1)*128])):
    col=indices[word&1023];angle=angles[col]
    if not(word&0x1000)or angle in(0,255)or not(0<angle<48 or 208<angle<255):continue
    x=cx*128+j%8*16+8;local=7 if word&1024 else 8;value=height[col*16+local]
    if not 1<=value<=16:continue
    y=cy*128+j//8*16+16-value
    points.append((x,y,angle,word))
 out.append(dict(stage=n,curves=points))
(r/'TEMPfolder/cttz-curves.json').write_text(json.dumps(out));print([(v['stage'],len(v['curves']),v['curves'][:8])for v in out])
