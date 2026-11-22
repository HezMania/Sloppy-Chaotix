import sys,os,json
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-integrated8.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integrated8.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-integrated8-sh2.lst'))
import test_mm_32x as t
orig=t.core
count=0;printed=0
def core(*args,**kwargs):
 c=orig(*args,**kwargs);run=c.run
 def sampled(n):
  global count,printed
  run(n);count+=n
  if n==1 and c.word(0xf586)&6!=6 and printed<18:
   h=((c.word(0xf7a8)&255)-68)&255
   print('MISSING',json.dumps(dict(step=count,mode=c.word(0xf586),cpu=[c.word(0xf500+i)for i in range(0,14,2)],history=[c.word(0xcb00+h),c.word(0xcb02+h)],camera=[c.word(0xf700),c.word(0xf704)],players=[dict(routine=c.byte(p+5),control=c.byte(p+0x33),status=c.byte(p+0x2a),render=c.byte(p+4),frame=c.byte(p+0x22),flash=c.word(p+0x34),X=c.word(p+16),Y=c.word(p+20))for p in(0xd000,0xd4a0)])),flush=True);printed+=1
 c.run=sampled;return c
t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
