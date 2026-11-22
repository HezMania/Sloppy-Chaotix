from pathlib import Path
import sys,os,json
sys.path.insert(0,str(Path.cwd()/'tools'))
import test_sound as em
from test_32x_sonic import address
p=Path(sys.argv[1]);em.test_rom=lambda:p.read_bytes();c=em.Core(Path.cwd()/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff84,1);c.word(0xff86,2);c.word(0xfe10,0x200);c.word(0xfe02,1);c.run(480)
Path('TEMPfolder/'+sys.argv[2]+'-ram.bin').write_bytes(bytes(c.byte(i)for i in range(65536)))
actors=[]
for i in range(128):
 a=0xd000+i*74
 if c.word(a)or c.word(a+2):actors.append({'slot':i,'x':c.word(a+16),'y':c.word(a+20),'frame':c.byte(a+34),'routine':c.byte(a+5),'status':c.byte(a+42),'angle':c.byte(a+38),'coltype':c.byte(a+37)})
Path('TEMPfolder/'+sys.argv[2]+'-actors.json').write_text(json.dumps(actors,indent=2))
os._exit(0)
