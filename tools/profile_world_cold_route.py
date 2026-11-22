"""Read-only cold-route SH2 PC/cache sampling; no timing criteria are changed."""
import json,os,re,struct,sys
from pathlib import Path
import test_world_objects as t
from test_ring_loss import RenderState
R=Path(__file__).resolve().parents[1];os.environ.setdefault('WORLD_TEST_ROM',str(R/'TEMPfolder/world-release6.32x'));os.environ.setdefault('ENGINE_TEST_LISTING',str(R/'TEMPfolder/world-release6.lst'));os.environ.setdefault('ENGINE_TEST_SH2_LISTING',str(R/'TEMPfolder/world-release6-sh2.lst'));listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();labels={m[2]:int(m[1],16)&0x3ffff for m in re.finditer(r'^([0-9A-F]+)[^\n]*?\b([A-Za-z_][A-Za-z0-9_]*):',listing,re.M)};records=[]
class Profile(RenderState):
 def __init__(self,c):super().__init__(c);self.previous=None;self.frame=-1
 def sample(self):
  result=super().sample();self.frame+=1
  if result[0]==self.previous:
   raw=self.buffer.raw;p=12;pc=[];ram=None;cpu=[]
   while p+5<len(raw):
    k,n=struct.unpack_from('<BI',raw,p);p+=5
    if k in(26,29):pc.append(struct.unpack_from('<I',raw,p+64)[0]);cpu.append(struct.unpack_from('<24I',raw,p))
    if k==36:
     d=raw[p:p+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2]
    p+=n
   c=self.core;phase=[]
   for a in range(0xd940,0xf500,74):
    if(c.word(a)<<16|c.word(a+2))==t.address('World_Obj274')and c.byte(a+0x2c)==0x14:phase.append(c.word(a+0x30))
   item=dict(frame=self.frame,phase=phase,pc=[hex(x)for x in pc],models=result[1])
   for name in('ObjectWorkerStatus','SSZCachedCount','SSZCachedEnd','ObjectFrameCount'):
    if name in labels:item[name]=struct.unpack_from('>I',ram,labels[name])[0]
   if 'ObjectWork'in labels:item['work']=list(struct.unpack_from('>16I',ram,labels['ObjectWork']))
   item['master_pr']=hex(cpu[0][17]);item['master_sp']=hex(cpu[0][15]);sp=cpu[0][15]&0x3ffff;item['stack']=[hex(x)for x in struct.unpack_from('>12I',ram,sp)];item['master_regs']=[hex(x)for x in cpu[0][:16]];item['packet_context']={name:bytes(ram[labels[name]:labels[name]+length]).hex()for name,length in(('PackedFrame',16),('Command',8),('TailsCommands',16),('DrawWork',64),('SonicCacheID',16),('TailsCacheIDs',64))if name in labels};item['actor_state']={name:struct.unpack_from('>i',ram,labels[name])[0]for name in('DrawTarget','ActorScaleMode','ActorGrowth','AutoClearMode','HudReuse')if name in labels};item['native_sizes']=[c.byte(0xf570),c.byte(0xf562)];records.append(item);print('HELD_CONTEXT',self.frame,json.dumps(item['actor_state']),item['native_sizes'],item['packet_context']['PackedFrame'],flush=True)
  self.previous=result[0];return result
 t=0
t.RenderState=Profile
try:t.scenario('auto',1)
except BaseException as e:print(type(e).__name__,str(e),flush=True)
(R/'32x/generated/profile-world-cold-route.json').write_text(json.dumps(records,indent=2)+'\n');sys.stdout.flush();os._exit(0)
