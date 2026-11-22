from pathlib import Path
import sys,ctypes as C,os
sys.path.insert(0,'tools');import test_sound as e
R=Path.cwd();e.test_rom=lambda:(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();c=e.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1);s=(R/'exports/World Entrance/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(s),len(s));c.run(2);c.save_frame('world-original-full-frame.png');print('saved',flush=True);os._exit(0)
