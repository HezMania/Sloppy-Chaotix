"""Actual ordinary-ring construction and32-ring bursts in allfive zones."""
import functools,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_aa_32x as t
from test_ring_loss import RenderState
ROOT=t.ROOT;t.address=functools.lru_cache(None)(t.address)
def scenario(region='auto'):
 c=t.core(region,1);p=0xd000;q=0xd4a0;slot=0xd000+40*74;rows=[]
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 for zone in (0,0x100,0x200,0x300,0x400):
  c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(p+5)==2
  c.byte(0xf744,1)
  for a in (p,q):t.long(c,a,t.address('TTZ_Return'));c.word(a+0x34,120)
  for a in range(0xd940,0xf500,74):t.blank(c,a)
  c.run(3)
  for a in range(0xd940,0xf500,74):t.blank(c,a)
  x,y=c.word(0xf700)+128,c.word(0xf704)+112
  t.long(c,slot,t.address('Rings'));c.word(slot+16,x);c.word(slot+20,y);c.byte(slot+0x2c,6);c.run(3)
  regular=[a for a in range(0xd940,0xf500,74) if ptr(a)==t.address('RingsRegular')]
  assert len(regular)==7,(zone,'Constructor ordinary rings',len(regular))
  assert all(c.word(a+8)==0x100 for a in regular),(zone,'Invalid regular constructor priority')
  burst=next(a for a in range(0xd940,0xf500,74) if not ptr(a));t.long(c,burst,t.address('RingLoss'));c.word(burst+16,x);c.word(burst+20,y-24);c.word(0xfe20,99)
  state=RenderState(c);start=c.word(0xfe04);prev=state.sample()[0];first=prev;held=longest=peak=0
  for _ in range(360):
   c.run(1);now=state.sample()[0];held=held+1 if now==prev else 0;longest=max(longest,held);prev=now
   peak=max(peak,sum(ptr(a)==t.address('RingLoss') for a in range(0xd940,0xf500,74)))
  updates=(c.word(0xfe04)-start)&65535;assert peak==32 and updates>=359 and longest<=1,(zone,peak,updates,longest)
  # Real player collisions must still claim a common ring once for both actors.
  a=regular[0];assert ptr(a)==t.address('RingsRegular');xx,yy=c.word(a+16),c.word(a+20)
  for actor in (p,q):c.word(actor+16,xx);c.word(actor+20,yy);c.byte(actor+0x1e,19);c.byte(actor+0x1f,9);c.byte(actor+5,2);c.word(actor+0x34,0)
  c.word(0xfe20,0)
  code=struct.pack('>HIHIHHHHIHHH',0x20bc,t.address('TTZ_Return'),0x4eb9,t.address('ReactToItem'),0x2f08,0x41f8,q,0x4eb9,t.address('ReactToItem'),0x205f,0x4e75,0x4e71)
  for off,value in enumerate(code):c.byte(0xf5c0+off,value)
  t.long(c,p,0xfff5c0);c.run(3);assert c.word(0xfe20)==1,(zone,'Simultaneous ring pickup',c.word(0xfe20))
  rows.append(dict(zone=zone,ordinary_rings=7,constructor_priority=0x100,peak_lost_rings=peak,updates=updates,presented=prev-first,longest_hold=longest,simultaneous_pickup_once=True))
 report=dict(region=region,result='PASS',rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),zones=rows)
 (ROOT/f'32x/generated/test-regular-ring-live-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
