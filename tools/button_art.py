"""Supplied button pixels, resident in each affected object's existing bank."""
import json,struct
from pathlib import Path
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1]
def shared_palette():
 out=ROOT/'32x/generated';pal=struct.unpack('>256H',(out/'ttz-palette.bin').read_bytes());slots=json.loads((out/'object-frame-report.json').read_text())['palette_slots']
 return {i:pal[i]for i in slots}
def frames(palette=None):
 palette=shared_palette()if palette is None else palette
 lookup={rgb:slot for slot,rgb in reversed(list(palette.items()))};images=[]
 for file,left,top,w,h,x,y in [('Buttons Floor.png',0,0,32,16,-16,-16),('Buttons Floor.png',32,6,32,10,-16,-10),('Buttons Wall.png',0,0,16,32,0,-16),('Buttons Wall.png',32,0,10,32,0,-16)]:
  sheet=png_pixels(ROOT/'artunc/Objects32X'/file,alpha=True)[2];raw=[]
  for row in sheet[top:top+h]:
   for r,g,b,a in row[left:left+w]:
    if not a:raw.append(0);continue
    color=0x8000|sum(((v*31+127)//255)<<s for v,s in zip((r,g,b),(0,5,10)))
    assert color in lookup,('Button color needs explicit palette ownership',hex(color))
    raw.append(lookup[color])
  images.append(dict(x=x,y=y,width=w,height=h,pixels=bytes(raw).hex()))
 return images
def apply(contract,zone):
 images=frames();names=contract['names'];models=contract['models'];bank=1999 if zone=='mm'else 2001
 if zone=='island':
  images=[dict(f,y=f['y']+8)for f in images]
  targets=[('ISL_Frame_F4_',0,0),('ISL_Frame_FC_',0,0)]
 else:
  prefix='AA'if zone=='aa'else'MM'if zone=='mm'else'CTTZ'
  targets=[(f'{prefix}_Frame_{kind}_',image,flip)for kind,image,flip in [('148',0,0),('14C',0,2),('150',2,0),('154',2,1)]]
  if zone=='mm':targets += [('MM_Frame_234_',0,0)]
  if zone=='aa':targets += [(f'AA_Frame_{kind}_',image,flip)for kind,image,flip in [('23C',0,0),('240',0,2),('244',2,0),('248',2,1)]]
 for prefix,image,flip in targets:
  for pose in range(2):models[names[prefix+str(pose)]]=([(bank,image+pose,0,0,flip)],256)
 contract['source']['banks'][str(bank)]=images
 return bank
