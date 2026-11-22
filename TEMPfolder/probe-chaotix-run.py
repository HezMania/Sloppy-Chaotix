import sys,os,ctypes as C,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
rom=Path('TEMPfolder')/(sys.argv[1]+'.32x');em.test_rom=lambda:rom.read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(240);print('Menu',hex(c.word(0xdfde)),flush=True);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(600)
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
for i in range(18):
 c.buttons={7} if i<12 else set()
 if i in(3,7,10,14):c.buttons.add(8)
 c.run(60);p=c.word(0xe034);q=c.word(0xe036);assert c.dll.retro_serialize(buf,size)
 print(i,hex(c.word(0xdfde)),hex(struct.unpack_from('<I',buf.raw,81)[0]),hex(c.word(0xe004)),[[c.word(a+8),c.word(a+12),hex(c.word(a+0x24)),c.word(a+0x14),c.word(a+0x16)]for a in(p,q)],flush=True)
os._exit(0)
