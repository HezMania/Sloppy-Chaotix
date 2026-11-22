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
f=json.loads((O/'sprites.json').read_text())['banks']['93'][0];src=bytes.fromhex(f['pixels']);out=[]
for style in(0,4,0x8000,0x8004):
 c.word(obj+0x20,style);c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+112);c.run(8);ch=chunks();raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];pairs={}
 for y in range(f['height']):
  yy=112+f['y']+y;row=struct.unpack_from('>H',fb,yy*2)[0]*2
  for x in range(f['width']):
   a=src[y*f['width']+x];v=fb[row+160+f['x']+x]
   if a:pairs.setdefault(a,set()).add(v)
 out.append(dict(style=style,pairs={str(k):sorted(v)for k,v in pairs.items()}));print(out[-1],flush=True)
(O/'source-style-palette-probe.json').write_text(json.dumps(out,indent=2));os._exit(0)
