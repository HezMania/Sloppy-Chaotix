import sys,os
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound as em
r=Path.cwd();em.test_rom=lambda:(r/'TEMPfolder/partner-takeover.32x').read_bytes();c=em.Core(r/'tools/32x/picodrive_libretro.dll');c.run(720);c.word(0xff84,1);c.buttons={1,3};c.run(2);c.buttons={1};c.run(480);print('debug',c.byte(0xfffa),'leader',c.byte(0xd02c),'pause',c.word(0xf63a),flush=True);os._exit(0)
