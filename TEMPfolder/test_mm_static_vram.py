import os,sys,ctypes as C,struct,json
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'sonic-engine.32x'),ENGINE_TEST_LISTING=str(r/'sonic32x.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-release40-sh2.lst'))
import test_mm_32x as t
from build_32x_sonic import nemesis
c=t.core('auto',1,0,2);c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n);p=12;b=buf.raw
while p+5<len(b):
 k,z=struct.unpack_from('<BI',b,p);p+=5
 if k==3:
  raw=b[p:p+z];v=bytearray(z);v[::2]=raw[1::2];v[1::2]=raw[::2];break
 p+=z
art=nemesis(Path('artnem/MM Shared Terrain.bin').read_bytes())+nemesis(Path('artnem/MM1-MD Runtime Terrain.bin').read_bytes());bad=[i//32 for i in range(49*32,len(art),32)if art[i:i+32]!=v[i:i+32]]
print('STATIC VDP MISMATCH',len(bad),'/',len(art)//32, bad[:150],flush=True);Path('TEMPfolder/mm40-actual-vram.bin').write_bytes(v);Path('TEMPfolder/mm40-expected-vram-art.bin').write_bytes(art);os._exit(0)
