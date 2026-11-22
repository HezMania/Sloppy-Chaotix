"""Diagnostic-only MM native substitutions. These ROMs are never shipped."""
import os,sys,json,traceback,struct
from pathlib import Path
import test_mm_32x as t
kind=sys.argv[1];act=int(sys.argv[2]) if len(sys.argv)>2 else 1
raw=bytearray(t.ROM.read_bytes())
def patch(label,code):
 at=t.address(label);raw[at:at+len(code)]=code
if kind=='inventory':
 from collections import Counter
 import re
 names={int(m[1],16):m[2] for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\b([A-Za-z_][A-Za-z0-9_]*):',t.LIST.read_text(),re.M)}
 original=t.RenderState
 class Probe(original):
  def __init__(self,c):super().__init__(c);self.c=c;self.n=0
  def sample(self):
   if self.n in (0,1,8,16,32,64):
    c=self.c;counts=Counter()
    for a in range(0xd940,0xf500,74):
     ptr=c.word(a)<<16|c.word(a+2)
     if ptr:counts[names.get(ptr,hex(ptr))]+=1
    print('INVENTORY',self.n,dict(counts),'queues',c.word(0xf590),flush=True)
   self.n+=1;return super().sample()
 t.RenderState=Probe
elif kind=='ringfast':
 body=(t.ROOT/'TEMPfolder/mm-fastfloor-profile.bin').read_bytes();assert set(raw[0x7f000:0x7f000+len(body)])=={255};raw[0x7f000:0x7f000+len(body)]=body
 patch('RLoss_FloorDist',struct.pack('>HI',0x4ef9,0x7f000))
elif kind=='animation':patch('MM_AnimateEarly',bytes.fromhex('4e75'))
elif kind=='react':patch('ReactToItem',bytes.fromhex('70004e75'))
elif kind=='candidates':patch('BuildCollisionCandidates',bytes.fromhex('4e75'))
elif kind=='ringfloor':patch('RLoss_FloorDist',bytes.fromhex('720f4e75'))
elif kind=='ringfg':
 at=t.address('RLoss_FloorDist');target=t.address('FindFloor');code=struct.pack('>HI',0x4ef9,target)
 p=raw.index(code,at,at+80);raw[p:p+6]=struct.pack('>HI',0x4ef9,t.address('FindFloorNative'))
elif kind=='hulls':
 for label in ('MM_Obj220','MM_Obj254'):patch(label,bytes.fromhex('4e75'))
elif kind=='flyers':
 for label in ('MM_Obj0E0','MM_Obj1DC','MM_Obj1B0','MM_Obj1BC'):patch(label,bytes.fromhex('4e75'))
elif kind=='onlyrings':
 at=t.address('BuildCollisionCandidates');label=t.address('BuildCollisionCandidatesAA')
 patch('BuildCollisionCandidates',struct.pack('>HI',0x4ef9,label))
elif kind!='base':raise ValueError(kind)
raw[0x18e:0x190]=struct.pack('>H',sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535)
class R:
 def read_bytes(self):return bytes(raw)
t.ROM=R();t.OUT=t.ROOT/'TEMPfolder/mm-native-profile';t.OUT.mkdir(exist_ok=True)
try:r=t.busy('auto',act-1,1,False,30,2)
except AssertionError as e:r=e.args[0] if e.args else {'error':'entry'}
print('PROFILE '+json.dumps(dict(patch=kind,act=act,result=r)),flush=True);os._exit(0)
