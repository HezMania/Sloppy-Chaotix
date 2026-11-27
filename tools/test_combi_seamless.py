"""Selected groups1–3: original-style catcher, shuffled identities and real Z80 cue."""
import os,sys,json,hashlib,ctypes as C,struct,re,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from mm_busy_fixture import seed_grounded_spawn
from test_level_entry import enter_stage
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def main(choice,time,leader=0,kind="pair",entryx=1440):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720)
 __import__('test_32x_sonic').wait_mapped_title(c)
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xffe8,time);c.word(0xfe02,1);c.run(480)

 if kind!="solo":
  initial_follower=1 if leader!=1 else 2
  initial_leader=leader
  if kind=="swap":initial_leader=0;initial_follower=leader
  c.byte(0xffe3,initial_leader+1);c.byte(0xfff6,initial_follower if initial_follower else 7)
  c.word(0xff84,5 if 2 in(initial_leader,initial_follower)else 3 if initial_leader==1 else 1)
  enter_stage(c,0x800)
  if kind=="swap":
   # A only swaps when both actors are on screen. Stage both before the
   # actual input; the old fixture left the leader at the distant spawn.
   c.word(0xf700,1552);seed_grounded_spawn(c,1712,169)
   c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0)
   c.run(8);previous_channel=c.byte(0xd02c)
   c.buttons.add(1);c.run(2);c.buttons.clear();c.run(2)
   assert c.byte(0xd02c)!=previous_channel,'On-screen A input did not swap leaders'
 c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
 def tap(button,settle=2):c.buttons.add(button);c.run(1);c.buttons.clear();c.run(settle)
 syms={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())}
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def z80():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<size:
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==4:return raw[at:at+length]
   at+=length
  raise AssertionError('Missing Z80')
 def tempo():return z80()[syms['zCurrentTempo']]
 entry_empty=[];prize_centers=[]
 def start():
  c.word(0xf700,entryx)
  tap(5,1);previous=None
  for f in range(169):
   c.run(1);state=c.word(root+0x30)
   if state==9 and previous==9 and f>8:
    prizes={a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_CombiPrize')}
    queued=set()
    for q in range(0xac00,0xb000,128):
     count=c.word(q)
     if count<=126:queued.update(c.word(q+2+i)for i in range(0,count,2))
    assert not prizes&queued,('Prize visible while entering empty claw',prizes&queued)
    entry_empty.append(f)
   previous=state
  assert c.word(root+0x30)==1, ('Entry',c.word(root+0x30),c.word(0xf704),c.word(root+20))
  order=[c.byte(0x9fb4+i)for i in range(6)];assert sorted(order)==[i for i in range(1,8)if i!=(leader or 7)],(leader,order)
  assert c.word(0xf704)==144 and c.word(0xf700)==1552
  assert c.word(0xd010)==1600 and c.word(0xd014)==(173 if leader==1 else 169)
  assert not any(ptr(a)==address('World_CombiLabel') for a in range(0xd940,0xf500,74))
  assert tempo()==0x0f,('Catcher cue',tempo())
  prizes=sorted((c.word(a+0x38),c.word(a+16)-c.word(0xf700),c.word(a+20))for a in range(0xd940,0xf500,74)if ptr(a)==address('World_CombiPrize'))
  assert prizes==[(i,40+48*i,341)for i in range(6)],('Centered prize bay',prizes)
  prize_centers.append([x for i,x,y in prizes])
  return order

 original_tags=(c.byte(0xd02c),c.byte(0xd4cc))
 original_partner=ptr(0xd4a0)
 orders=[]
 for _ in range(1):
  order=start();orders.append(order);xs=[];directions=set()
  for frame in range(140):
   c.run(1);x=c.word(root+16);xs.append(x);directions.add(c.word(0x9fba));assert 1592<=x<=1832
  assert max(xs)==1832 and min(xs)==1592 and directions=={4,65532}
  c.buttons={6};c.run(70);assert c.word(root+16)==1592,'Held left did not steer/clamp'
  c.buttons={7};c.run(70);assert c.word(root+16)==1832,'Held right did not steer/clamp'
  c.buttons.clear()
  c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-sweep.png'))
  tap(1,120);assert c.word(root+0x30)==0 and c.word(0x9fa0)==0
  assert (c.byte(0xd02c),c.byte(0xd4cc))==original_tags and ptr(0xd4a0)==original_partner,'Cancellation changed the existing pair'
  assert tempo()==[0x35,0x26,0x46,0x25][time//2],('Hub cue restore',time,tempo())
 order=start();orders.append(order);target=1592+48*order.index(choice)
 for _ in range(160):
  x=c.word(root+16);velocity=c.word(0x9fba);velocity=velocity-65536 if velocity&32768 else velocity
  if x+2*velocity==target:break
  c.run(1)
 else:raise AssertionError(('Could not time target',choice,target))
 c.buttons.add(8);c.run(2);c.buttons.clear();assert c.word(root+0x30) in(2,3) and c.word(root+16)==target,('Timed stop',choice,c.word(root+0x30),c.word(root+16),target)
 slot=c.word(root+0x3a);assert order[slot]==choice

 # A running object and unrelated hub values must survive the handoff.
 sent=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
 for n,v in enumerate(bytes.fromhex('5278a3f04e75')):c.byte(0xa3c0+n,v)
 c.word(0xa3f0,100);c.word(sent,0xff);c.word(sent+2,0xa3c0)
 c.word(0xfe26,0);c.word(0xfe28,12345);c.word(0xfe20,42)
 c.word(0xa3f2,0x5a3c)

 def claw_gold(cx=None,cy=None):
  raw,w,h,pitch,fmt=c.frame;cx=c.word(root+16)-c.word(0xf700)if cx is None else cx;cy=c.word(root+20)-c.word(0xf704)if cy is None else cy;count=0
  for y in range(max(0,cy-36),min(h,cy+36)):
   for x in range(max(0,cx-36),min(w,cx+36)):
    if fmt==1:b,g,r,_=raw[y*pitch+x*4:y*pitch+x*4+4]
    else:
     v=struct.unpack_from('<H',raw,y*pitch+x*2)[0];r=((v>>11)&31)*255//31;g=((v>>5)&63)*255//63;b=(v&31)*255//31
    count+=r>=150 and g>=100 and b<120
  return count
 gold=[];states={2};captures=set();cord_frames=set()
 for frame in range(700):
  lastx=c.word(root+16)-c.word(0xf700);lasty=c.word(root+20)-c.word(0xf704)
  c.run(1);state=c.word(root+0x30);states.add(state)
  assert c.word(0xfe02)==0 and c.byte(0xf600)==12,'Hub restart/fade requested'
  assert ptr(sent)==0xffa3c0 and c.word(0xa3f2)==0x5a3c,'Running level object/state reset'
  assert c.word(0xfe28)==12345 and c.word(0xfe20)==42,'Score/rings reset' 
  cord=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_ClawCord')),None)
  if cord:cord_frames.add(c.byte(cord+0x22))
  if state not in captures and state in range(3,9):c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-state{state}.png'));captures.add(state)
  if state==8:
   gold.append(claw_gold());assert gold[-1]>=5,'Claw disappeared during live bank handoff'
  if state==0 and c.byte(0xfff6)==choice:
   gold.append(max(claw_gold(lastx,lasty),claw_gold()));assert gold[-1]>=5,'Claw disappeared at handoff completion'
   break
 assert c.byte(0xffe3)==leader+1
 assert c.byte(0xfff6)==choice and set(range(2,9))<=states,(choice,states,c.byte(0xfff6))
 assert len(cord_frames)>=4,('Cord did not extend through source phases',cord_frames)
 assert c.word(0xa3f0)>100 and c.byte(0xfff7)==0,(c.word(0xa3f0),c.byte(0xfff7))
 c.run(100);c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-delivered.png'));assert ptr(0xd4a0)==address('TailsFollower')and c.byte(0xd4a5)==2
 from combi_sprite_liveness import check as check_liveness
 sprite_liveness=[check_liveness(c)]
 assert tempo()==[0x35,0x26,0x46,0x25][time//2]
 expected=(1,0)if (leader==1 or (choice==2 and leader!=2))else(0,1)
 assert(c.byte(0xd02c),c.byte(0xd4cc))==expected
 c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0);tap(1);assert c.byte(0xd02c)==expected[1]
 enter_stage(c,0x100);assert c.byte(0xfff6)==choice and ptr(0xd4a0)==address('TailsFollower')
 result=dict(sprite_liveness=sprite_liveness,passed=True,empty_entry_frames_checked=len(entry_empty),prize_screen_centers=prize_centers,minimum_visible_claw_gold_pixels=min(gold),seamless_no_restart=True,hub_objects_score_rings_preserved=True,fixed_camera_x=1552,entry_camera_x=entryx,leader=leader,choice=choice,kind=kind,time=time,decks=orders,unique_partners_every_deck=True,automatic_source_speed_4=True,automatic_bounce=True,timed_grid_stop=target,delivery_states=sorted(states),real_partner_delivered=True,cancellation_preserves_existing_pair=True,original_cord_phases=sorted(cord_frames),leader_swap=True,stage_transition=True,catcher_cue=True,cancel_and_delivery_restore_hub_music=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
 (ROOT/f'32x/generated/test-combi-live-{leader}-{choice}-{kind}-{time}-{entryx}.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',result,flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)


