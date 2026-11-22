"""Selected retail launch sequence and proximity gating; no performance checks."""
import os,sys,struct,json,traceback,hashlib,ctypes as C
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def main(kind='swap',selection=0,time=2,clone=3):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 partner=kind!='solo'
 leader=clone if kind in('leader','tails','knuckles','solo','recovery')else 0
 follower=1 if kind in('tails','recovery')else 2 if kind=='knuckles'else 0 if kind=='leader'else clone
 mode=0 if not partner else 5 if kind=='knuckles'else 1
 c.word(0xff84,mode);c.byte(0xff97,clone+3 if not partner else 0)
 c.byte(0xffe3,leader+1 if partner else 0);c.byte(0xfff6,(follower or 7)if partner else 0)
 c.word(0xffe8,time);enter_stage(c,0x800)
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
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{clone}-{selection}-{time}-waiting.png'))
 if kind=='swap':
  for actor,callback in callbacks.items():c.word(actor,callback>>16);c.word(actor+2,callback)
  c.word(0xf500,6);c.word(0xd4b0,2904);c.word(0xd4b4,169);c.word(0xd4d4,0)
  before=c.byte(0xd02c);c.buttons={1};c.run(2);c.buttons.clear();c.run(2)
  assert c.byte(0xd02c)!=before,'Could not select placeholder as actual leader'
  leader,follower=follower,leader
 if partner:frozen(0xd4a0,c.word(pad+16)-160)
 frozen(0xd000,c.word(pad+16)+8)
 # Return the primary callback so the real held animation/control path runs.
 c.word(0xd000,callbacks[0xd000]>>16);c.word(0xd002,callbacks[0xd000]);c.run(4)
 assert c.byte(wheel+0x3f)&1 and c.word(0xf568)==wheel,'Leader did not latch on contact'
 frames=[];origin=c.word(pad+16)+8;tag=c.byte(0xd02c)
 for tick in range(20):
  c.buttons={6,8}if tick<10 else{7,1,0};c.run(1)
  assert c.word(0xd010)==origin,'Pad lock allowed physical movement'
  assert c.byte(0xd02c)==tag,'Pad lock allowed a leader swap'
  assert c.byte(0xd020)==2 and c.byte(0xd02a)&4,'Held player is not a rolling ball'
  frames.append(c.byte(0xd022))
 c.buttons.clear()
 assert len(set(frames))>=3 and sum(a!=b for a,b in zip(frames,frames[1:]))>=6,('Ball animation did not spin quickly',frames)
 if partner:
  c.run(120);assert c.word(wheel+0x30)==14 and c.word(wheel+0x32)==0,'Pad did not wait for follower'
  assert not c.byte(wheel+0x3f)&2,'Distant follower was captured remotely'
  if kind=='recovery':
   c.word(0xf500,2);c.byte(0xd4a4,c.byte(0xd4a4)&0x7f)
  else:frozen(0xd4a0,c.word(pad+16)+48)
  if kind=='knuckles':
   c.byte(0xf538,3);c.run(4)
   assert c.byte(wheel+0x3f)&2 and c.byte(0xf538)==0,'Knuckles ability animation was not released on latch'
  c.word(0xd4a0,callbacks[0xd4a0]>>16);c.word(0xd4a2,callbacks[0xd4a0]);c.run(5)
  if kind=='recovery':
   for _ in range(600):
    if c.byte(wheel+0x3f)&2:break
    c.run(1)
   else:raise AssertionError('Respawning follower could not join locked leader')
  assert c.byte(wheel+0x3f)&2 and c.word(0xf56a)==wheel,'Nearby follower did not latch'
  assert c.byte(0xd4c0)==2 and c.byte(0xd4ca)&4,'Follower did not become a ball'
 c.save_frame(str(ROOT/f'TEMPfolder/launch-spin-{kind}-{clone}-{selection}-held.png'))
 for _ in range(100):
  c.run(1)
  if c.word(wheel+0x30)==15:break
 else:raise AssertionError('Latched party failed to start ride')
 assert c.word(wheel+0x34)==0
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def native_pc():
  assert c.dll.retro_serialize(buf,size);return struct.unpack_from('<I',buf.raw,81)[0]
 def verify_colors():
  l=(ROOT/'32x/generated/sh2.lst').read_text()
  import re
  lab=lambda name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',l,re.M)[1],16)&0x3ffff
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12;parts={}
  while at+5<size:
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if k in(36,38):
    d=bytearray(n);d[::2]=raw[at+1:at+n:2];d[1::2]=raw[at:at+n:2];parts[k]=d
   at+=n
  ram=parts[36];pal=struct.unpack_from('>256H',ram,lab('BGPalette'));hardware=struct.unpack('>256H',parts[38]);pairs=ram[lab('SpritePairTables'):lab('SpritePairTables')+1024]
  names=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio'];colors=json.loads((ROOT/'32x/generated/clone-palettes.json').read_text())['rgb555']
  for actor,species in([(0xd000,leader),(0xd4a0,follower)]if partner else[(0xd000,leader)]):
   if species<3:continue
   tag=c.byte(actor+0x2c)
   from verify_life_icons import source as life_source
   label=ram[lab('HudPixels')+7040+tag*1408:lab('HudPixels')+8448+tag*1408]
   glyphs=ram[lab('HudGlyphPixels')+3072+tag*128:lab('HudGlyphPixels')+3200+tag*128]+ram[lab('HudGlyphPixels')+3328+tag*64:lab('HudGlyphPixels')+3392+tag*64]
   for y,row in enumerate(life_source(species)):
    for x,color in enumerate(row):
     slot=label[y*44+x]if x<40 else glyphs[(x-40)//8*64+y*8+(x-40)%8]if y<8 else 0
     assert (pal[slot]if slot else None)==color,('Life icon bank after launch',species,tag,x,y,slot,hex(pal[slot]),hex(color or 0),c.byte(0xff97),c.byte(0xffe3),c.byte(0xfff6))
     if slot and c.word(0xfe10)!=0x800:assert hardware[slot]==color,('Life icon hardware palette after launch',species,x,y,hex(hardware[slot]),hex(color))
   for i,color in enumerate(colors[names[species]][1:],1):
    slot=pairs[tag*512+i*34]
    assert pal[slot]==color and hardware[slot]==color,('Destination clone color',kind,clone,selection,actor,i,hex(pal[slot]),hex(hardware[slot]),hex(color))
 verify_colors()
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
   assert c.word(0xd010)==x+8,('Leader did not ride pad after callback completed',hex(pc),hex(address('World_LaunchHoldImpl')),x,c.word(0xd010))
   if partner:assert c.word(0xd4b0)==x+8,'Follower did not ride pad after callback completed'
   settled_checks+=1
  if f in(20,60):c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{clone}-{selection}-{time}-ride{f}.png'))
 assert settled_checks>=40
 assert launched and positions[-1]>=0x1158 and max(speeds)==15 and all(1<=v<=15 for v in speeds)
 signed=lambda v:v-65536 if v&32768 else v
 postlaunch_steps=[]
 for actor in([0xd000,0xd4a0]if partner else[0xd000]):
  # A video snapshot can land after the first physics callback following
  # ejection. Reconstruct the exact initial vector from measured X travel
  # and the native +0x38 gravity applied on each completed airborne step.
  delta=c.word(actor+16)-(positions[-1]+8)
  assert delta>=0 and delta%15==0 and delta//15<=2,('Unexpected postlaunch travel',actor,delta)
  steps=delta//15
  assert(signed(c.word(actor+24)),signed(c.word(actor+26)))==(0xf00,-0xc00+0x38*steps),('Ejection/physical gravity vector',actor,steps)
  postlaunch_steps.append(steps)
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{clone}-{selection}-{time}-eject.png'))
 c.run(8);assert c.word(0xd010)>positions[-1] and signed(c.word(0xd014))<169,'Ejection did not continue into physical flight'
 c.save_frame(str(ROOT/f'TEMPfolder/launch-{kind}-{clone}-{selection}-{time}-flight.png'))
 for _ in range(600):
  c.run(1)
  if c.word(0xfe10)!=0x800:break
 assert c.word(0xfe10)==[0x200,0x300,0x400,0x600,0x500][selection],('Wrong attraction',selection,c.word(0xfe10))
 c.run(600) # Wait for the actual destination bank/character initialization.
 assert c.byte(0xf600)==12 and not c.word(0xfe02),'Destination did not finish loading'
 expected_choice=follower or 7
 if partner:
  assert c.byte(0xffe3)==leader+1 and c.byte(0xfff6)==expected_choice,('Actual leader/party reverted',kind,clone,c.byte(0xffe3),c.byte(0xfff6))
 verify_colors()
 c.save_frame(str(ROOT/f'TEMPfolder/launch-spin-{kind}-{clone}-{selection}-destination.png'))
 result=dict(passed=True,kind=kind,selection=selection,time=time,waited_for_party=True,leader_latched_and_controls_locked=True,fast_ball_frames=frames,actual_leader_preserved=True,destination_rgb555_verified=True,life_icon_banks_before_after_launch=True,clone=clone,retail_charge_frames=60,ride_frames=len(positions),settled_position_checks=settled_checks,inflight_samples_excluded=inflight_samples,maximum_pad_speed=max(speeds),launch_x=positions[-1],ejection_velocity=[3840,-3072],postlaunch_physics_steps_at_snapshot=postlaunch_steps,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
 (ROOT/f'32x/generated/launch-spin-{kind}-{clone}-{selection}-{time}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
