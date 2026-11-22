from pathlib import Path
import sys,os
sys.path.insert(0,'tools');import test_sound as e
r=Path.cwd();e.test_rom=lambda:Path(sys.argv[1]).read_bytes();c=e.Core(r/'tools/32x/picodrive_libretro.dll');c.run(720);print('BOOTPASS',sys.argv[1],hex(c.byte(0xf600)),flush=True);os._exit(0)
