import sys
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
em.test_rom=lambda:Path('sonic-engine.32x').read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve(),region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
for a in range(5):
 c.word(0xfe10,0x200+a);c.word(0xfe02,1);c.run(480)
 raw=Path(f'map128/BBZ{a+1 if a else ""}.bin').read_bytes();diff=sum(c.byte(i)!=v for i,v in enumerate(raw));print(a,diff,flush=True)
