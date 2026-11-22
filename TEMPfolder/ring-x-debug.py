"""Emit deterministic lost-ring state vectors, normalizing linker-relocated pointers."""
import os,sys,json,random,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
print('BOOT',flush=True);r=Path.cwd();t.ROM=Path(os.environ['RING_TEST_ROM']);c=t.core('auto');rand=random.Random(48201);o=0xd940
print('READY',flush=True)
for a in range(0xd940,0xf500,74):t.blank(c,a)
t.long(c,0xd000,t.address('TTZ_Return'));t.long(c,0xd4a0,t.address('TTZ_Return'));c.byte(0xf744,1);c.byte(0xffe1,1);c.word(0xf63a,1);c.run(4)
report=[]
for routine in(0,):
 for case in range(1):
  for a in range(0xd940,0xf500,74):t.blank(c,a)
  t.long(c,o,t.address('RingLoss'));t.long(c,o+12,t.address('Map_Ring'));c.word(o+16,c.word(0xf700)+rand.randrange(320));c.word(o+20,c.word(0xf704)+rand.randrange(200));c.word(o+8,0x180);c.word(o+10,0x27b2);c.byte(o+4,0x44);c.byte(o+5,routine);c.byte(o+6,8);c.byte(o+7,8);c.byte(o+0x1e,8);c.byte(o+0x1f,8);c.byte(o+0x28,0x47)
  c.word(o+0x18,rand.randrange(65536));c.word(o+0x1a,rand.randrange(65536));c.word(0xfe20,rand.randrange(1,33));c.byte(0xfec6,255)
  if os.environ.get('RING_X_CACHE') and routine==2:
   # Direct routine2 fixtures bypass the constructor: establish its private
   # immutable X-integration cache from the same public signed8.8 velocity.
   velocity=c.word(o+0x18);velocity=velocity if velocity<32768 else velocity-65536
   t.long(c,o+0x30,(velocity<<8)&0xffffffff)
  if routine==0 and case>=64:
   c.word(0xfe20,32)
   free=set(rand.sample(list(range(0xd98a,0xf500,74)),case-64))
   for slot in range(0xd98a,0xf500,74):
    if slot not in free:t.long(c,slot,t.address('TTZ_Return'))
  print("STEP",flush=True)
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert ((c.word(0xfe04)-old)&65535)==1
  print("HASH",flush=True)
  state=bytearray(c.byte(a) for a in range(0xd940,0xf500))
  reloc={t.address(name):0x1000000+i for i,name in enumerate(('RingLoss','Rings','Map_Ring','TTZ_Return'))}
  for slot in range(0,len(state),74):
   if os.environ.get('RING_X_CACHE') and int.from_bytes(state[slot:slot+4],'big')==t.address('RingLoss'):
    if os.environ.get('RING_X_CACHE_EXPECT') and state[slot+5]==2:
     velocity=int.from_bytes(state[slot+0x18:slot+0x1a],'big',signed=True)
     assert int.from_bytes(state[slot+0x30:slot+0x34],'big')==(velocity<<8)&0xffffffff,('PrivateXcache',routine,case,slot)
    # This is the sole newly-owned private field. Every gameplay field and
    # every unrelated object's private bytes remain in the full-state hash.
    state[slot+0x30:slot+0x34]=bytes(4)
   for off in(0,12):
    value=int.from_bytes(state[slot+off:slot+off+4],'big')
    if value in reloc:state[slot+off:slot+off+4]=reloc[value].to_bytes(4,'big')
  globals=bytes(c.byte(a) for a in list(range(0xfe20,0xfe24))+list(range(0xfec0,0xfed0)))
  report.append([routine,case,hashlib.sha256(state+globals).hexdigest()])
p=Path(os.environ['RING_TEST_OUTPUT']);p.write_text(json.dumps(report));print(len(report),flush=True);os._exit(0)

