"""Guided real collisions; boss health, cooldowns and phases are never edited."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from boss_combat_timing import selected as timing_selected
from test_32x_sonic import address,patch_rom,wait_mapped_title
from test_level_entry import request_stage
from boss_combat_entry import enter as combat_enter,finish as combat_finish
from boss_gameplay_capture import Capture
ROOT=Path(__file__).resolve().parents[1]
def main(encounter):
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw)
 if os.environ.get('BOSS_TEST_PHYSICAL_TIMING')=='1':
  from test_boss_unserialized_timing import instrument_observer
  image=instrument_observer(raw,ROOT/f'TEMPfolder/endgame-observer-{encounter}-{os.getpid()}')
 diagnostic=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1'
 if diagnostic:
  at=address('CB_Queue');patch_rom(image,at,bytes.fromhex('4e75'))
  struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,0 if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else int(os.environ.get("BOSS_TEST_MODE","1")));c.byte(0xff97,int(os.environ.get("BOSS_TEST_MODE","1")) if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else 0);c.byte(0xffe3,0);c.word(0xfff6,0);c.byte(0xffcd,0);c.word(0xff00,0)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned_entry=combat_enter(c,0x800,encounter)
 pictures=Capture(c,encounter,int(os.environ.get('BOSS_TEST_MODE','1')));pictures.take('entry')
 callback=address('CB_Actor');roll=address('id_Roll');work=address('CB_Work')&65535
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 hits=[];states=[];lasthealth=None;laststate=None;finished=False;targetframes=0;icon_peak=0;icon_counts=[];last_icon_count=None
 last_update=0;resets=0;dead_frames=0;restart_frames=0
 selector_hazard=False;fight_identity=None;fight_party_mode=None
 timing=timing_selected(c,encounter)
 for frame in range(int(os.environ.get('BOSS_TEST_FRAMES','24000'))):
  c.word(0xd034,127);c.word(0xd4d4,123)
  actors=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback]
  capture_interval=int(os.environ.get('BOSS_COMBAT_CAPTURE_INTERVAL','0'))
  if capture_interval and frame%capture_interval==0:
   pictures.take('frame-'+str(frame),source_actors=[dict(a=a,kind=c.word(a+6),state=c.word(a+0x24),pointer=hex(ptr(a+0x10)),bank=c.byte(a+0x20),visible=c.byte(a+5),xy=[c.word(a+8),c.word(a+12)])for a in actors])
  if encounter==7:
   roots=[a for a in actors if c.word(a+6)==0x10]
   targets=[a for a in actors if c.word(a+6)==0x1c2c and (c.byte(a+0x2a)==0 or c.byte(a+0x2a)>=128)and 128<=c.word(a+8)<=896 and 128<=c.word(a+12)<=896]
   if roots:
    root=roots[0];health=c.word(root+0x30);state=c.word(root+0x26)
    if state!=laststate:states.append(dict(frame=frame,state=state,health=health));pictures.take('phase-'+str(state),phase=state,health=health);laststate=state
    if lasthealth is not None and health!=lasthealth:hits.append(dict(frame=frame,before=lasthealth,after=health,state=state));pictures.take('hit-'+str(health),health=health)
    lasthealth=health
  else:
   icon_count=sum(bool(c.word(work+i))for i in range(4,14,2))
   icon_peak=max(icon_peak,icon_count)
   if icon_count!=last_icon_count:
    icon_counts.append(dict(frame=frame,icons=icon_count));last_icon_count=icon_count
    pictures.take('icons-'+str(icon_count),icons=icon_count)
   targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0 and c.byte(a+0x25)==10 and c.byte(a+0x26)&14==6]
   if timing and not selector_hazard:
    targets=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0 and c.byte(a+0x25)==10 and c.byte(a+0x26)&14==8]
    if targets:selector_hazard=True
   if timing and selector_hazard and not timing.burst:
    hazards=[a for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0xA and c.byte(a+0x25)>=6 and c.byte(a+0x22)>0 and c.byte(a+0x23)>0]
    if hazards:targets=hazards
   snapshot=sorted(set(c.word(a+0x24)for a in actors))
   if snapshot!=laststate:
    if frame%60==0:states.append(dict(frame=frame,classes=snapshot));laststate=snapshot
  if targets and c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2 and not c.word(0xfe02):
   if fight_identity is None:fight_identity=c.byte(0xff97);fight_party_mode=c.word(0xff84)
   b=targets[0];targetframes+=1
   tx,ty=c.word(b+8),c.word(b+12)-8
   if encounter==7:tx=max(272,min(752,tx));ty=max(272,min(736,ty-16))
   c.word(0xd010,tx);c.word(0xd014,ty)
   c.byte(0xd02a,c.byte(0xd02a)|6);c.byte(0xd01e,14);c.byte(0xd01f,7);c.byte(0xd020,roll)
   c.word(0xd018,0);c.word(0xd01a,0x200)
   if encounter==7:
    # The 68000 can be between native physics and source commit at a host
    # video boundary. Guide both representations atomically, so a pending
    # source commit cannot restore the preceding physical position.
    c.word(0xa288,tx);c.word(0xa28a,0);c.word(0xa28c,ty);c.word(0xa28e,0)
    c.byte(0xa2a5,c.byte(0xa2a5)|16);c.byte(0xa287,6)
    c.word(0xa298,0);c.word(0xa29a,0);c.word(0xa29c,2);c.word(0xa29e,0)
    c.byte(0xa2a2,7);c.byte(0xa2a3,14)
  if timing:timing.prepare_burst(bool(hits)if encounter==7 else bool(selector_hazard and locals().get("hazards")))
  c.run(1)
  if owned_entry:assert not c.word(0x7bac),('Owned combat fault',frame,c.word(0x7bac))
  update=c.word(0xfe04)
  if update<last_update:resets+=1
  last_update=update;dead_frames+=int(c.byte(0xd005)>=6);restart_frames+=int(bool(c.word(0xfe02)))
  if os.environ.get('BOSS_TRACE')=='1'and frame<500 and (frame%30==0 or c.byte(0xd005)>=6):print('TRACE',frame,update,c.byte(0xd005),[c.word(0xd010),c.word(0xd014)],c.byte(0xfe12),c.word(0xfe02),flush=True)
  if timing:
   phase=laststate if encounter==7 else next((c.byte(a+0x25)for a in actors if c.word(a+6)==0x110 and c.byte(a+0x24)==0),"ending")
   timing.sample(phase)
  if frame>300 and c.byte(0xff8d)!=encounter:finished=True;break
 owned_exit=combat_finish(c,owned_entry,encounter,next_encounter=7 if encounter==6 else 0) if finished else None
 pictures.take('exit',defeat=finished)
 report=dict(owned_entry=owned_entry,owned_exit=owned_exit,mode=int(os.environ.get("BOSS_TEST_MODE","1")),selected_placeholder_identity=c.byte(0xff97),rom_sha256=hashlib.sha256(raw).hexdigest(),encounter=encounter,frames=frame+1,
  diagnostic_drawing_disabled=diagnostic,real_collisions=True,boss_health_and_phases_not_modified=True,player_flash_timers_held_for_collision_isolation=True,fight_placeholder_identity=fight_identity,fight_party_mode=fight_party_mode,guided_target_frames=targetframes,
  original_icon_peak=icon_peak,icon_lifecycle=icon_counts,health_changes=hits,states=states,encounter_exit=finished,final_encounter=c.byte(0xff8d),
  final_work=[c.word(work+i)for i in range(0,32,2)],
  actors=[dict(a=a,id=c.word(a+6),class_=c.word(a+0x24),phase=c.word(a+0x26),health=c.word(a+0x30),cooldown=c.word(a+0x2a),xy=[c.word(a+8),c.word(a+12)])for a in actors],
  update_counter_resets=resets,dead_frames=dead_frames,restart_frames=restart_frames,final_player_xy=[c.word(0xd010),c.word(0xd014)],native_updates=c.word(0xfe04),renderer_words=[c.word(a)for a in (0xf580,0xf582,0xf584,0xf59a,0xf59c,0xf59e,0xf5b0,0xf5b2)],
  timing_and_visuals_not_established=True)
 (ROOT/f'32x/generated/test-endgame-combat-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
 (ROOT/f'32x/generated/test-endgame-combat-{encounter}-mode-{report["mode"]}.json').write_text(json.dumps(report,indent=2)+'\n')
 if timing:
  report['busy_timing']=timing.result()
  (ROOT/f'32x/generated/test-endgame-busy-timing-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
  assert report['busy_timing']['passed'],report['busy_timing']
 print(json.dumps(report),flush=True)
 expected=int(os.environ.get('BOSS_TEST_MODE','1'));assert fight_identity==(expected if expected>=6 else 0) and fight_party_mode==(0 if expected>=6 else expected),report
 if encounter==7:
  defeated_phases={h['state']for h in hits if h['after']==65535}
  assert finished and c.byte(0xff8d)==0 and len(defeated_phases)==3 and not dead_frames,report
 else:
  assert finished and c.byte(0xff8d)==7 and icon_peak==5 and icon_counts[-1]['icons']==0 and not dead_frames,report
 assert targetframes>0,report
if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

