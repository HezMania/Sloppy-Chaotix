"""Actual68000 debug entry, math bounds, movement and exit across editable maps."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
from test_spring2 import Native,P,address,ROOT

def scenario(region):
 n=Native(region);c=n.c;rows=[]
 files=[('ttz.bin',0,0)]+[(f'ghz{i}.bin',1,i-1)for i in range(1,4)]+[(f'bbz{i}.bin',2,i-1)for i in range(1,6)]
 files += [(f'{prefix}{i}-{time}.bin',zone,i-1)for zone,prefix in((3,'ssz'),(4,'aa'),(5,'mm'),(6,'cttz'),(7,'island'))for i in range(1,6)for time in('md','sn')]
 files += [('world.bin',8,0)]
 def positions():return [n.readlong(a)for a in(P+16,P+20,*range(0xf700,0xf720,4))]
 def enter(w,h,zone,act,species=0):
  c.word(0xfe10,zone*256+act);c.byte(0xf600,12);c.word(0x8000,w);c.word(0x8004,h);c.word(0xf604,0)
  n.actor(P,100,100);c.byte(P+0x2c,species);c.byte(P+0x2a,0x29)
  n.long(P+16,((max(0,w*128-400))<<16)|0x4321);n.long(P+20,((max(0,h*128-300))<<16)|0x9876)
  for i,a in enumerate(range(0xf700,0xf720,4)):n.long(a,((max(0,h*128-500)+i*3)<<16)|(0x1230+i))
  original=[10+i*31 for i in range(8)]
  for i,v in enumerate(original):c.word(0xf720+i*2,v)
  before=positions();c.word(0xfe08,1);n.call('Debug_Main',a0=P)
  assert positions()==before,('Entry changed coordinates',w,h,zone,before,positions())
  assert [c.word(0xfef0+i*2)for i in range(8)]==original
  expected=[0,max(0,w*128-320),0,max(0,h*128-224)]*2
  assert [c.word(0xf720+i*2)for i in range(8)]==expected
  assert not c.byte(P+0x2a)&0x28 and c.byte(P+0x2a)&2
  return original
 for file,zone,act in files:
  w,bw,h,bh=struct.unpack_from('>4H',(ROOT/'levels'/file).read_bytes())
  for species in(0,1):
   original=enter(w,h,zone,act,species)
   c.byte(0xfe0b,255)
   for x,y,button,expected in ((w*128-1,h*128-1,10,(((w*128)<<16)-1,((h*128)<<16)-1)),(0,0,5,(0,0))):
    n.long(P+16,x<<16);n.long(P+20,y<<16);c.byte(0xf604,button);c.byte(0xf605,button);n.call('Debug_Control',a0=P)
    assert (n.readlong(P+16),n.readlong(P+20))==expected,('Clamp',file,species,button,expected,n.readlong(P+16),n.readlong(P+20))
   n.long(P+16,0x01004321);n.long(P+20,0x01009876);before=positions();c.byte(0xf604,0);c.byte(0xf605,16);c.word(P+0x18,0x123);c.word(P+0x1a,0xff00);c.word(P+0x1c,0x345)
   n.call('Debug_Control',a0=P)
   assert not c.word(0xfe08) and positions()==before
   assert [c.word(0xf720+i*2)for i in range(8)]==original
   assert not n.readlong(P+0x18) and not c.word(P+0x1c)
   assert n.readlong(P+12)==address('Map_Tails'if species else'Map_Sonic')
  rows.append(dict(file=file,zone=zone,act=act,width=w,height=h,bg_width=bw,bg_height=bh))
 for w,h in((0,0),(1,1),(256,64),(300,100)):
  c.word(0x8000,w);c.word(0x8004,h);r=n.call('Debug_GetLevelExtents',a0=P)
  assert r[0]==max(1,min(256,w))*128-1 and r[1]==max(1,min(64,h))*128-1
  assert r[2:]==n.last_regs[2:]
 report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(n.image).hexdigest(),headers=len(rows),species_per_header=2,all_32bit_coordinates_preserved=True,all_eight_bounds_restored=True,non_power_of_two_extents=True,actual_native_calls=n.calls,rows=rows)
 (ROOT/f'32x/generated/test-debug-dimensions-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='rows'}),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
