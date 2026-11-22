import sys,os
from pathlib import Path
R=Path.cwd();sys.path.insert(0,str(R/'tools'));import test_fx_unmasked_source_pixels as f
import test_sound as em

def core(region,mode=0):
 em.test_rom=lambda:f.t.ROM.read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff8e,2);c.word(0xff00,0x500);c.word(0xfe02,1);c.run(480);assert c.word(0xfe10)==0x500 and c.word(0xfe02)==0;return c
f.t.core=core
try:f.main('pal');sys.stdout.flush();os._exit(0)
except Exception:
 import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
