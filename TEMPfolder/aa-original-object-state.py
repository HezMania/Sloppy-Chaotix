import sys,ctypes as C,os
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
em.test_rom=lambda:Path('../chaotix-master/out/chaotix.32x').read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(2);state=Path('exports/Amazing Arena/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state))
print('p1',hex(c.word(0xe034)),'cam',c.word(0xdfe8),c.word(0xdfea))
print([(hex(a),hex(c.word(a)),hex(c.word(a+6)),c.word(a+8),c.word(a+12),hex(c.word(a+0x28))) for a in range(0xad08,0xc108,64) if c.word(a)&0x8000])
sys.stdout.flush();os._exit(0)
