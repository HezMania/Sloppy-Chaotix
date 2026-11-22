import sys
sys.path.insert(0,'tools')
from pathlib import Path
import test_sound as em
root=Path.cwd();em.test_rom=lambda:(root/'TEMPfolder/aa-engine.32x').read_bytes()
c=em.Core(root/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
for n in range(5):
 c.word(0xfe10,0x400+n);c.word(0xff98,2);c.word(0xfe02,1);c.run(600)
 c.save_frame(f'aa-preview{n+1}.png');(root/f'32x/generated/aa-preview{n+1}.png').write_bytes((em.OUT/f'aa-preview{n+1}.png').read_bytes())
