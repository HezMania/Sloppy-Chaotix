from pathlib import Path
import os,sys,json
r=Path.cwd();sys.path.insert(0,'tools');long=len(sys.argv)>1;os.environ.update(MM_TEST_ROM=str(r/('TEMPfolder/mm27-long.32x'if long else'TEMPfolder/mm27-two-mirror.32x')),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-lifetime27.lst'),ENGINE_TEST_SH2_LISTING=str(r/('TEMPfolder/mm-long-sh2.lst'if long else'32x/generated/sh2.lst')))
import test_mm_32x as t
from test_ring_loss import RenderState
old=t.core;rows=[]
def core(*a,**kw):
 c=old(*a,**kw);run=c.run;ring=t.address('RingLoss');state=RenderState(c)
 def wrapped(n):
  run(n)
  if n!=1 or len(rows)>=600:return
  if sum((c.word(x)<<16|c.word(x+2))==ring for x in range(0xd940,0xf500,74))<20:return
  rows.append((c.word(0xfe04),state.sample()[0]))
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
report={}
for kind in(0,1):
 hold=maxhold=0;stalls=[]
 for i in range(1,len(rows)):
  hold=hold+1 if rows[i][kind]==rows[i-1][kind]else 0;maxhold=max(maxhold,hold)
  if hold>=2:stalls.append(i)
 report['native'if kind==0 else'presentation']=dict(longest_hold=maxhold,stalls=stalls)
print('HOLDS',report,flush=True);(r/('TEMPfolder/mm27-native-holds-long.json'if long else'TEMPfolder/mm27-native-holds-baseline.json')).write_text(json.dumps(dict(report=report,frames=rows),indent=2));os._exit(0)

