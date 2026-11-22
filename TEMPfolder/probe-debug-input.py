import os,sys
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
p=Path('TEMPfolder/debug-nav2.32x');em.test_rom=lambda:p.read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
for b in(0,1,8):
 c.buttons.update((5,b));c.run(2);print(b,hex(c.byte(0xf604)),flush=True);c.buttons.clear();c.run(2)
os._exit(0)
