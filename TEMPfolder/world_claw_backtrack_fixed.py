import sys,os
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,'tools');import test_sound as em
from test_32x_sonic import address
from mm_busy_fixture import seed_grounded_spawn
address=lru_cache(None)(address);p=Path('TEMPfolder/world-lifetime-probe.32x').resolve();os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/world-release6.lst').resolve());em.test_rom=lambda:p.read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve());c.run(720);c.word(0xFF84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480);c.word(0xF700,1552);seed_grounded_spawn(c,1712,168);c.run(30)
def ptr(a):return c.word(a)<<16|c.word(a+2)
slots=range(0xD940,0xF500,74);types=[address(s)for s in('World_ClawTop','World_ClawCord','World_ClawFollower','World_ClawArrow')];direction=-1;turns=0
for frame in range(1800):
 c.buttons.clear();c.buttons.add(6 if direction<0 else 7);c.run(1)
 x=c.word(0xD010)
 if direction<0 and x<1150:direction=1;turns+=1;print('TurnLeft',frame,x,[sum(ptr(a)==t for a in slots)for t in types],flush=True)
 if direction>0 and x>1900:direction=-1;turns+=1;print('TurnRight',frame,x,[sum(ptr(a)==t for a in slots)for t in types],flush=True)
 if c.byte(0xD005)!=2 or c.byte(0xF600)!=12:print('Stopped',frame,x,c.word(0xD014),c.byte(0xD005),flush=True);break
 if turns>=8:break
print('End',turns,[sum(ptr(a)==t for a in slots)for t in types],flush=True);os._exit(0)

