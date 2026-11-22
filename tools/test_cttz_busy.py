"""Real source clusters, normal players/AI and32ring loss under strict timing."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1]
SITES=((2544,940),(2368,3820),(192,1388),(942,3116),(777,1612))
def scenario(region,act,mode,time):
 path=Path(os.environ['CTTZ_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xffd6,time);c.word(0xfe10,0x600+act-1);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2
 x,y=SITES[act-1];c.byte(0xf744,0);c.word(0xf700,max(0,x-160));c.word(0xf704,max(0,y-80))
 seed_grounded_spawn(c,x,y)
 for _ in range(30):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 actor_callbacks=(ptr(0xd000),ptr(0xd4a0));assert actor_callbacks[0]==address('SonicPlayer')and actor_callbacks[1]==address('TailsFollower'),actor_callbacks
 slots=range(0xd940,0xf500,74);ring=address('RingLoss');mapping=address('Map_CTTZObjects')
 burst=next(a for a in slots if not ptr(a))
 for i in range(74):c.byte(burst+i,0)
 put(burst,ring);c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 state=RenderState(c);native=c.word(0xfe04);first=previous=state.sample()[0];longest=held=peak=source_frames=players=0;frames=set()
 for _ in range(600):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);current,_=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  active=[a for a in slots if ptr(a)];peak=max(peak,sum(ptr(a)==ring for a in active))
  originals=[a for a in active if ptr(a+12)==mapping and c.byte(a+4)&128]
  source_frames+=bool(originals);frames.update(c.byte(a+34)for a in originals)
  players+=int(ptr(0xd000)==actor_callbacks[0]and ptr(0xd4a0)==actor_callbacks[1]and c.byte(0xd005)==2 and c.byte(0xd4a5)==2)
 result=dict(region=region,act=act,mode=mode,time=time,rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,source_object_frames=source_frames,live_player_frames=players,source_models=sorted(frames),grounded_site=[x,y],normal_player_callbacks=True)
 (ROOT/f'32x/generated/test-cttz-busy-{region}-{act}-{mode}-{time}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert path.read_bytes()==image
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and source_frames>=598 and players>=598,result
 print('REPORT '+json.dumps(result),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
