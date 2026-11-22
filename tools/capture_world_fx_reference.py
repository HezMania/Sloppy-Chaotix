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
for compound in(0x9beb86,0x9beb8e):
 lng(obj+0x10,0x02000000|compound)
 for sx,sy in((0x7fff,0x7fff),(256,256),(256,512),(128,256),(384,128),(128,512),(192,384)):
  c.word(obj+0x20,0x5800);c.word(obj+0x3c,sx);c.word(obj+0x3e,sy);c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+200);c.run(32);ch=chunks();raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];planes=[]
  for bank in(0,1):
   pixels={};base=bank*131072
   for y in range(224):
    row=struct.unpack_from('>H',fb,base+y*2)[0]*2
    for x in range(320):
     v=fb[base+row+x]
     if v:pixels[x-160,y-200]=v
   planes.append(pixels)
  display=struct.unpack_from('<H',ch[32],0x4a)[0]&1;pixels=planes[display]
  f=dict(compound=compound,inverse_x=sx,inverse_y=sy)
  if pixels:
   l=min(x for x,y in pixels);r=max(x for x,y in pixels)+1;u=min(y for x,y in pixels);d=max(y for x,y in pixels)+1
   f.update(x=l,y=u,width=r-l,height=d-u,pixels=bytes(pixels.get((x,y),0)for y in range(u,d)for x in range(l,r)).hex())
  else:f.update(x=0,y=0,width=0,height=0,pixels='')
  out.append(f);print({k:v for k,v in f.items()if k!='pixels'},flush=True)
(O/'source-fx-scale-probes.json').write_text(json.dumps(out,indent=2));os._exit(0)


