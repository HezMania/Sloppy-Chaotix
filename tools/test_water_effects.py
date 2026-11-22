"""Exercise supplied water effects through actual native object routines."""
import os,sys,json,hashlib,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
os.environ['SPRING_TEST_ROM']=os.environ['ENGINE_TEST_ROM']
from test_spring2 import Native,P,Q,O,address

def scenario(region):
 n=Native(region);c=n.c;c.word(0xfe10,0x501);n.call('Water_LevelInit');c.word(0xff84,1)
 c.word(0xfe08,0);c.word(0xf700,840);c.word(0xf704,1742);c.word(0xfe04,35)
 art=json.loads((ROOT/'32x/generated/water-art-source.json').read_text());checks=[]
 for actor,air,tick in ((P,0xfe15,0xf7ce),(Q,0xf64d,0xf7cf)):
  n.actor(P,1000 if actor==P else 1200,2019);n.actor(Q,1000 if actor==Q else 1200,2019)
  c.byte(actor+0x2a,0x44);c.byte(actor+0x2e,0x31)
  flags=bytes(c.byte(actor+i)for i in (0x2a,0x2e));c.byte(air,4);c.byte(tick,7)
  n.blank(O);n.long(O,address('Water_Bubble'));c.byte(O+5,2);c.byte(O+0x2c,1)
  c.word(O+0x10,1000);c.word(O+0x14,2000);c.word(O+0x32,1004);c.word(O+0x30,16)
  n.call('Water_Bubble')
  assert c.byte(air)==30 and c.byte(tick)==60,(region,actor,'air refill',c.byte(air),c.byte(tick))
  assert not n.readlong(O),'Collected breathable bubble not removed'
  assert bytes(c.byte(actor+i)for i in (0x2a,0x2e))==flags,'Bubble changed player physics/control flags'
  checks.append('leader air refill'if actor==P else'follower air refill')
 # Small decorative bubbles must not refill air.
 n.actor(P,1000,2019);c.byte(0xfe15,4);n.blank(O);n.long(O,address('Water_Bubble'));c.byte(O+5,2)
 c.word(O+0x10,1000);c.word(O+0x14,2000);c.word(O+0x32,1004);c.word(O+0x30,16)
 n.call('Water_Bubble');assert c.byte(0xfe15)==4 and n.readlong(O);checks.append('cosmetic bubble has no air reward')
 # Supplied growth, outlined digits and orange 5..0 for each physical actor.
 digits=0
 for actor,air,tick,subtype in ((P,0xfe15,0xf7ce,0),(Q,0xf64d,0xf7cf,1)):
  n.actor(actor,1000,2019);c.byte(actor+0x2a,64)
  for k in range(6):
   for phase,group in ((0,'bubbles'),(20,'outlines'),(35,'numbers')):
    n.blank(O);n.long(O,address('Water_Countdown'));c.byte(O+0x2c,subtype)
    c.byte(air,12-2*k);c.byte(tick,60-phase);n.call('Water_Countdown')
    expected=art[group][0 if phase==0 else 5-k]
    assert c.byte(O+0x22)==expected,(region,subtype,k,phase,c.byte(O+0x22),expected)
    digits+=1
 checks.append('both actors growth and all six outlined/orange digits')
 n.blank(O);n.long(O,address('Water_Splash'));c.byte(O+0x22,art['splash'][0]);seen=set()
 for frame in range(28):
  n.call('Water_Splash')
  if n.readlong(O):seen.add(c.byte(O+0x22))
 assert seen==set(art['splash'])and not n.readlong(O),(seen,art['splash'])
 checks.append('seven-frame splash expires after 28 updates')
 return dict(region=region,native_calls=n.calls,countdown_frame_checks=digits,checks=checks,rom_sha256=hashlib.sha256(n.image).hexdigest())
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1]);(ROOT/f'32x/generated/test-water-effects-{sys.argv[1]}.json').write_text(json.dumps(result,indent=2));print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)


