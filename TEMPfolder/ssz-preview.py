import sys
sys.path.insert(0,'tools')
import test_sound as em
from pathlib import Path
root=Path.cwd()
em.test_rom=lambda:(root/'sonic-engine.32x').read_bytes()
c=em.Core(root/'tools/32x/picodrive_libretro.dll',region='auto')
c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
for stage in range(5):
 c.word(0xfe10,0x300+stage);c.word(0xff90,2);c.word(0xfe02,1);c.run(600)
 c.save_frame('ssz-stage%d-day.png'%(stage+1))
 (root/'32x/generated'/('ssz-stage%d-day.png'%(stage+1))).write_bytes((em.OUT/('ssz-stage%d-day.png'%(stage+1))).read_bytes())
