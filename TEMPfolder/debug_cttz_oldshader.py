import sys,os
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound as em
em.test_rom=lambda:Path('TEMPfolder/cttz1-old76shader.32x').read_bytes()
c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve())
def run(n,label):
 print('BEGIN',label,flush=True);c.run(n);print('END',label,'GM',c.byte(0xf600),'screen',c.word(0xa822),'sel',c.word(0xa820),flush=True)
def tap(b,label):
 c.buttons.add(b);run(2,label+' press');c.buttons.clear();run(24,label+' release')
run(720,'title')
tap(5,'down1');tap(5,'down2');tap(3,'select')
print('menu success',flush=True)
c.word(0xa820,24)
for n in range(3):tap(7,'right'+str(n))
print('time',c.byte(0xffd8),flush=True)
tap(3,'stage');run(600,'level')
os._exit(0)
