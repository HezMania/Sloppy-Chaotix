"""Unmodified title entry and first-frame bitmap-only HUD/ring mappings."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
ROOT=Path(__file__).resolve().parents[1]
def scenario(region):
 p=Path(os.environ['ENGINE_TEST_ROM']);image=p.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 # Every mapping frame is empty on the MD, including before Mars_Publish.
 for label,count in [('Map_Ring',9),('Map_HUD',4),('Map_HUD32X',4)]:
  base=address(label)
  for i in range(count):
   offset=int.from_bytes(image[base+i*2:base+i*2+2],'big')
   assert image[base+offset]==0,(label,i)
 plc=address('PLC_Main');count=int.from_bytes(image[plc:plc+2],'big')+1
 assert not {0xd940,0xfa80,0xf640}&{int.from_bytes(image[plc+6+i*6:plc+8+i*6],'big')for i in range(count)}
 c.run(720);assert c.byte(0xf600)==4 and c.word(0xff84)==1
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and c.word(0xff84)==1
 assert c.byte(0xd005)==2 and c.byte(0xd4a5)==2
 observed=0
 for zone in range(9):
  c.word(0xff00,0);c.byte(0xffcd,0);c.word(0xfe10,zone*256);c.word(0xfe02,1)
  for _ in range(500):
   c.run(1)
   if ptr(0xd04a)==address('HUD') and ptr(0xd056):
    assert ptr(0xd056) in (address('Map_HUD'),address('Map_HUD32X'))
    observed+=1
  assert c.byte(0xf600)==12 and c.word(0xfe10)==zone*256
 assert observed>1000
 c.dll.retro_reset();c.run(720);assert c.word(0xff84)==1
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 assert c.word(0xfe10)==0x800 and c.word(0xff84)==1
 assert p.read_bytes()==image
 report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),default_world=True,default_sonic_and_tails=True,reset_defaults=True,all_nine_zone_startups=True,bitmap_only_mapping_frames=17,legacy_plc_removed=True,hud_startup_observations=observed)
 (ROOT/f'32x/generated/test-world-start-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
