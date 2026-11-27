"""Move real Sonic/Tails repeatedly over original curved CTTZ foreground."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1]
SITES=((2136,835),(2264,1091),(2136,963),(3144,973),(840,845))
def scenario(region,act,mode):
 path=Path(os.environ['CTTZ_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);__import__("test_32x_sonic").wait_mapped_title(c);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xffd6,2);__import__("test_level_entry").enter_stage(c,0x600+act-1)
 x,y=SITES[act-1];c.byte(0xf744,0);c.word(0xf700,max(0,x-160));c.word(0xf704,max(0,y-96));seed_grounded_spawn(c,x,y)
 for _ in range(30):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 state=RenderState(c);native=c.word(0xfe04);first=previous=state.sample()[0];held=longest=curved=0;angles=set();xs=[];direction=7
 for _ in range(600):
  px=c.word(0xd010)
  if px>x+96:direction=6
  elif px<x-96:direction=7
  c.buttons.clear();c.buttons.add(direction);c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  current,_=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  xs.append(c.word(0xd010));angle=c.byte(0xd026)
  if not c.byte(0xd02a)&2 and angle not in(0,255):curved+=1;angles.add(angle)
 c.buttons.clear()
 result=dict(region=region,act=act,mode=mode,rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,presented_frames=previous-first,longest_renderer_hold=longest,grounded_curve_frames=curved,ground_angles=sorted(angles),x_range=[min(xs),max(xs)],real_inputs=True,normal_physics=True)
 (ROOT/f'32x/generated/test-cttz-slopes-{region}-{act}-{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert path.read_bytes()==image
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert curved>=20 and max(xs)-min(xs)>=128,result
 print('REPORT '+json.dumps(result),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
