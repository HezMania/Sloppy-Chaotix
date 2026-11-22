"""Full live object-state trajectories after real32-ring construction in every zone."""
import os,sys,json,hashlib,functools
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
t.address=functools.lru_cache(None)(t.address);t.ROM=Path(os.environ['RING_TEST_ROM']);c=t.core('auto');ring=t.address('RingLoss');idle=t.address('TTZ_Return');out=[]
for level in(0,0x100,0x200,0x300,0x400,*range(0x500,0x505)):
 if c.word(0xf63a):
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2);assert c.word(0xf63a)==0
 c.byte(0xfe30,0);c.word(0xfe10,level);c.word(0xfe02,1);c.run(480)
 for a in range(0xd000,0xf500,74):t.blank(c,a)
 for a in(0xd000,0xd4a0):t.long(c,a,idle);c.byte(a+5,2)
 c.byte(0xf744,1);c.byte(0xffe1,1);c.word(0xf63a,1);c.run(4)
 o=0xd940;t.long(c,o,ring);c.word(o+16,c.word(0xf700)+160);c.word(o+20,c.word(0xf704)+160);c.word(0xfe20,32)
 frames=[];previous={};bounces=0;peak=0
 for step in range(int(os.environ.get('RING_X_STEPS','120'))):
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert ((c.word(0xfe04)-old)&65535)==1
  state=bytearray(c.byte(a)for a in range(0xd940,0xf500));active=0
  for at in range(0,len(state),74):
   if int.from_bytes(state[at:at+4],'big')!=ring:continue
   active+=1;x=int.from_bytes(state[at+24:at+26],'big',signed=True);y=int.from_bytes(state[at+26:at+28],'big',signed=True)
   if previous.get(at,-1)>=0 and y<0:bounces+=1
   previous[at]=y
   if os.environ.get('RING_X_CACHE_EXPECT') and state[at+5]==2:assert int.from_bytes(state[at+48:at+52],'big')==(x<<8)&0xffffffff,('CachedX',hex(level),step,at)
   state[at+48:at+52]=bytes(4)
  peak=max(peak,active)
  globals=bytes(c.byte(a)for a in list(range(0xfe20,0xfe24))+list(range(0xfec0,0xfed0)))
  frames.append(hashlib.sha256(state+globals).hexdigest())
 assert peak==32,(hex(level),peak)
 out.append(dict(level=hex(level),updates=len(frames),peak=peak,floor_bounces=bounces,full_gameplay_state_hashes=frames));print('Checked',hex(level),bounces,'floorbounces',flush=True)
Path(os.environ['RING_TEST_OUTPUT']).write_text(json.dumps(out));os._exit(0)
