"""The original hub has no stage HUD/time limit; attractions retain both."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def main(region):
 image=Path(os.environ['WORLD_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);assert c.word(0xff84)==0
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 def enter(zone):
  c.word(0xfe30,0);c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.word(0xfe10)==zone
 enter(0x800)
 assert not(c.word(0xd04a)or c.word(0xd04c))
 assert c.byte(0xfe1e)==0 and c.word(0xf58e)&0x10==0
 # Exercise the exact former timeout boundary without waiting ten minutes.
 c.word(0xfe22,9);c.word(0xfe24,0x3b3b);c.run(120)
 assert c.word(0xfe22)==9 and c.word(0xfe24)==0x3b3b
 assert c.byte(0xfe1a)==0 and c.byte(0xd005)==2
 enter(0x100)
 assert c.word(0xd04a)or c.word(0xd04c)
 assert c.byte(0xfe1e)==1 and c.word(0xf58e)&0x10
 report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),source_hub_has_no_stage_hud=True,hub_untimed_at_timeout_boundary=True,ordinary_stage_hud_and_timer_return=True,default_sonic_alone=True)
 (ROOT/f'32x/generated/test-world-hub-presentation-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
