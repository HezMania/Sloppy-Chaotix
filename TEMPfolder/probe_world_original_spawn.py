import ctypes as C,struct,sys,os
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
r=Path('.').resolve();em.test_rom=lambda:(r.parent/'chaotix-master/out/chaotix.32x').read_bytes();c=em.Core(r/'tools/32x/picodrive_libretro.dll');c.run(1);b=(r/'exports/World Entrance/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(b),len(b));print('cam',c.word(0xc1de),'bg',c.word(0xc21e),'players',c.word(0xdff0), 'acc',[hex((c.word(0xc25e+i*4)<<16)|c.word(0xc260+i*4))for i in range(11)]);sys.stdout.flush();os._exit(0)
