import sys,os,re,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
Base=t.RenderState;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('SSZCachedCount','SSZCachedEnd','ObjectWorkerStatus')}
class State(Base):
 def __init__(self,c):super().__init__(c);self.i=0;self.old=None
 def sample(self):
  result=super().sample();raw=self.buffer.raw;o=12
  while o+5<self.size:
   k,l=struct.unpack_from('<BI',raw,o);o+=5
   if k==36:
    d=raw[o:o+l];r=bytearray(l);r[::2]=d[1::2];r[1::2]=d[::2];v={n:struct.unpack_from('>I',r,p)[0] for n,p in labels.items()};break
   o+=l
  if self.i<1:
   print(self.i,result[0],v,flush=True)
   o=12
   while o+5<self.size:
    k,l=struct.unpack_from('<BI',raw,o);o+=5
    if k not in(36,37) and l<2000:
     d=raw[o:o+l];words=struct.unpack('<'+str(l//4)+'I',d[:l//4*4]);print(k,l,[(hex(i*4),hex(v)) for i,v in enumerate(words) if 0x6000000<=v<0x6040000],flush=True)
    o+=l
  self.i+=1;return result
 t=0
# monkeypatch only serialization observer
t.RenderState=State
try:t.busy('auto',4,1,True)
except:pass
os._exit(0)


