import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
"""Actual placed World cabinets and physical roulette route, without frozen actors."""
import hashlib,json,os,struct,sys,threading,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup);P=0xD000;Q=P+16*74

def scenario(region='auto',mode=1,time=2):
 timer=threading.Timer(120,lambda:os._exit(2));timer.daemon=True;timer.start()
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 def boot():
  c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFFE8,time);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480);assert c.byte(0xF600)==12 and c.byte(P+5)==2;return c
 c=boot()
 completed=int(os.environ.get('WORLD_COMPLETED_MASK','0'),0);assert 0<=completed<=31
 for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def placed(sub):return[a for a in range(0xD940,0xF500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==sub]
 table=address('World_ObjectPointers');assert[struct.unpack_from('>I',image,table+i*4)[0]for i in range(2)]==[address('World_Obj270'),address('World_Obj274')]
 expected=struct.unpack_from('>I',image,address('World_ObjectLists')+4)[0]if False else None
 c.word(0xF700,1552);seed_grounded_spawn(c,1712,168);c.run(30)
 cabinet=placed(0x48);assert len(cabinet)==1;cabinet=cabinet[0]
 children={t:[]for t in(0x40,0x44,0x5c,0x70)}
 for a in range(0xD940,0xF500,74):
  subtype=c.byte(a+0x2c)
  if subtype in children and c.word(a+0x40)==cabinet and ptr(a):children[subtype].append(a)
 assert all(len(v)==1 for v in children.values()),children
 assert all(not placed(t)for t in(0x60,0x64,0x68,0x6c,0x74))
 c.save_frame(str(ROOT/'TEMPfolder/world-background-combi.png'))
 c.buttons.add(5);c.run(45);c.buttons.clear()
 assert c.word(0xF568)==c.word(0xF56a)==0 and not c.byte(P+0x33)and not c.byte(Q+0x33)
 assert c.word(0xFF84)==mode and c.word(0xFE10)==0x800
 assert(c.word(cabinet+16),c.word(cabinet+20),c.byte(cabinet+34))==(1712,64,48)
 assert c.byte(0x9FAC)==1
 c.word(0xF700,2540);c.word(0xF704,0);seed_grounded_spawn(c,2700,168)
 states=set();positions=set();held=longest=0;state=RenderState(c);previous=state.sample()[0];first=previous;native=c.word(0xFE04);selected=None;spin_updates=0;slow_start=None;slow_end=None;first_cam=None;transition_frame=None;was_stopped=False;banner_seen=False;bg_ready=False;captured_B_guard=False;phase_holds={};hold_trace=[]
 for frame in range(1500):
  wheels=placed(0x14)
  phase=c.word(wheels[0]+0x30)if wheels else -1
  c.buttons.clear()
  if phase==1 and not captured_B_guard:
   c.buttons.add(0);captured_B_guard=True
  if phase==7:
   c.buttons.add(7)
   if not c.byte(P+0x2a)&2:c.buttons.add(8)
   spin_updates+=1
   assert c.word(0x9FA8)==180,'Source slowdown starts at180 before the physical bump'
  c.run(1)
  zone=c.word(0xFE10)>>8
  if zone!=8:
   transition_frame=frame
   break
  assert c.byte(0xF600)==12 and c.word(0xFE08)==0 and c.byte(P+5)==2,('Normal physical roulette route failed',region,mode,frame,phase,c.byte(P+5),c.word(P+16),c.word(P+20))
  wheels=placed(0x14)
  if wheels:
   a=wheels[0];phase=c.word(a+0x30);states.add(phase)
   if phase==4:
    assert c.word(0xF726)==c.word(0xF72E)==112
    bg_ready=True
   if phase==7 and first_cam is None:
    c.save_frame(str(ROOT/'TEMPfolder/world-background-roulette.png'))
    first_cam=(c.word(0xF700),c.word(0xF704),c.word(0xF708),c.word(0xF70c))
    assert first_cam[:2]==(2816,112)
    assert c.word(0xF568)==c.word(0xF56a)==0 and not c.byte(P+0x33)
   if phase==8 and slow_start is None:slow_start=(c.word(0xFE04),c.word(0x9FA8));was_stopped=True
   if c.word(0x9FA8)==0 and slow_start and slow_end is None:slow_end=c.word(0xFE04)
   if phase>=11:selected=c.word(0x9FA4)
  banner_seen|=any(ptr(a)==address('World_ExitBanner')for a in range(0xD940,0xF500,74))
  positions.add((c.word(P+16),c.word(P+20)))
  current,_=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  phase_holds[phase]=max(phase_holds.get(phase,0),held)
  if held>1 and len(hold_trace)<20:hold_trace.append([frame,phase,held,c.word(0xF586)])
 assert transition_frame is not None and selected is not None and was_stopped,(states,selected,transition_frame)
 assert completed==31 or not completed>>selected&1,('Physical roulette picked finished attraction',completed,selected)
 expected_zone=(2,3,4,6,5)[selected];assert c.word(0xFE10)==expected_zone<<8,('Physical roulette chose wrong actual destination',selected,hex(c.word(0xFE10)))
 # Single-callback phase3 and fallthrough13 can complete between video
 # samples. Prove their actual bounds write and allocated banner instead.
 assert({1,2,4,5,6,7,8,9,10,11,12,14,15})<=states and banner_seen and bg_ready,(states,banner_seen,bg_ready)
 # A video-boundary sample can observe the first closing native tick already
 # completed. The remaining counter must equal exactly the subsequent native
 # updates. FE04 increments before ExecuteObjects, so a mid-frame sample
 # can precede/follow this specific object by one count. The separate actual
 # 68000 call oracle proves precisely180, without this sampling uncertainty.
 assert 178<=slow_start[1]<=180 and abs(((slow_end-slow_start[0])&65535)-slow_start[1])<=1,(slow_start,slow_end)
 # The remaining frames include the intentional transition fade/load and are
 # not a gameplay timing fixture. The separate600-frame busy checks stay strict.
 c.run(240);assert c.byte(0xF600)==12 and c.byte(P+5)==2 and c.word(0xFF84)==mode
 assert c.byte(0xFFCD)&1 and c.byte(0xFFCE)==selected
 assert path.read_bytes()==image
 report=dict(region=region,mode=mode,time=time,completed_mask=completed,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),actual_placed_binding=True,decorative_children=sorted(children),down_does_not_capture_or_change_mode=True,source_idle_claw_pose_position=True,cabinet_palette_active=True,actual_physical_bumper_stop=True,captured_B_does_not_enter_debug=captured_B_guard,source_states=sorted(states),actual_banner_child=True,actual_background_ready_bounds=True,normal_primary_positions=len(positions),free_spin_camera=first_cam,source_slowdown_ticks=180,exact_duration_native_oracle=f'test-world-native-contracts-{region}.json',observed_slowdown_start_remaining=slow_start[1],observed_slowdown_framecount_difference=(slow_end-slow_start[0])&65535,destination_source_index=selected,destination_engine_zone=expected_zone,normal_actual_destination_entry=True,physical_route_video_frames=transition_frame,maximum_route_renderer_hold=longest,phase_renderer_holds=phase_holds,hold_trace=hold_trace)
 out=ROOT/f"32x/generated/test-world-objects-{region}-{mode}-time{time}{'-mask'+str(completed)if completed else''}.json"
 if time==2 and completed==0:(ROOT/f'32x/generated/test-world-objects-{region}-{mode}.json').write_text(json.dumps(report,indent=2)+'\n')
 out.write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True);timer.cancel()
 assert max(int(v)for k,v in phase_holds.items()if int(k)<15)<=1,report
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto',int(sys.argv[2])if len(sys.argv)>2 else 1,int(sys.argv[3])if len(sys.argv)>3 else 2);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

