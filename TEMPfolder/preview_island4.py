from pathlib import Path
import sys
sys.path.insert(0,'tools');import test_sound as em
R=Path.cwd();em.test_rom=lambda:(R/'TEMPfolder/island-release4.32x').read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
for a in range(5):
 c.word(0xfe10,0x700+a);c.word(0xfe02,1);c.run(480);c.save_frame(str(R/f'exports/Isolated Island/preview-{a+1}.png'));print(a,c.word(0xfe10),c.word(0xffde),c.word(0xd010),c.word(0xd014),flush=True)
