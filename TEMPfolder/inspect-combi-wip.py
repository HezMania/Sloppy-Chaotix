import sys,os,json
sys.path.insert(0,'tools')
import test_sound as e
from test_32x_sonic import address as lookup
from functools import lru_cache
from pathlib import Path
from mm_busy_fixture import seed_grounded_spawn
r=Path.cwd();rom=r/'TEMPfolder/combi-catcher-wip.32x';e.test_rom=lambda:rom.read_bytes();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/combi-catcher-wip.lst');address=lru_cache(None)(lookup)
c=e.Core(r/'tools/32x/picodrive_libretro.dll');c.run(720);print('default',c.word(0xff84));c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
ptr=lambda a:c.word(a)<<16|c.word(a+2)
root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
print('root',hex(root),'P',c.word(0xd010),c.word(0xd014),'claw',c.word(root+0x30))
c.buttons.add(5);c.run(1);c.buttons.clear();c.run(12);print('menu',c.word(root+0x30),c.word(root+0x2e));c.save_frame(str(r/'TEMPfolder/combi-menu-wip.png'))
c.buttons.add(8);c.run(1);c.buttons.clear();last=None
for i in range(600):
 c.run(1);phase=c.word(root+0x30)
 if phase!=last:print(i,'phase',phase,'at',c.word(root+16),c.word(root+20),flush=True);last=phase
 if c.byte(0xfff6):print('caught',c.byte(0xfff6),'mode',c.word(0xff84),flush=True);break
c.run(360);print('returned',hex(c.word(0xfe10)),c.word(0xd010),c.word(0xd014),'partner',hex(ptr(0xd4a0)),flush=True);c.save_frame(str(r/'TEMPfolder/combi-delivered-wip.png'));sys.stdout.flush();os._exit(0)
