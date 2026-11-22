"""Exercise native candidate bounds against independent signed-distance rectangles."""
import json,os,random,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def scenario():
 blob=Path(os.environ.get('COLLISION_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
 listing=Path(os.environ.get('COLLISION_TEST_LISTING',str(ROOT/'sonic32x.lst'))).read_text()
 def addr(label):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M);assert m,label
  eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1] if eq else m[1],16)
 em.test_rom=lambda:blob;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 zone=int(os.environ.get('COLLISION_TEST_ZONE','0'),0)
 if zone:
  c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480)
 ret=addr('TTZ_Return');builder=addr('BuildCollisionCandidates');spikes=addr('Spikes')
 for n in range(128):blank(0xd000+n*74)
 for a in (0xd000,0xd4a0):long(a,ret)
 c.run(2)
 # MOVEM saves every register used by the real builder; latch once per request.
 code=struct.pack('>26H',0x4a78,0xcfd8,0x6700,0x002c,0x48e7,0xfffe,0x4eb9,builder>>16,builder&65535,
  0x43f8,0xa000,0x45f8,0xa300,0x707f,0x24d9,0x51c8,0xfffc,
  0x4278,0xcfd8,0x4cdf,0x7fff,0x4e75,0x4e75,0x4e71,0x4e71,0x4e71)
 for i,b in enumerate(code):c.byte(0xf5c0+i,b)
 long(0xd000+31*74,0xfff5c0);c.byte(0xf744,1)
 rng=random.Random(71802);records=0
 def signed(v):return (v+32768)%65536-32768
 sizes=addr('React_CollisionSizes')
 for case in range(512):
  actors=[]
  for a in (0xd000,0xd4a0):
   x,y=(rng.randrange(65536),rng.randrange(65536)) if case%8==0 else (512,1536)
   h=(14,19,38)[case%3];c.word(a+16,x);c.word(a+20,y);c.byte(a+0x1e,h);actors.append((x,y,h))
  expected=[[],[]]
  for n in range(32,128):
   a=0xd000+n*74;blank(a);long(a,ret);render=0x84 if n%9 else 4
   shape=1+rng.randrange(37);kind=(0x40,0x80,0xc0)[n%3]|shape
   if case%16==0:shape=7;kind=0x47
   is_spike=n%17==0
   if is_spike:long(a,spikes);kind=0;shape=4
   c.byte(a+4,render);c.byte(a+0x28,kind)
   actor=actors[n&1];x=(actor[0]+rng.randint(-160,160))&65535;y=(actor[1]+rng.randint(-128,128))&65535
   c.word(a+16,x);c.word(a+20,y)
   w,h=blob[sizes+(shape-1)*2:sizes+shape*2]
   for index,(px,py,ph) in enumerate(actors):
    if render&128 and (index or not is_spike) and abs(signed(px-x))<=w+40 and abs(signed(py-y))<=h+ph+32:expected[index].append(a)
  c.word(0xcfd8,1)
  # The object loop may currently be between callbacks; wait for the latch.
  for _ in range(4):
   c.run(1)
   if not c.word(0xcfd8):break
  assert not c.word(0xcfd8),'Native candidate hook did not execute'
  for index,base in enumerate((0xa300,0xa400)):
   actual=[c.word(base+2+i*2) for i in range(c.word(base))]
   assert actual==expected[index],(case,index,actual,expected[index])
   records+=96
  # Stop real spike callbacks from changing contacts on the next sample.
  for n in range(32,128):long(0xd000+n*74,ret)
 report=dict(zone=zone,cases=512,object_actor_rectangles=records,actors=2,collision_shapes=37,coordinate_wrap=True,spike_primary_filter=True)
 (ROOT/('32x/generated/test-collision-candidate-bounds'+(f'-zone{zone:x}' if zone else '')+'.json')).write_text(json.dumps(report,indent=2)+'\n')
 return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario()),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
