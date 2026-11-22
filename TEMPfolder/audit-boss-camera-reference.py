import sys,ctypes as C,re,struct,json,os
sys.path.insert(0,'tools')
import test_sound as em
from pathlib import Path
r=Path.cwd();ref=r.parent/'chaotix-master';rom=(ref/'out/chaotix.32x').read_bytes();listing=(ref/'out/chaotix.lst').read_text(errors='replace')
def sym(n):
 m=re.search(r'^([0-9A-F]{8}) (?:=([0-9A-F]+) )?[^\n]*\b'+n+r'(?:\s|:)',listing,re.M)
 return int(m[2]or m[1],16)
a=int(sys.argv[1]);x=int(sys.argv[2],0);y=int(sys.argv[3],0)
em.test_rom=lambda:rom;c=em.Core(r/'tools/32x/picodrive_libretro.dll');c.run(1000)
for p,v in [(0xdff2,a),(0xdff4,5),(0xdff6,2),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18)]:c.word(p,v)
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);c.dll.retro_serialize(buffer,size);state=bytearray(buffer.raw);struct.pack_into('<I',state,81,sym('GameLoop'));struct.pack_into('<I',state,85,0x2300);c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size);c.run(960)
print('ENTRY',c.word(0xe034),c.word(0xc1de),c.word(0xc1ee),flush=True)
for ptr in (c.word(0xe034),c.word(0xe036)):
 q=ptr
 for _ in range(3):
  if not q:break
  c.word(q+8,x);c.word(q+12,y);c.word(q+0x18,0);c.word(q+0x1a,0);c.word(q+0x1c,0);c.word(q+0x1e,0);q=c.word(q+0x3a)
rows=[]
for i in range(2000):
 c.run(1)
 if i%100==0:
  rows.append(dict(t=i,cam=[c.word(0xc1de),c.word(0xc1ee)],bounds=[c.word(z)for z in(0xc1e6,0xc1e8,0xc1ea,0xc1ec)],p=[c.word(c.word(0xe034)+8),c.word(c.word(0xe034)+12)],root=c.word(0xfbc0)))
print(json.dumps(rows),flush=True)
c.save_frame(str(r/f'TEMPfolder/boss-reference-camera-{a}.png'))
(r/f'TEMPfolder/boss-reference-camera-{a}.json').write_text(json.dumps(rows,indent=2))
sys.stdout.flush();os._exit(0)
