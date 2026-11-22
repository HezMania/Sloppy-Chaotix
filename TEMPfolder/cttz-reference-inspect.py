import sys,ctypes as C
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as e
r=Path.cwd();e.test_rom=lambda:(r.parent/'chaotix-master/out/chaotix.32x').read_bytes();c=e.Core(r/'tools/32x/picodrive_libretro.dll');c.run(1);blob=(r/'exports/Chaotix Techno Tower/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(blob),len(blob));print('heads',[(hex(a),hex(c.word(a)))for a in range(0xe028,0xe03c,2)]);print('cameras',[(hex(a),hex(c.word(a)))for a in(0xc1de,0xc1f4,0xdfe8,0xdfea)]);sys.stdout.flush();__import__('os')._exit(0)
