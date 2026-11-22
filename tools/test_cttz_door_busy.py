"""Placed CTTZ shutters: live input approaches/leaves, all8 scales,32rings, strict timing."""
import functools,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as getaddress
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(getaddress)
SITES={'08c':(1,1648,1920,1672,2028,1),'090':(4,2064,1536,2040,1612,-1)}
def scenario(region,mode,kind):
 path=Path(os.environ['CTTZ_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 def accepted_models(state):
  raw=state.buffer.raw;at=12
  while at+5<state.size:
   kind,n=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    def word(p):return raw[at+p+1]<<8|raw[at+p]
    p=state.labels['ObjectFrameCount'];count=word(p)<<16|word(p+2)
    return[word(state.labels['ObjectFrame']+i*6+4)for i in range(count)]
   at+=n
  raise AssertionError('Missing SDRAM')
 act,dx,dy,x,y,side=SITES[kind];callback=address('CTTZ_Obj'+kind.upper());slots=range(0xd940,0xf500,74)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xffd6,2);c.word(0xfe10,0x600+act-1);c.word(0xfe02,1);c.run(480)
 c.byte(0xf744,0);c.word(0xf700,x-160);c.word(0xf704,y-80);seed_grounded_spawn(c,x,y)
 for _ in range(30):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 door=next(a for a in slots if ptr(a)==callback and c.word(a+16)==dx and c.word(a+20)==dy)
 assert ptr(0xd000)==address('SonicPlayer')and ptr(0xd4a0)==address('TailsFollower')
 ring=address('RingLoss');burst=next(a for a in slots if not ptr(a))
 for i in range(74):c.byte(burst+i,0)
 put(burst,ring);c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 state=RenderState(c);native=c.word(0xfe04);first=previous=state.sample()[0];longest=held=peak=live=doorframes=grounded=0;scales=set();queued=set();positions=[];phasebase=121+(c.byte(door+34)-address('CTTZ_Frame_08C_0'))*8
 for frame in range(600):
  # Only normal pad input controls measured movement. The partner follows AI.
  target=dx+side*(96 if(frame//120)%2==0 else 24);px=c.word(0xd010);vx=c.word(0xd018);vx=vx-65536 if vx&32768 else vx;delta=target-px
  c.buttons.discard(6);c.buttons.discard(7)
  if abs(delta)>5:
   desired=7 if delta>0 else 6
   # Brake naturally with the opposite input before reaching a nearby target.
   if vx*delta>0 and abs(delta)<(vx/256)**2/2+6:desired=6 if vx>0 else 7
   c.buttons.add(desired)
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);current,models=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  peak=max(peak,sum(ptr(a)==ring for a in slots));live+=int(ptr(0xd000)==address('SonicPlayer')and ptr(0xd4a0)==address('TailsFollower')and c.byte(0xd005)==2 and c.byte(0xd4a5)==2);grounded+=not(c.byte(0xd02a)&2)
  assert ptr(door)==callback,('Original door unloaded',frame,kind)
  scales.add(c.word(door+0x3e));doorframes+=bool(c.byte(door+4)&128)
  queued.update((model&255)-phasebase for model in accepted_models(state)if model&0xe400==0xc400 and phasebase<=model&255<phasebase+8)
  if frame%60==0:positions.append([frame,c.word(0xd010),c.word(0xd014),c.word(door+0x3e)])
 c.buttons.clear();result=dict(region=region,mode=mode,kind=kind,stage=act,source_door=[dx,dy,c.byte(door+0x2c)],spawn=[x,y],rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,live_player_frames=live,door_visible_frames=doorframes,grounded_primary_frames=grounded,source_inverse_scales=sorted(scales),queued_door_phases=sorted(queued),positions=positions,normal_input_only_after_seed=True)
 (ROOT/f'32x/generated/test-cttz-door-busy-{region}-{mode}-{kind}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps(result),flush=True)
 assert result['gameplay_updates']>=598 and longest<=1 and peak==32 and live>=598 and doorframes>=598,result
 assert scales=={0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800} and queued==set(range(8)),result
 assert path.read_bytes()==image
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),sys.argv[3].lower());os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
