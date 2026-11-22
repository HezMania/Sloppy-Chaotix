from pathlib import Path
import os,sys,json
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm22-rowspan.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-ringcache22.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-span-sh2.lst'))
import test_mm_32x as t
old=t.core;rows=[]
def core(*a,**kw):
 c=old(*a,**kw);run=c.run;ring=t.address('RingLoss');callback=t.address('MM_Obj0E0')
 def wrapped(n):
  run(n)
  if n!=1 or len(rows)>=64:return
  slots=range(0xd940,0xf500,74)
  if sum((c.word(x)<<16|c.word(x+2))==ring for x in slots)<20:return
  cx,cy=c.word(0xf700),c.word(0xf704);sprites=[]
  for x in slots:
   if (c.word(x)<<16|c.word(x+2))==callback:
    left=c.word(x+16)-cx-28;top=c.word(x+20)-cy-11;flip=c.byte(x+4)&1;sprites.append((left,top,flip,0<=left<=264 and 0<=top<=204 and not flip))
  rows.append(sprites)
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
print('COVERAGE',len(rows),sum(len(x)for x in rows),sum(sum(s[3]for s in x)for x in rows),rows[:3],flush=True);os._exit(0)
