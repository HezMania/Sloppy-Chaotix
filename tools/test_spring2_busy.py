"""Real spring callbacks, both moving players and 32-ring bursts at fixed timing."""
import hashlib,json,os,re,struct,sys,traceback
from test_mm_32x import coherent_native_source
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1]

def scenario(region,zone,mode,site="resident"):
 assert site in ("resident","launch")
 path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff00,zone<<8);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2 and c.word(0xfe10)==zone<<8 and c.word(0xfe02)==0
 labels=['TTZSpring','Springs','BBZSpring','SSZSpring','AASpring','MMSpring','CTTZSpring','IslandSpring']
 slots=[a for a in range(0xd940,0xf500,74) if not ptr(a)]
 assert len(slots)>=37
 spring=address(labels[zone]);maps={};objects=[]
 x,y=c.word(0xd010),c.word(0xd014)
 facing=int(os.environ.get('SPRING_TEST_FACING','0'));assert facing in(0,1)
 for actor in(0xd000,0xd4a0):c.byte(actor+0x2a,(c.byte(actor+0x2a)&254)|facing)
 for i in range(4):
  a=slots[i];blank(a);put(a,spring);c.word(a+16,x+((-120,-80,80,120) if site=="resident" else (-80,-40,0,40))[i]);c.word(a+20,y+24);c.byte(a+0x2c,2 if zone==0 else 0);objects.append(a)
 c.run(2)
 if facing:assert all(c.byte(a+0x2a)&1 for a in(0xd000,0xd4a0)), 'Left-facing spring setup changed before launch measurement'
 ring=address('RingLoss');a=slots[4];blank(a);put(a,ring);c.word(a+16,c.word(0xf700)+160);c.word(a+20,c.word(0xf704)+64);c.word(0xfe20,99)
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();pose_labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('PackedFrame','Command','TailsCommands','DrawTarget','ObjectArtBank')}
 publication=((address('Mars_Publish'),address('Mars_SendStage')),(address('Mars_ReadPose'),address('Mars_TailFrameIDs')))
 submitted=decoded=safe_samples=raw_visible=early_left_packets=0;committed=False;stalls=[];visibility_trace=[];previous_native=c.word(0xfe04)
 state=RenderState(c);native=c.word(0xfe04);first=previous=state.sample()[0];held=longest=peak=visible=normal=0;poses=set();vy=set();peak_timer=0
 # First 32 burst frames stay unchanged; then walk off the spring heads.
 # All measured frames retain normal physics and follower AI.
 for frame in range(600):
  if site=="launch" and zone!=7 and frame==32:c.buttons.add(7)
  if site=="launch" and zone!=7 and frame==92:c.buttons.discard(7)
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);current,_=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  now=c.word(0xfe04)
  if now==previous_native or held:
   raw=state.buffer.raw;master=slave=0;at=12
   while at+5<len(raw):
    kind,length=struct.unpack_from('<BI',raw,at);at+=5
    if kind==26:master=struct.unpack_from('<I',raw,at+64)[0]
    if kind==29:slave=struct.unpack_from('<I',raw,at+64)[0]
    at+=length
   stalls.append(dict(frame=frame,native_same=now==previous_native,hold=held,master_pc=master,slave_pc=slave,native_pc=struct.unpack_from('<I',raw,81)[0],actor_positions=[[c.word(a+16),c.word(a+20)]for a in(0xd000,0xd4a0)],camera=[c.word(0xf700),c.word(0xf704)]))
  previous_native=now
  raw_visible+=int(c.word(0xf586)&6==6);raw=state.buffer.raw;sample=coherent_native_source(raw,c.word(0xf586),publication)
  if sample is not None:committed=sample;safe_samples+=1
  submitted+=committed;at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+length]
    def word(n,delta=0):p=pose_labels[n]+delta;return data[p+1]<<8|data[p]
    p=pose_labels['DrawTarget'];target=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    if frame<16:early_left_packets+=bool(word('PackedFrame')&0x80)and bool(word('TailsCommands',2)&1)
    both=bool(word('PackedFrame')&127)and bool(word('TailsCommands')&0x200)and(target!=0 or bool(word('Command')&0x200));decoded+=both
    if not both and len(visibility_trace)<24:visibility_trace.append(dict(frame=frame,native_flags=c.word(0xf586),packed=word('PackedFrame'),tails=word('TailsCommands'),target=target,camera=[c.word(0xf700),c.word(0xf704)],actors=[dict(x=c.word(a+16),y=c.word(a+20),height=c.byte(a+30),flash=c.word(a+52),status=c.byte(a+42),routine=c.byte(a+5),control=c.byte(a+0x40))for a in(0xd000,0xd4a0)],follower_cpu=c.word(0xf500)))
    break
   at+=length
  expected_bank=zone if zone>=6 else (5 if c.word(0xff8e)&6==6 else 4)if zone==5 else zone-1 if zone>=2 else 0
  p=pose_labels['ObjectArtBank'];active_bank=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big');assert active_bank==expected_bank,('Spring source bank',zone,active_bank,expected_bank)
  peak=max(peak,sum(ptr(a)==ring for a in range(0xd940,0xf500,74)))
  visible+=any(ptr(a) and c.byte(a+4)&128 for a in objects)
  poses.update(c.byte(a+0x22) for a in objects if ptr(a))
  peak_timer=max(peak_timer,max(c.word(a+0x32) for a in objects if ptr(a)) if any(ptr(a) for a in objects) else 0)
  vy.add(c.word(0xd01a));normal+=c.byte(0xd005)==2 and c.byte(0xd4a5)==2
 r=dict(region=region,zone=zone,mode=mode,site=site,initial_facing=facing,rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,visible_spring_frames=visible,normal_player_frames=normal,spring_poses=sorted(poses),peak_spring_visual_timer=peak_timer,normal_gameplay=True,launch_input_schedule='Right frames 32..91, otherwise neutral' if site=='launch' and zone!=7 else 'neutral',production_deferred_stage_transaction=True,expected_object_art_bank=expected_bank,raw_both_visible=raw_visible,submitted_both_visible=submitted,decoded_both_visible=decoded,coherent_samples=safe_samples,early_left_pose_packets=early_left_packets,visibility_trace=visibility_trace,stalls=stalls)
 (ROOT/f"32x/generated/test-spring2-busy-{region}-{zone}-{mode}-{site}{'-left' if facing else ''}.json").write_text(json.dumps(r,indent=2)+'\n')
 assert r['gameplay_updates']>=598 and r['presented_frames']>=598 and longest<=1,r
 assert peak==32 and normal>=598,r
 assert submitted>=598 and decoded>=598 and safe_samples>=100,r
 if site=="resident":assert visible>=100,r
 else:assert visible>0 and peak_timer>0,r
 if facing:assert early_left_packets==16,r
 assert path.read_bytes()==image
 print('REPORT '+json.dumps(r),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4] if len(sys.argv)>4 else "resident");os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

