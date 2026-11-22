import sys,os,ctypes as C,json
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
r=Path.cwd();em.test_rom=lambda:(r.parent/'chaotix-master/out/chaotix.32x').read_bytes();c=em.Core(r/'tools/32x/picodrive_libretro.dll');c.run(1)
b=(r/'exports/Egg Barrier/reference-1200.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(b),len(b))
seen=set()
for i in range(6000):
 for p in(0xe034,0xe036):
  a=c.word(p);
  for off,v in ((8,3830),(10,0),(12,200),(14,0),(24,0),(26,0),(28,0),(30,0)):c.word(a+off,v)
 c.run(1);root=c.word(0xfbc0)
 if root:
  phase=c.byte(root+0x25)
  if phase not in seen:
   seen.add(phase);c.save_frame(str(r/f'exports/Egg Barrier/reference-phase-{phase:02x}.png'));print(i,phase,flush=True)
  if phase==0x28:
   for a in range(0xc400,0xd800,64):
    if c.byte(a+0x24) in (6,8,18):print(hex(a),c.byte(a+0x24),[c.word(a+x)for x in range(0x30,0x40,2)],flush=True)
   c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();bb=C.create_string_buffer(n);c.dll.retro_serialize(bb,n);(r/'TEMPfolder/egg-reference-opening.state').write_bytes(bb.raw)
   break
sys.stdout.flush();os._exit(0)
