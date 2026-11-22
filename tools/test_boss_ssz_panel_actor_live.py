"""Unsaved live SSZ panel alias lifetime/first-init proof; not speed evidence."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image;c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.word(0xf5ac,2);request_stage(c,0x304,encounter=3)
 alias=address('CB_SSZPanelActor');first=None;indices=set();steady=0
 for video in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);actors=[]
  for i in range(32,128):
   a=0xd000+i*74
   if (c.word(a)<<16|c.word(a+2))==alias:
    assert c.word(a+8+0x24)==0x206 and c.word(a+8+4)==0x8080 and c.word(a+8+6)==0x110
    actors.append(a);indices.add(c.word(a+8+0x26))
  if len(actors)==12:
   first=video if first is None else first;steady+=1
  elif first is not None:raise AssertionError(('Panel lifetime unexpectedlychanged',video,len(actors)))
 assert first is not None and steady>=1200 and indices==set(range(0,72,6)),(first,steady,indices)
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),video_samples=1800,first12aliases_video=first,steady_samples=steady,all12original_indices=True,no_state_save_load=True,original_actors_retained=True,strict_speed_not_established=True)
 (R/'32x/generated/test-boss-ssz-panel-actor-live.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
