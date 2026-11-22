import sys,os,struct,json
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
Base=t.RenderState;counts=[];nonadj=[]
class State(Base):
 def sample(self):
  result=super().sample();raw=self.buffer.raw;o=12
  while o+5<self.size:
   k,l=struct.unpack_from('<BI',raw,o);o+=5
   if k==36:
    d=raw[o:o+l];ram=bytearray(l);ram[::2]=d[1::2];ram[1::2]=d[::2];n=struct.unpack_from('>I',ram,self.labels['ObjectFrameCount'])[0];p=self.labels['ObjectFrame'];poses=[bytes(ram[p+i*6:p+i*6+6]) for i in range(n)]
    counts.append(sum(a==b and b[4:]==bytes.fromhex('1801') for a,b in zip(poses,poses[1:])))
    rings=[p for p in poses if p[4:]==bytes.fromhex('1801')];nonadj.append(len(rings)-len(set(rings)));break
   o+=l
  return result
t.RenderState=State
try:r=t.busy('auto',0,1,True)
except AssertionError as e:r=e.args[0]
r.update(adjacent_first64=counts[:65],adjacent_max=max(counts),all_dups_first64=nonadj[:65],all_dups_max=max(nonadj))
print(r,flush=True);Path('TEMPfolder/aa15-ring-dupes.json').write_text(json.dumps(r,indent=2));os._exit(0)
