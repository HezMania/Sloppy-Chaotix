import ctypes as C,json,struct,os
from pathlib import Path
import test_sound as e
R=Path(__file__).resolve().parents[1];O=R/'exports/World Entrance';rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();e.test_rom=lambda:rom
c=e.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1);s=(O/'chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(s),len(s));n=c.dll.retro_serialize_size();b=C.create_string_buffer(n)
def lng(a,v):c.word(a,v>>16);c.word(a+2,v)
def chunks():
 assert c.dll.retro_serialize(b,n);raw=b.raw;p=12;out={}
 while p+5<len(raw):
  k,z=struct.unpack_from('<BI',raw,p);p+=5;out[k]=raw[p:p+z];p+=z
 return out
obj=0xad08
for a in(0xe028,0xe02a,0xe02e):c.word(a,0)
c.word(0xe02c,obj)
for a in range(obj,obj+64):c.byte(a,0)
c.word(obj+2,0xe02c);c.word(obj+4,0x8080);c.word(obj+6,0x7c);lng(obj+0x10,93);c.word(obj+0x22,0x2010)
out=[]
lng(obj+0x10,0x305);c.word(obj+8,c.word(0xdfe8)+116);c.word(obj+12,c.word(0xdfea)+112)
for winding in(0,):
 for x,y,a in((0,0,0x30),(320,0,0x34),(320,224,0x38),(0,224,0x3c))if not winding else((100,60,0x30),(100,180,0x34),(132,180,0x38),(132,60,0x3c)):c.word(obj+a,x);c.word(obj+a+2,y)
 for color in(2,3):
  c.word(obj+0x20,(color<<8)|3);c.run(12);ch=chunks();raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];base=(struct.unpack_from('<H',ch[32],0x4a)[0]&1)*131072;points={}
  for y in range(224):
   row=base+struct.unpack_from('>H',fb,base+y*2)[0]*2
   for x in range(320):
    v=fb[row+x]
    if v:points[x,y]=v
  f=dict(color=color,winding=winding,count=len(points),values=sorted(set(points.values())),pixels=bytes(points.get((x,y),0)for y in range(224)for x in range(320)).hex());out.append(f);print({k:v for k,v in f.items()if k!='pixels'},flush=True)
(O/'source-roulette-flash-probes.json').write_text(json.dumps(out,indent=2));os._exit(0)
