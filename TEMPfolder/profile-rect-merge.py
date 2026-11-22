import sys,os,re,struct,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
base=t.RenderState;rows=[];lst=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectRectCounts:',lst,re.M)[1],16)&0x3ffff
class State(base):
 def sample(self):
  result=super().sample();raw=self.buffer.raw;p=12
  while p+5<self.size:
   kind,n=struct.unpack_from('<BI',raw,p);p+=5
   if kind==36:
    d=raw[p:p+n];rows.append([int.from_bytes(bytes((d[a+1],d[a],d[a+3],d[a+2])),'big')for a in(at,at+4)]);break
   p+=n
  return result
t.RenderState=State
try:t.busy('auto',0,1,False,30,0)
except AssertionError:pass
print('RECT_COUNTS_FIRST64',sum(sum(x)for x in rows[1:65]),'peak',max(map(max,rows)),'first20',rows[:20]);sys.stdout.flush();os._exit(0)
