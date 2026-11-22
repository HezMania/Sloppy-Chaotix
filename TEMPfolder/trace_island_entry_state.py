from pathlib import Path
import sys,ctypes as C,struct
sys.path.insert(0,'tools');import test_sound as em
em.test_rom=lambda:Path('TEMPfolder/island-release2.32x').read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve(),region='auto');c.run(720);c.word(0xff84,3);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);print('LEGACYdone',flush=True);c.word(0xfe10,0x700);c.word(0xfe02,1)
for frame in range(480):
 print('frame',frame,'gamemode',c.byte(0xf600),'native',c.word(0xfe04),'stage',hex(c.word(0xfe10)),'player',hex(c.word(0xd010)),hex(c.word(0xd014)),'marker',hex(c.word(0xf584)),flush=True)
 if frame==209:
  c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();b=C.create_string_buffer(size);assert c.dll.retro_serialize(b,size);Path('TEMPfolder/island2-before-abort.state').write_bytes(b.raw)
  print('STATE',hex(struct.unpack_from('<I',b.raw,81)[0]),'SP',hex(struct.unpack_from('<I',b.raw,77)[0]),flush=True)
 c.run(1)

