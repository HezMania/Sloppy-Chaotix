import ctypes as C,struct,json,os
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1];rom=bytearray((R.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes())
for a in (0x893010,0x892B3E,0x8AB222):rom[a-0x880000:a-0x880000+2]=bytes.fromhex('4e75')
em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
s=(R/'TEMPfolder/reference-kai-entry.state').read_bytes();c.dll.retro_unserialize(C.create_string_buffer(s),len(s))
f=c.word(0xE02C)
while f and c.word(f+6)!=0x80:f=c.word(f)
assert f
c.word(f+4,0x80);c.word(f+0x10,0);c.word(f+0x12,0x571);c.word(f+0x20,0x2000);c.word(f+8,c.word(0xDFEC)+160);c.word(f+12,c.word(0xDFEE)+112)
c.run(3)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);c.dll.retro_serialize(b,n);p=12
while p+5<n:
 k,z=struct.unpack_from('<BI',b.raw,p);p+=5
 if k==36:raw=b.raw[p:p+z];break
 p+=z
r=bytearray(len(raw));r[::2]=raw[1::2];r[1::2]=raw[::2]
base=int.from_bytes(r[0x3864:0x3868],'big')&0x3ffff;head=int.from_bytes(r[0x3860:0x3864],'big')&0x3ffff
rows=[]
for i in range(1,100):
 a=base+i*14;color,age,L,A,B,angle,x,y=struct.unpack_from('>BBBbbBhh',r,a+4)
 if color:rows.append(dict(color=color,age=age,L=L,A=A,B=B,angle=angle,x=x,y=y))
(R/'TEMPfolder/source-dissolve-particles.json').write_text(json.dumps(dict(base=hex(base),head=hex(head),rows=rows),indent=2));print(json.dumps(rows[:20],indent=2),flush=True);os._exit(0)
