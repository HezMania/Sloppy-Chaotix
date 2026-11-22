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
obj2=obj+64
for a in range(obj2,obj2+64):c.byte(a,0)
c.word(obj,obj2);c.word(obj2+2,obj);c.word(obj2,0);c.word(0xe02e,0);c.word(obj2+6,0x7c);lng(obj+0x10,92);c.word(obj+0x20,0);lng(obj2+0x10,0x300);c.word(obj2+0x20,0x0203)
for o in(obj,obj2):c.word(o+8,c.word(0xdfe8)+116);c.word(o+12,c.word(0xdfea)+112)
for x,y,a in((100,60,0x30),(132,60,0x34),(132,180,0x38),(100,180,0x3c)):c.word(obj2+a,x);c.word(obj2+a+2,y)
for flags in((0x1080,0),(0x1080,0x2080),(0x2080,0x1080),(0x8080,0x2080),(0x2080,0x8080)):
 c.word(obj+4,flags[0]);c.word(obj2+4,flags[1]);c.run(12);ch=chunks();raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];base=(struct.unpack_from('<H',ch[32],0x4a)[0]&1)*131072;inside=outside=0;mid=[]
 for y in range(92,132):
  row=base+struct.unpack_from('>H',fb,base+y*2)[0]*2
  for x in range(80,152):
   v=fb[row+x]
   if v:
    if 100<=x<132:inside+=1
    else:outside+=1
  if y==112:mid=list(fb[row+80:row+152])
 f=dict(rawflags=flags[0],panelFlags=flags[1],inside=inside,outside=outside,midline=mid);out.append(f);print(f,flush=True)
(O/'source-polygon-mask-probe.json').write_text(json.dumps(out,indent=2));os._exit(0)
