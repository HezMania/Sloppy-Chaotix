"""Real native MM dual-plane sensors: nearer surface, angle and translated BG."""
import hashlib,json,os,random,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
ROOT=Path(__file__).resolve().parents[1]
def signed(v):return (v+32768)%65536-32768
def scenario(region):
 rom=Path(os.environ.get('MM_TEST_ROM',ROOT/'sonic-engine.32x'));em.test_rom=rom.read_bytes
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 # MOVEM all caller registers; the callback publishes only explicit results.
 hook=bytes.fromhex('48e7fffe41f8d0003438a3003638a3023a38a3043c38a3063678a30849f8a3402a78a30a4e9531c1a35021c9a35231c4a3565278a35a4cdf7fff4e75')
 counts=dict(Floor=0,Wall=0);bgwins=0;fgwins=0;cases=[];rng=random.Random(0x4d4d)
 for act in range(5):
  c.word(0xfe10,0x500+act);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12
  c.byte(0xf744,1)
  for n in range(128):blank(0xd000+n*74)
  for a in (0xd000,0xd4a0):long(a,address('TTZ_Return'));c.byte(a+5,2)
  for i,v in enumerate(hook):c.byte(0xa380+i,v)
  long(0xa30a,address('FindFloorNative'));c.word(0xa308,16);c.word(0xa304,13)
  long(0xd000+127*74,0xffa380);c.run(3)
  def query(label,x,y,step,flip,plane):
   c.byte(0xd004,4|plane);c.word(0xa300,y&65535);c.word(0xa302,x&65535);c.word(0xa304,13);c.word(0xa306,flip);c.word(0xa308,step&65535);long(0xa30a,address(label));c.byte(0xa340,0)
   old=c.word(0xa35a)
   for _ in range(4):
    c.run(1)
    if c.word(0xa35a)!=old:break
   assert c.word(0xa35a)!=old,'Native sensor callback did not run'
   return signed(c.word(0xa350)),c.byte(0xa340),c.word(0xa352)<<16|c.word(0xa354)
  for i in range(256):
   x=rng.randrange(-32,4128);y=rng.randrange(-32,2208);sx=rng.choice((-257,-31,0,17,128));sy=rng.choice((-65,-17,0,31,256))
   kind='Floor' if i&1 else 'Wall';step=16 if i&2 else -16;flip=(0 if step==16 else (0x1000 if kind=='Floor' else 0x800));plane=0x40 if i&4 else 0
   c.word(0x9f20,sx&65535);c.word(0x9f22,sy&65535)
   fg=query('Find'+kind+'Native',x,y,step,flip,plane)
   bg=query('MM_BGFind'+kind,x-sx,y-sy,step,flip,plane)
   actual=query('Find'+kind,x,y,step,flip,plane)
   expected=bg if bg[0]<fg[0] else fg
   assert actual==expected,(act,i,kind,x,y,sx,sy,fg,bg,actual,expected)
   assert c.byte(0xf600)==12
   counts[kind]+=1;bgwins+=bg[0]<fg[0];fgwins+=bg[0]>=fg[0]
  cases.append(dict(level=act+1,queries=256))
 report=dict(region=region,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),native_sensor_cases=sum(counts.values()),axes=counts,bg_nearer=bgwins,fg_nearer_or_equal=fgwins,negative_and_outside_coordinates=True,primary_secondary=True,translated_ship_coordinates=True,cases=cases)
 (ROOT/f'32x/generated/test-mm-dual-collision-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1] if len(sys.argv)>1 else 'auto');sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
