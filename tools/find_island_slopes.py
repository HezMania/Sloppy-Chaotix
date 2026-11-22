"""Find original solid Island slopes with a real flat approach for movement checks."""
import json,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def main():
 chunks=(R/'map128/Island Shared Full.bin').read_bytes();col=(R/'collide/Island Primary.bin').read_bytes();heights=(R/'collide/Collision Array (Normal).bin').read_bytes();angles=(R/'collide/Angle Map.bin').read_bytes();meta=json.loads((R/'levels/island-import.json').read_text())['levels'];result={}
 for n in range(1,6):
  data=(R/f'levels/island{n}-md.bin').read_bytes();w,_,h,_=struct.unpack_from('>4H',data);bounds=meta[(n-1)*2]['bounds'];floor={};curves=[]
  for cy in range(h):
   row=struct.unpack_from('>H',data,8+cy*4)[0]-0x8000
   for cx in range(w):
    chunk=data[row+cx]
    for by in range(8):
     for bx in range(8):
      word=struct.unpack_from('>H',chunks,chunk*128+(by*8+bx)*2)[0]
      if not word&0x1000 or word&0x800:continue
      profile=col[word&1023];a=angles[profile];a=(-a)&255 if word&0x400 else a
      for px in range(16):
       x=cx*128+bx*16+px;v=heights[profile*16+(15-px if word&0x400 else px)]
       if not 0<v<=16:continue
       y=cy*128+by*16+16-v-19;floor[x,y]=(a,profile)
       if a not in(0,255)and min(a,256-a)<64 and px==8:curves.append((x,y,a))
  candidates=[]
  for x,y,a in curves:
   if not bounds[5]+96<=x<=bounds[4]+160:continue
   for dx in(-48,48):
    near=[(yy,aa)for(xx,yy),(aa,_)in floor.items()if xx==x+dx and abs(yy-y)<40 and aa in(0,255)]
    if not near:continue
    yy=min(near,key=lambda v:abs(v[0]-y))[0]
    count=sum(any((xx,yyy)in floor for yyy in range(y-64,y+65))for xx in range(x-64,x+65,8))
    if count<15:continue
    candidates.append(dict(spawn=[x+dx,yy],curve=[x,y,a],coverage=count))
  # Retain spaced source sites; native gameplay will confirm these candidates.
  chosen=[]
  for c in sorted(candidates,key=lambda v:(-v['coverage'],v['spawn'][1])):
   if all(abs(c['spawn'][0]-v['spawn'][0])>96 or abs(c['spawn'][1]-v['spawn'][1])>96 for v in chosen):chosen.append(c)
   if len(chosen)==12:break
  result[str(n)]=chosen;print(n,chosen[:4])
 out=R/'exports/Isolated Island/source-slope-sites.json';out.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
