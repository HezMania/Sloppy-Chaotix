import sys,os,ctypes as C,struct,re,json
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
ROOT=Path.cwd();ref=ROOT.parent/'chaotix-master';rom=(ref/'out/chaotix.32x').read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1000)
for a,v in((0xdff2,4),(0xdff4,5),(0xdff6,2),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18)):c.word(a,v)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);raw=bytearray(b.raw);listing=(ref/'out/chaotix.lst').read_text(errors='replace');loop=int(re.search(r'^([0-9A-F]{8})[^\n]*\bGameLoop:',listing,re.M)[1],16);struct.pack_into('<II',raw,81,loop,0x2300);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),n);c.run(960);out=ROOT/'exports/Egg Barrier';out.mkdir(exist_ok=True);rows=[]

for tick in range(1800):
 if tick<480:
  for ptr in(0xe034,0xe036):
   a=c.word(ptr)
   for off,val in((8,3900),(10,0),(12,170),(14,0),(24,0),(26,0),(28,0),(30,0)):c.word(a+off,val)
 c.run(1)
 if tick in(240,479,600,900,1200,1500,1799):
  p=out/f'reference-{tick}.png';c.save_frame(str(p));c.dll.retro_serialize(b,n);p.with_suffix('.state').write_bytes(b.raw)
  print(tick,hex(c.word(0xfbc0)),hex(c.word(0xc1de)),hex(c.word(0xc1ee)),flush=True)
sys.stdout.flush();os._exit(0)
