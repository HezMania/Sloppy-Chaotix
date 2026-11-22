import os,sys,struct,ctypes as C
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound as em
from test_32x_sonic import address
rom=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:rom
c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve(),region='auto')
c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
c.word(0xff00,0);c.byte(0xffcd,0);c.byte(0xff8d,7);c.word(0xfe10,0x800);c.word(0xfe02,1)
last=None;ready=0;boss_root=address('CB_Actor')
def ptr(a):return c.word(a)<<16|c.word(a+2)
for frame in range(1000):
    c.word(0xd034,127);c.run(1)
    state=(c.byte(0xf600),c.byte(0xd005))
    if state!=last or (state==(12,2) and ready<40):
        print(frame,state,'P',hex(c.word(0xd010)),hex(c.word(0xd014)),'vel',hex(c.word(0xd01a)), 'cam',hex(c.word(0xf700)),hex(c.word(0xf704)),'bounds',[hex(c.word(a))for a in(0xf728,0xf72a,0xf72c,0xf72e)],'actor',[(hex(a),hex(c.word(a+8+0x24)))for a in range(0xd940,0xf500,74)if ptr(a)==boss_root],flush=True)
    if state==(12,2):ready+=1
    last=state
