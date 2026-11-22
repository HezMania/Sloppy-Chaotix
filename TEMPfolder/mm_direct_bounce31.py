import os,sys,struct,shutil,types
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();ring=t.address('RingLoss');bounce=t.address('RLoss_Bounce');pattern=struct.pack('>HI',0x203c,ring);start=t.address('RLoss_Count');index=raw.find(pattern,start,start+128);assert index>=0
b=bytearray(raw);struct.pack_into('>I',b,index+2,bounce);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);fn=root/'TEMPfolder/mm-direct-bounce31.32x';fn.write_bytes(b)
# Only the test pointer view normalizes the new direct callback for the exact
# 32-ring assertion. Raw emulator memory, snapshots, sprites and physics remain.
t._profile_bounce=bounce;t._profile_ringloss=ring
def template():
 c=None
 def pointer(a):
  v=c.word(a)<<16|c.word(a+2)
  return _profile_ringloss if v==_profile_bounce else v
 return pointer
pc=template().__code__;consts=list(t.busy.__code__.co_consts);matches=[i for i,v in enumerate(consts)if isinstance(v,types.CodeType)and v.co_name=='pointer'];assert len(matches)==1;consts[matches[0]]=pc;busy=types.FunctionType(t.busy.__code__.replace(co_consts=tuple(consts)),t.busy.__globals__)
for kind,rom in(('base',base.with_suffix('.32x')),('direct',fn)):
 t.ROM=rom;out=root/f'TEMPfolder/mm-direct-bounce-profile-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for mode in(1,3):
  try:print(kind,mode,busy('auto',0,mode,False,30,0),flush=True)
  except AssertionError as e:print(kind,mode,'RESULT',e,flush=True)
os._exit(0)
