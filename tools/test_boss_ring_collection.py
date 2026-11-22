"""Real Sonic/Tails lost-ring collection and native candidate coverage in SSZ."""
import functools,hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from test_32x_sonic import address
address=functools.lru_cache(None)(address)
R=Path(__file__).resolve().parents[1]
def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,0x304,encounter=3);settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v&65535)
 def candidates(at):return [c.word(at+2+i*2) for i in range(min(96,c.word(at)))]
 rows=[]
 for player,list_at in((0xd000,0xa000),(0xd4a0,0xa100)):
  actor=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
  for i in range(74):c.byte(actor+i,0)
  callback=address('RingLoss');long(actor,callback);c.word(0xfe20,1)
  # Separate the players so the intended controller is the only claimant.
  for a,x in((0xd000,128),(0xd4a0,352)):
   long(a+16,x<<16);long(a+20,332<<16);c.word(a+0x18,0);c.word(a+0x1a,0);c.word(a+0x1c,0);c.word(a+0x34,127)
  c.word(actor+16,c.word(player+16));c.word(actor+20,c.word(player+20)-24);c.run(4)
  assert ptr(actor)==callback and c.byte(actor+5)==2,('Lost ring constructor',hex(player),c.byte(actor+5))
  for _ in range(4):
   long(actor+16,c.word(player+16)<<16);long(actor+20,c.word(player+20)<<16);c.word(actor+0x18,0);c.word(actor+0x1a,0);long(actor+0x30,0);c.word(player+0x34,127);c.run(2)
  assert c.byte(actor+4)&128,('Visible boss ring never gains native visibility',hex(player))
  assert actor in candidates(list_at),('Visible ring absent from collision candidates',hex(player),candidates(list_at))
  before=c.word(0xfe20);assert before==0
  claimed=False
  for frame in range(24):
   if c.byte(actor+5)==2:
    long(actor+16,c.word(player+16)<<16);long(actor+20,c.word(player+20)<<16);c.word(actor+0x18,0);c.word(actor+0x1a,0);long(actor+0x30,0)
   # Follower code deliberately skips all reactions while flashing. Use
   # ordinary invincibility power-up protection with flash0 for Tails.
   c.byte(0xfe2d,1);c.word(0xd036,120);c.word(0xd4d6,120)
   c.word(player+0x34,0 if player==0xd4a0 else 60);c.run(1)
   if c.word(0xfe20)>before:claimed=True;break
  assert claimed and c.word(0xfe20)==1 and c.byte(actor+0x28)==0,('Actual lost ring was not collected once',hex(player),c.word(0xfe20),c.byte(actor+5),c.byte(actor+4))
  rows.append(dict(player=hex(player),candidate_list=hex(list_at),ring=hex(actor),visible=True,in_candidates=True,collected_once=True))
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),real_Sonic_and_Tails_controllers=True,rows=rows,performance_not_established=True)
 (R/'32x/generated/test-boss-ring-collection.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
