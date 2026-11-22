"""Zero-count lost-ring object-state oracle worker; preserves allocation prefixes."""
import os,sys,json,random,hashlib,functools
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
t.address=functools.lru_cache(None)(t.address)
from build_ring_loss_velocities import velocities
import struct
r=Path.cwd();t.ROM=Path(os.environ['RING_TEST_ROM']);c=t.core('auto');rand=random.Random(48201);o=0xd940
for a in range(0xd940,0xf500,74):t.blank(c,a)
t.long(c,0xd000,t.address('TTZ_Return'));t.long(c,0xd4a0,t.address('TTZ_Return'));c.byte(0xf744,1);c.byte(0xffe1,1);c.word(0xf63a,1);c.run(4)
report=[]
table=b''.join(struct.pack('>HH',*v) for v in velocities())
for i,v in enumerate(table):c.byte(0x9c00+i,v)
for routine in(0,):
 for case in range(96):
  for a in range(0xd940,0xf500,74):t.blank(c,a)
  slots=list(range(0xd940,0xf500,74));o=slots[(case*37)%96]
  t.long(c,o,t.address('RingLoss'));t.long(c,o+12,t.address('Map_Ring'));c.word(o+16,c.word(0xf700)+rand.randrange(320));c.word(o+20,c.word(0xf704)+rand.randrange(200));c.word(o+8,0x180);c.word(o+10,0x27b2);c.byte(o+4,0x44);c.byte(o+5,routine);c.byte(o+6,8);c.byte(o+7,8);c.byte(o+0x1e,8);c.byte(o+0x1f,8);c.byte(o+0x28,0x47)
  c.word(o+0x18,rand.randrange(65536));c.word(o+0x1a,rand.randrange(65536));c.word(0xfe20,0);c.byte(0xfec6,255)
  free=set(rand.sample([a for a in slots if a!=o],case))
  for slot in slots:
   if slot!=o and slot not in free:t.long(c,slot,t.address('TTZ_Return'))
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert ((c.word(0xfe04)-old)&65535)==1
  state=bytearray(c.byte(a) for a in range(0xd940,0xf500))
  reloc={t.address(name):0x1000000+i for i,name in enumerate(('RingLoss','Rings','Map_Ring','TTZ_Return'))}
  for slot in range(0,len(state),74):
   if os.environ.get('RING_X_CACHE') and int.from_bytes(state[slot:slot+4],'big')==t.address('RingLoss'):
    if os.environ.get('RING_X_CACHE_EXPECT') and state[slot+5]==2:
     velocity=int.from_bytes(state[slot+0x18:slot+0x1a],'big',signed=True)
     assert int.from_bytes(state[slot+0x30:slot+0x34],'big')==(velocity<<8)&0xffffffff,('PrivateXcache',case,slot)
    state[slot+0x30:slot+0x34]=bytes(4)
   for off in(0,12):
    value=int.from_bytes(state[slot+off:slot+off+4],'big')
    if value in reloc:state[slot+off:slot+off+4]=reloc[value].to_bytes(4,'big')
  globals=bytes(c.byte(a) for a in list(range(0xfe20,0xfe24))+list(range(0xfec0,0xfed0)))
  report.append([routine,case,hashlib.sha256(state+globals).hexdigest()])
p=Path(os.environ['RING_TEST_OUTPUT']);p.write_text(json.dumps(report));print(len(report),flush=True);os._exit(0)

