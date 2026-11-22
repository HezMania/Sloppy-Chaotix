"""Selected retail launch sequence and proximity gating; no performance checks."""
import os,sys,struct,json,traceback,hashlib,ctypes as C
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def main(kind='solo',selection=0,time=2):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 partner=kind in('pair','swap','missing')
 c.word(0xff84,1 if partner else 0);c.byte(0xffe3,1);c.byte(0xfff6,1 if partner else 0);c.word(0xffe8,time);enter_stage(c,0x800)
 c.word(0xf700,2540);c.word(0xf704,0);seed_grounded_spawn(c,2700,169)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 wheel=None
 for _ in range(900):
  c.run(1)
  if wheel is None:wheel=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14),None)
  if wheel and c.word(wheel+0x30)==7:break
 assert wheel and c.word(wheel+0x30)==7
 code=struct.pack('>HI',0x4ef9,address('DisplaySprite'))
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 actors=[0xd000]+([0xd4a0]if partner else[]);callbacks={a:ptr(a)for a in actors}
 def frozen(a,x):
  c.word(a,0xffff);c.word(a+2,0xf5c0);c.word(a+16,x);c.word(a+18,0);c.word(a+20,188-c.byte(a+0x1e));c.word(a+22,0);c.word(a+24,0);c.word(a+26,0);c.word(a+28,0);c.byte(a+0x2a,0)
 # One ordinary bumper contact starts the existing selection/curtain sequence.
 frozen(0xd000,c.word(wheel+16)-24);c.word(0xd014,c.word(wheel+20));c.run(3)
 assert c.word(wheel+0x30)==8
 frozen(0xd000,2832)
 if partner:frozen(0xd4a0,2864)
 c.word(0x9fa4,selection);c.word(0x9fa8,0)
 for _ in range(800):
  c.run(1)
  if c.word(wheel+0x30)==14:
   pad=c.word(wheel+0x3a)
   if pad and c.word(pad+0x30)==1:break
 else:raise AssertionError('Launch pad did not arrive')
 c.run(240);assert c.word(wheel+0x30)==14 and c.word(0xfe10)==0x800,'Automatic launch before party reaches pad'
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{selection}-{time}-waiting.png'))
 if kind=='swap':
  for a,callback in callbacks.items():c.word(a,callback>>16);c.word(a+2,callback)
  c.word(0xf500,6);c.word(0xd4b0,c.word(pad+16)-72);c.word(0xd4b4,173);c.word(0xd4d4,0)
  before=c.byte(0xd02c);c.buttons={1};c.run(2);c.buttons.clear();c.run(2);assert c.byte(0xd02c)!=before,'Could not prepare swapped leader'
  for a in actors:frozen(a,c.word(pad+16)+8)
 frozen(0xd000,c.word(pad+16)+8)
 if partner:
  if kind=='missing':c.word(0xd4a0,0);c.word(0xd4a2,0)
  else:
   frozen(0xd4a0,c.word(pad+16)-160);c.run(120)
   assert c.word(wheel+0x30)==14 and c.word(wheel+0x32)==0,'Did not wait for distant follower'
   frozen(0xd4a0,c.word(pad+16)+48)
 # Charge remains cancellable until the actual ride capture.
 c.run(25);assert c.word(wheel+0x30)==14 and 0<c.word(wheel+0x32)<60
 frozen(0xd000,c.word(pad+16)+100);c.run(3);assert c.word(0xd010)==c.word(pad+16)+8,'Latched leader escaped the pad'
 frozen(0xd000,c.word(pad+16)+8)
 c.run(30);c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{selection}-{time}-charging.png'))
 for a,callback in callbacks.items():
  if kind=='missing'and a==0xd4a0:continue
  c.word(a,callback>>16);c.word(a+2,callback)
 for _ in range(120):
  c.run(1)
  if c.word(wheel+0x30)==15:break
 else:raise AssertionError('Party on pad failed to start ride')
 assert c.word(wheel+0x34)==0
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def native_pc():
  assert c.dll.retro_serialize(buf,size);return struct.unpack_from('<I',buf.raw,81)[0]
 speeds=[];positions=[];launched=False;settled_checks=0;inflight_samples=0
 for f in range(150):
  c.run(1);x=c.word(pad+16);positions.append(x)
  if c.word(wheel+0x34):
   launched=True;break
  speeds.append(c.word(wheel+0x32));assert abs(c.word(0xd010)-c.word(0xf700)-168)<=16,'Camera failed to follow launch ride'
  pc=native_pc()
  inflight=(address('World_LaunchTravel')<=pc<address('World_LaunchCameraStep')or address('CTTZ_SnapActor')<=pc<address('CTTZ_SnapAbove')or address('World_LaunchHoldImpl')<=pc<address('Combi_CommitPartyRoles'))
  if inflight:inflight_samples+=1
  else:
   assert c.word(0xd010)==x+8,'Leader did not ride pad after callback completed'
   if partner and kind!='missing':assert c.word(0xd4b0)==x+8,'Follower did not ride pad after callback completed'
   settled_checks+=1
  if f in(20,60):c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{selection}-{time}-ride{f}.png'))
 assert settled_checks>=40
 assert launched and positions[-1]>=0x1158 and max(speeds)==15 and all(1<=v<=15 for v in speeds)
 signed=lambda v:v-65536 if v&32768 else v
 postlaunch_steps=[]
 for actor in([0xd000,0xd4a0]if partner and kind!='missing'else[0xd000]):
  # A video snapshot can land after the first physics callback following
  # ejection. Reconstruct the exact initial vector from measured X travel
  # and the native +0x38 gravity applied on each completed airborne step.
  delta=c.word(actor+16)-(positions[-1]+8)
  assert delta>=0 and delta%15==0 and delta//15<=2,('Unexpected postlaunch travel',actor,delta)
  steps=delta//15
  assert(signed(c.word(actor+24)),signed(c.word(actor+26)))==(0xf00,-0xc00+0x38*steps),('Ejection/physical gravity vector',actor,steps)
  postlaunch_steps.append(steps)
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{selection}-{time}-eject.png'))
 c.run(8);assert c.word(0xd010)>positions[-1] and signed(c.word(0xd014))<169,'Ejection did not continue into physical flight'
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{selection}-{time}-flight.png'))
 for _ in range(600):
  c.run(1)
  if c.word(0xfe10)!=0x800:break
 assert c.word(0xfe10)==[0x200,0x300,0x400,0x600,0x500][selection],('Wrong attraction',selection,c.word(0xfe10))
 result=dict(passed=True,kind=kind,selection=selection,time=time,waited_for_party=True,leader_latched_on_contact=True,retail_charge_frames=60,ride_frames=len(positions),settled_position_checks=settled_checks,inflight_samples_excluded=inflight_samples,maximum_pad_speed=max(speeds),launch_x=positions[-1],ejection_velocity=[3840,-3072],postlaunch_physics_steps_at_snapshot=postlaunch_steps,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
 (ROOT/f'32x/generated/world-launch-{kind}-{selection}-{time}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
