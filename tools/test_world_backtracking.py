"""Normal backtracking must unload/reload every cabinet child exactly once."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def scenario(region='auto',mode=1):
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480);c.word(0xF700,1552);seed_grounded_spawn(c,1712,168);c.run(30)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 slots=range(0xD940,0xF500,74);types=[address(s)for s in('World_ClawTop','World_ClawCord','World_ClawFollower','World_ClawArrow')]
 def count():return[sum(ptr(a)==t for a in slots)for t in types]
 assert count()==[1]*4
 turns=[];direction=-1
 for frame in range(1900):
  c.buttons.clear();c.buttons.add(6 if direction<0 else 7);c.run(1)
  assert c.byte(0xF600)==12 and c.word(0xFE10)==0x800 and c.byte(0xD005)==2 and not c.word(0xFE08)
  x=c.word(0xD010)
  if direction<0 and x<1150:
   direction=1;assert count()==[0]*4,('Original children did not unload',frame,x,count());turns.append(dict(frame=frame,x=x,children=count(),direction='returning'))
  if direction>0 and x>1900:
   direction=-1;assert count()==[1]*4,('Original children did not reload exactly once',frame,x,count());turns.append(dict(frame=frame,x=x,children=count(),direction='leaving'))
  if len(turns)==8:break
 assert len(turns)==8 and path.read_bytes()==image
 report=dict(region=region,mode=mode,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),normal_walks=True,normal_ai=True,source_parent_and_four_children_exactly_once=True,full_unload_and_reload_roundtrips=4,turns=turns)
 (ROOT/f'32x/generated/test-world-backtracking-{region}-{mode}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto',int(sys.argv[2])if len(sys.argv)>2 else 1);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
