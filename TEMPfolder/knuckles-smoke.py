import sys,os,json,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
from test_level_entry import enter_stage
os.environ['ENGINE_TEST_SH2_LISTING']=str(Path('TEMPfolder/knuckles-a-sh2.lst').resolve())
from test_ring_loss import RenderState
em.test_rom=lambda:Path('TEMPfolder/knuckles-a.32x').read_bytes()
c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve(),region='U');c.run(720);c.word(0xff84,4);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);enter_stage(c,0x100)
c.save_frame(Path('TEMPfolder/knuckles-smoke.png').resolve());print('mode',c.word(0xff84),'subtype',c.byte(0xd02c),'frame',c.byte(0xd022),'pos',c.word(0xd010),c.word(0xd014),'state',c.byte(0xf538),'status',c.byte(0xd02a));st=RenderState(c);a=st.sample()[0];u=c.word(0xfe04);c.run(600);print('600 frames',st.sample()[0]-a,(c.word(0xfe04)-u)&65535)
