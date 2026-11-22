import ctypes as C,struct,json,os
from pathlib import Path
import test_sound as em
from boss_dissolve_geometry import pack,position
R=Path(__file__).resolve().parents[1];rom=bytearray((R.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes())
for a in (0x893010,0x892B3E,0x8AB222):rom[a-0x880000:a-0x880000+2]=bytes.fromhex('4e75')
em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');s=bytearray((R/'TEMPfolder/reference-kai-entry.state').read_bytes());p=12
while p+5<len(s):
 k,n=struct.unpack_from('<BI',s,p);p+=5
 if k==36:ro=p;break
 p+=n
def put(a,b):
 for i,v in enumerate(b):s[ro+((a+i)^1)]=v
put(0x4050,(R/'TEMPfolder/dissolve-inline-position.bin').read_bytes())
put(0x3860,struct.pack('>2I',0x0600632C,0x06006310));put(0x6310,struct.pack('>2h',28,14));put(0x631E,struct.pack('>2h',0,28));put(0x632C,struct.pack('>2h',14,0))
put(0x3844,struct.pack('>4h',0,319,0,223));put(0x3E200,struct.pack('>5I',0,0,0,0x06003948,0x0603E300));put(0x3E300,(R/'32x/generated/boss-dissolve-tables.bin').read_bytes()[:512])
binary=(R.parent/'chaotix-master/src/mars/sh2_program.bin').read_bytes();sine=struct.unpack_from('>256h',binary,0x3948)
cases=[]
for A,L,angle,t in ((A,L,angle,t)for A in(0,3,7)for L in(32,60,95)for angle in(0,64,128,201)for t in(0,1,L//2,L)):
 dx,dy=position(0,0,angle,t,L,A,sine);x,y=160-dx,112-dy
 put(0x631E+4,struct.pack('>BBBbbBhh',250,t,L,A,-(64*A//L),angle,x,y))
 put(0x3E700,pack(x,y,250,angle,t,L,A));put(0x3E600,bytes.fromhex('bbbbccccbbbbccccbbbbccccbbbbcccc'))
 c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),len(s));c.run(2)
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);c.dll.retro_serialize(b,n);raw=b.raw[ro:ro+262144];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
 original=struct.unpack_from('>2i',ram,0x3E600);native=struct.unpack_from('>2i',ram,0x3E608);extrema=struct.unpack_from('>4I',ram,0x3E610)
 cases.append(dict(A=A,L=L,angle=angle,age=t,original=original,native=native,match=native==(160,112)and extrema==(0x1111,0x2222,0x3333,0x4444)))
errors=[v for v in cases if not v['match']];r=dict(cases=len(cases),matching_positions=len(cases)-len(errors),first_differences=errors[:6]);(R/'32x/generated/boss-dissolve-inline-position.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2),flush=True);assert not errors;os._exit(0)
