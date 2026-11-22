"""Original opening clusters, live actors/AI,32 lost rings and strict600-frame timing."""
import hashlib,json,os,re,struct,sys,traceback,threading
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
from test_mm_32x import coherent_native_source
ROOT=Path(__file__).resolve().parents[1]
address=lru_cache(None)(address)
# Source0 contains only original ring groups inside its camera limits.
# Source1 pressure switch; source2 intact breakable platform; source3/4 lifts.
SITES=((1656,845),(6464,813),(2096,589),(288,1576),(992,1640))
def scenario(region,act,mode):
 print('START',os.getpid(),region,act,mode,flush=True)
 def timeout():print('WATCHDOG: native fixture failed to return within120seconds',flush=True);os._exit(2)
 guard=threading.Timer(120,timeout);guard.daemon=True;guard.start()
 path=Path(os.environ['ISLAND_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 destruction=bool(os.environ.get('ISLAND_BREAK'));assert not destruction or act==2
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);print('Legacy boot complete',flush=True)
 c.word(0xFE10,0x700+act);c.word(0xFE02,1);c.run(480)
 print('Island entry complete',flush=True)
 assert c.byte(0xF600)==12 and c.byte(0xD005)==2
 expected=struct.unpack_from('>I',image,address('Island_ObjectLists')+act*16+(c.word(0xFFDE)&6)*2)[0]
 assert ptr(0xF770)==expected,('Actual Island placement list binding',act,hex(ptr(0xF770)),hex(expected))
 x,y=SITES[act];c.byte(0xF744,0);c.word(0xF700,max(0,x-160));c.word(0xF704,max(0,y-80));seed_grounded_spawn(c,x,y)
 for _ in range(30):c.word(0xD034,127);c.word(0xD4D4,123);c.run(1)
 print('Source fixture settled',flush=True)
 callbacks=(ptr(0xD000),ptr(0xD4A0));assert callbacks==(address('SonicPlayer'),address('TailsFollower'))
 slots=range(0xD940,0xF500,74);ring=address('RingLoss');mapping=address('Map_IslandObjects');regular=address('RingsRegular')
 burst=next(a for a in slots if not ptr(a))
 for i in range(74):c.byte(burst+i,0)
 put(burst,ring);c.word(burst+16,c.word(0xD010));c.word(burst+20,c.word(0xD014)-24);c.word(0xFE20,99)
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('PackedFrame','Command','TailsCommands','DrawTarget')}
 publish_ranges=((address('Mars_Publish'),address('Mars_SendStage')),(address('Mars_ReadPose'),address('Mars_TailFrameIDs')))
 state=RenderState(c);native=c.word(0xFE04);first=previous=state.sample()[0];longest=held=peak=source_frames=players=visible=pose_visible=submitted=safe_samples=peak_debris=fragment_frames=full_load_frames=full_load_rings=0;committed=False;models=set();positions=set();states=set();missing=[]
 for frame in range(600):
  if destruction:
   c.buttons.clear()
   if frame<2:c.buttons.add(8)
  # Ride the real lift, then walk onto its wider body and release the narrow
  # momentary plate. Keep normal AI and input control while both remain in
  # view instead of asking the follower to chase a returning lift downwards.
  if act in (3,4)and frame>=80:
   c.buttons.clear();px=c.word(0xD010)
   if px<x+20:c.buttons.add(7)
   elif px>x+28:c.buttons.add(6)
  c.word(0xD034,127);c.word(0xD4D4,123);c.run(1);current,decoded=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  assert c.word(0xFE08)==0,'Busy inputs entered debug mode instead of gameplay'
  active=[a for a in slots if ptr(a)];peak=max(peak,sum(ptr(a)==ring for a in active))
  debris=sum(ptr(a)==address('Island_Debris')for a in active);peak_debris=max(peak_debris,debris);fragment_frames+=bool(debris)
  originals=[a for a in active if c.byte(a+4)&128 and (ptr(a+12)==mapping if act else ptr(a)==regular)]
  source_frames+=bool(originals);models.update(c.byte(a+34)for a in originals);positions.add((c.word(0xD010),c.word(0xD014)))
  states.update(c.byte(a+0x3C)for a in originals if ptr(a)==address('Island_Obj100'))
  players+=int((ptr(0xD000),ptr(0xD4A0))==callbacks and c.byte(0xD005)==2 and c.byte(0xD4A5)==2)
  visible+=int(c.word(0xF586)&6==6)
  raw=state.buffer.raw;sample=coherent_native_source(raw,c.word(0xF586),publish_ranges)
  if sample is not None:committed=sample;safe_samples+=1
  submitted+=committed;at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+length]
    def sw(n):p=labels[n];return data[p+1]<<8|data[p]
    p=labels['DrawTarget'];target=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    both_pose=bool(sw('PackedFrame')&127)and bool(sw('TailsCommands')&0x200)and(target!=0 or bool(sw('Command')&0x200));pose_visible+=both_pose
    if destruction and both_pose and all(i in decoded for i in(16,17,18,19)):
     rings_in_packet=sum(m==1 for m in decoded);full_load_rings=max(full_load_rings,rings_in_packet);full_load_frames+=rings_in_packet>=32
    break
   at+=length
  if c.word(0xF586)&6!=6 and len(missing)<12:missing.append([c.word(0xD010),c.word(0xD014),c.word(0xD4B0),c.word(0xD4B4),c.byte(0xD4CA),c.byte(0xD4E1),c.word(0xF500),c.word(0xF704)])
 result=dict(region=region,act=act,mode=mode,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,gameplay_updates=(c.word(0xFE04)-native)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,peak_original_debris=peak_debris,fragment_active_frames=fragment_frames,source_fragment_lifetime_ticks=90,simultaneous_four_strips_both_actors_32_rings_frames=full_load_frames,peak_rings_with_four_strips_and_both_actors=full_load_rings,actual_jump_break=destruction,source_object_frames=source_frames,live_player_frames=players,raw_native_both_visible_frames=visible,submitted_both_visible_frames=submitted,decoded_both_visible_frames=pose_visible,coherent_native_samples=safe_samples,first_raw_visibility_misses=missing,source_models=sorted(models),native_actor_positions=len(positions),lift_states=sorted(states),grounded_site=[x,y],normal_player_callbacks=True,normal_scenery_and_ai=True)
 (ROOT/f'32x/generated/test-island-busy-{region}-{act}-{mode}{"-break"if destruction else""}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps(result),flush=True)
 assert path.read_bytes()==image
 assert result['gameplay_updates']>=598 and result['presented_frames']>=598 and longest<=1,result
 assert peak==32 and players>=598,result
 if destruction:
  assert peak_debris==4 and fragment_frames in(89,90) and full_load_frames>=1 and full_load_rings>=32 and not any(ptr(a)==address('Island_Obj09C')for a in slots),result
 else:assert source_frames>=598 and submitted>=598 and pose_visible>=598,result
 if act in (3,4):assert len(positions)>100 and 1 in states,result
 guard.cancel()
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
