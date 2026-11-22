import sys,os,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
p=Path('TEMPfolder/world-release4.32x').resolve();os.environ['ENGINE_TEST_LISTING']=str(p.with_suffix('.lst'));em.test_rom=lambda:p.read_bytes()
c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve(),region='auto');c.run(720);c.word(0xFF84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480)
print('Entry',c.byte(0xF600),hex(c.word(0xFE10)),c.byte(0xD005),'pos',c.word(0xD010),c.word(0xD014),'camera',c.word(0xF700),c.word(0xF704),flush=True)
c.word(0xD010,2700);c.word(0xD014,168);c.word(0xD4B0,2690);c.word(0xD4B4,168);c.word(0xF700,2540)
for n in range(440):
 active=[a for a in range(0xD940,0xF500,74)if(c.word(a)<<16|c.word(a+2))==address('World_Obj274')and c.byte(a+0x2c)==0x14]
 if active and c.word(active[0]+0x30)==7:
  c.buttons.add(7)
  if not c.byte(0xD02A)&2 and 8 not in c.buttons:c.buttons.add(8)
  else:c.buttons.discard(8)
 else:c.buttons.clear()
 c.run(1)
 if n%5==0 and n>=270:
  active=[a for a in range(0xD940,0xF500,74)if (c.word(a)<<16|c.word(a+2))==address('World_Obj274')and c.byte(a+0x2c)==0x14]
  print(n,'roulette',[(hex(a),c.word(a+0x30),c.word(a+0x3a),c.word(a+20))for a in active],'cam',c.word(0xF700),c.word(0xF704),'actors',c.word(0xD010),c.word(0xD014),c.word(0xD4B0),c.word(0xD4B4),'Pstates',c.byte(0xD005),hex(c.byte(0xD02A)),hex(c.word(0xD018)),hex(c.word(0xD01A)),hex(c.byte(0xF602)),hex(c.byte(0xF603)),'locks',hex(c.word(0xF568)),hex(c.word(0xF56A)),flush=True)
print('Done',flush=True)
os._exit(0)
