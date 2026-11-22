import ctypes as C,struct,json,os
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1]
rom=bytearray((R.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes())
for a in (0x893010,0x892B3E,0x8AB222):rom[a-0x880000:a-0x880000+2]=bytes.fromhex('4e75')
em.test_rom=lambda:bytes(rom);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');s=bytearray((R/'TEMPfolder/reference-kai-entry.state').read_bytes());p=12
while p+5<len(s):
 k,n=struct.unpack_from('<BI',s,p);p+=5
 if k==36:ramoff=p;break
 p+=n
code=(R/'TEMPfolder/dissolve-native-ref.bin').read_bytes()
for i,v in enumerate(code):s[ramoff+((0x4050+i)^1)]=v
c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),len(s));c.run(6)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);c.dll.retro_serialize(b,n);raw=b.raw[ramoff:ramoff+262144];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
a=ram[0x3E800:0x3E8E0];z=ram[0x3E900:0x3E9E0];rng1=struct.unpack_from('>32I',ram,0x3E100);rng2=struct.unpack_from('>32I',ram,0x3E180)
r=dict(initial_state_exact=a==z,original_state_head=a[:20].hex(),native_state_head=z[:20].hex(),random_values=32,matching_random_values=sum(x==y for x,y in zip(rng1,rng2)),first_original=list(rng1[:5]),first_native=list(rng2[:5]))
(R/'32x/generated/boss-dissolve-original-rng.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2),flush=True);assert a==z and rng1==rng2;os._exit(0)
