import sys,os,struct,re,json,collections,bisect
from pathlib import Path
sys.path.insert(0,'tools');import test_checkpoint_32x as q
labels=sorted((int(a,16),n)for a,n in re.findall(r'^([0-9A-F]+)[^\n]*?\b([A-Za-z_]\w*):',Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text(),re.M));addrs=[a for a,n in labels];rows=[]; hist={26:collections.Counter(),27:collections.Counter()};orig=q.t.RenderState
class State(orig):
 def sample(self):
  result=super().sample();raw=self.buffer.raw;at=12
  while at+5<self.size:
   kind,n=struct.unpack_from('<BI',raw,at);at+=5
   if kind==26 and len(rows)<65:rows.append(dict(present=result[0],r0=hex(struct.unpack_from('<I',raw,at)[0]),r14=hex(struct.unpack_from('<I',raw,at+56)[0]),pc=hex(struct.unpack_from('<I',raw,at+64)[0]),seq=hex(self.core.word(0xf58e)),objects=self.core.word(0xf590),pub=self.core.word(0xf59e),fail=self.core.word(0xf59c)))
   if kind in hist:
    pc=struct.unpack_from('<I',raw,at+64)[0];ix=bisect.bisect_right(addrs,pc)-1;hist[kind][labels[ix][1] if ix>=0 else hex(pc)]+=1
   at+=n
  return result
q.t.RenderState=State
try:q.busy('auto',3,1,0,True)
except AssertionError as e:print('BUSY',e)
print('TRACE',json.dumps(rows),flush=True)
print('PROFILE',json.dumps({k:v.most_common(30)for k,v in hist.items()}),flush=True)
os._exit(0)
