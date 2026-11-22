"""Actual placed MM controllers, native players and unfrozen scenery/camera."""
import ctypes as C
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
from import_mm_objects import source
ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74

@lru_cache(None)
def _pose_layout():
 text=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',str(ROOT/'32x/generated/sh2.lst'))).read_text()
 names=('ObjectWorkerStatus','ObjectArtBank','DrawTarget','Command','TailsCommands','ObjectFrameCount','ObjectFrame','ReadCommand','DrawActors','PrepareBuffer','WaitVBlank','PackedFrame')
 labels={name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)for name in names}
 labels['capture_start']=int(re.search(r'^([0-9A-F]+)[^\n]*mov\.l\s+#CaptureObjects,r0',text,re.M)[1],16)
 frames=json.loads((ROOT/'32x/generated/mm-render-source.json').read_text())['public_models'];labels['widget_models']={frames['MM_Frame_234_0'],frames['MM_Frame_234_1']}
 return labels

def coherent_pose_sample(core):
 """Return widget/Sonic/Tails worldX from one coherent captured packet, or None.

 Command is temporarily borrowed by DrawActors. ObjectFrame is captured before
 DecodeFrame. Restrict samples to decoded worker phases, completed presentation,
 or ReadCommand's prefix before it captures the next object list.
 """
 if not hasattr(core,'_mm_pose_buffer'):
  core.dll.retro_serialize_size.restype=C.c_size_t
  size=core.dll.retro_serialize_size();core._mm_pose_buffer=(size,C.create_string_buffer(size))
 size,buffer=core._mm_pose_buffer
 assert core.dll.retro_serialize(buffer,size)
 raw=buffer.raw;at=12;ram=cpu=None
 while at+5<size:
  kind,length=struct.unpack_from('<BI',raw,at);at+=5
  if not length:break
  if kind==26:cpu=raw[at:at+length]
  elif kind==36:
   data=raw[at:at+length];ram=bytearray(length);ram[::2]=data[1::2];ram[1::2]=data[::2]
  at+=length
 assert cpu is not None and ram is not None
 labels=_pose_layout()
 def addr(name):return labels[name]&0x3ffff
 def word(a,signed=False):return int.from_bytes(ram[a:a+2],'big',signed=signed)
 def long(name):return int.from_bytes(ram[addr(name):addr(name)+4],'big')
 if long('ObjectArtBank')not in(4,5):return None
 pc=struct.unpack_from('<I',cpu,64)[0];worker=long('ObjectWorkerStatus')
 read_prefix=labels['ReadCommand']<=pc<labels['capture_start']
 completed=labels['WaitVBlank']<=pc<labels['PackedFrame']
 drawing=1<=worker<=6 and long('DrawTarget')==0 and not(labels['DrawActors']<=pc<labels['PrepareBuffer'])
 if not(read_prefix or completed or drawing):return None
 command=addr('Command');tails=addr('TailsCommands')
 if not(word(command)&0x200 and word(tails)&0x200):return None
 count=long('ObjectFrameCount');assert count<=128,('Malformed committed object count',count)
 widgets=[]
 for n in range(count):
  a=addr('ObjectFrame')+n*6;tag=word(a+4)
  if tag&0xc000==0x8000 and tag&255 in labels['widget_models']:widgets.append(word(a))
 if len(widgets)!=1:return None
 camera=word(command+12)&0x3fff
 return widgets[0],(word(command+4,True)+camera)&65535,(word(tails+4,True)+camera)&65535

def scenario(region='auto',mode_override=None,after_trip=None,stage_filter=None):
 path=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 trace=bool(os.environ.get('MM_TRIP_TRACE'));tracefile=ROOT/f'TEMPfolder/mm-trip-heartbeat-{region}.json';steps=0
 def step(n):
  nonlocal steps
  for _ in range(n):
   if trace:
    nodes=[(hex(a),c.byte(a+0x2c),c.byte(a+0x3c),c.word(a+16),c.word(a+20),c.word(a+0x30)) for a in range(P+32*74,P+128*74,74) if (c.word(a)<<16|c.word(a+2))==address('MM_Obj234')]
    tracefile.write_text(json.dumps(dict(steps=steps,gamemode=c.byte(0xf600),level=c.word(0xfe10),native=c.word(0xfe04),owners=[c.word(0xf568),c.word(0xf56a)],players=[[c.word(a+16),c.word(a+20),hex(c.word(a)<<16|c.word(a+2))] for a in(P,Q)],camera=[c.word(0xf700),c.word(0xf704)],BG=[c.word(0xf708),c.word(0xf70c)],motion=[c.word(0x9f20+i) for i in range(0,32,2)],controllers=nodes)))
   c.run(1);steps+=1
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def setup(a,x,y):
  long(a,address('TTZ_Return'));c.word(a+16,x);c.word(a+18,0);c.word(a+20,y);c.word(a+22,0)
  c.byte(a+5,2);c.byte(a+0x2a,2)
  for off in(0x18,0x1a,0x1c):c.word(a+off,0)
 step(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 results=[]
 for act in range(1,6):
  if stage_filter is not None and act not in stage_filter:continue
  commands=[(x,y,s) for x,y,k,s in source(act,1) if k==0x234]
  mode=mode_override if mode_override is not None else(1 if act&1 else 3)
  c.word(0xff84,mode);c.word(0xff8e,2);c.word(0xfe10,0x500+act-1);c.byte(0xfe30,0);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(P+5)==2,('entry',act,c.byte(0xf600))
  primary,partner=pointer(P),pointer(Q)
  for x,y,sub in commands:
   print('Starting real trip',act,sub,flush=True)
   c.byte(0xf744,0);c.word(0xf700,max(0,x-160));c.word(0xf702,0);c.word(0xf704,max(0,y-128));c.word(0xf706,0)
   setup(P,x,y-20);setup(Q,x+64,y-90)
   seen=None
   for t in range(200):
    c.byte(0xfe2d,1);c.word(P+0x34,0);c.word(Q+0x34,0)
    nodes=[a for a in range(P+32*74,P+128*74,74) if pointer(a)==address('MM_Obj234') and c.byte(a+0x2c)==sub]
    if nodes:
     seen=nodes[0];setup(P,c.word(seen+16),c.word(seen+20)-20)
    step(1)
    if c.word(0xf568):break
   print('Captured real trip',act,sub,hex(seen or 0),flush=True)
   assert seen is not None and c.word(0xf568)==seen and c.word(0xf56a)==(seen if mode&1 else 0),('real placement capture',act,sub,seen,c.word(0xf568),c.word(0xf56a),c.byte(0x9f29))
   assert c.byte(seen+0x2c)==sub,('Room identity overwritten during capture',act,sub,c.byte(seen+0x2c))
   respawn_identity=c.byte(seen+0x47)
   collision_metadata=bytes(c.byte(seen+offset)for offset in range(0x28,0x2c))
   assert collision_metadata[:2]==b'\0\0',('Room became a damage/pickup object during capture',act,sub,collision_metadata.hex())
   # Independent original command operands, applied to the actual live BG.
   # This catches a correct-looking journey committing a different room.
   operands=bytes.fromhex(('0e0c0b010002','0204070200fc','0204070200fc','000507020004','0e0d08020800','010107020004','010a07020004','160c0803f800')[sub//2])
   sx,sy,wm,hm=operands[:4];dx,dy=struct.unpack('bb',operands[4:6])
   layout=address('v_lvllayout')&65535
   # BG row pointers deliberately wrap, so row16 can alias row0. Simulate
   # memory addresses rather than independent rows to retain that overlap.
   rows=[c.word(layout+10+4*y)for y in range(32)]
   expected_bg={row+x:c.byte(row+x)for row in rows for x in range(32)}
   for by in range(sy,sy+hm+1):
    for bx in range(sx,sx+wm+1):expected_bg[rows[by+dy]+bx+dx]=expected_bg[rows[by]+bx];expected_bg[rows[by]+bx]=0
   expected_mask=c.byte(0x9f28)|(1<<(sub//2))
   captured_widget=(c.word(seen+16),c.word(seen+20))
   long(P,primary);long(Q,partner)
   phases=[];travel=[];cam=[];travel_steps=0;coherent_samples=0
   for t in range(1800):
    phase=c.byte(seen+0x3c)
    if phase==8:break
    before_tick=c.word(0xfe04);before_timer=c.word(seen+0x30)
    before=(c.word(seen+16),c.word(seen+20),c.word(0xffa8),c.word(0xffaa))
    c.byte(0xfe2d,1);c.word(P+0x34,0);c.word(Q+0x34,0);c.run(1)
    assert c.byte(seen+0x2c)==sub,('Room identity overwritten during travel',act,sub,phase,c.byte(seen+0x2c))
    assert c.byte(seen+0x47)==respawn_identity,('Room respawn identity overwritten',act,sub,phase)
    assert bytes(c.byte(seen+offset)for offset in range(0x28,0x2c))==collision_metadata,('Room collision metadata overwritten',act,sub,phase)
    if c.word(0xfe04)!=before_tick:phases.append(phase)
    if phase!=6 and c.byte(seen+0x3c)==6:travel_steps+=(257 if sub in(8,14) else 129)-c.word(seen+0x30)
    if phase==6 and c.word(seen+0x30)!=before_timer:
     travel_steps+=(before_timer-c.word(seen+0x30))&65535
     after=(c.word(seen+16),c.word(seen+20),c.word(0xffa8),c.word(0xffaa));travel.append(after)
     pose=coherent_pose_sample(c)
     if pose is not None:
      assert pose[0]==pose[1]==pose[2],('hull displaced committed passengers',act,sub,pose)
      coherent_samples+=1
     cam.append([c.word(0xf700),c.word(0xf704),c.word(0xf708),c.word(0xf70c)])
   if mode&1:assert coherent_samples>0,('No coherent visible passenger packet sampled',act,sub)
   assert c.byte(seen+0x3c)==8,('real trip stuck',act,sub,c.byte(seen+0x3c),c.word(seen+0x30),phases[-20:])
   assert travel_steps==(257 if sub in(8,14) else 129),('real trip duration',act,sub,travel_steps)
   assert not c.word(0xf568) and not c.word(0xf56a) and not(c.byte(0x9f29)&0x16)
   assert c.byte(0x9f28)==expected_mask,('Wrong completed-room bit',act,sub,c.byte(0x9f28),expected_mask)
   assert all(c.byte(cell)==value for cell,value in expected_bg.items()),('Wrong live BG room rectangle committed',act,sub)
   def signed(v):return (v+32768)%65536-32768
   duration=c.word(seen+0x3a)
   for axis,velocity,target,manual in((0,0x18,0x42,0xffa8),(1,0x1a,0x44,0xffaa)):
    initial_manual=(c.word(seen+target)-signed(c.word(seen+velocity))*duration//256)&65535
    world_delta=(c.word(seen+16+axis*4)-captured_widget[axis])&65535
    assert ((c.word(manual)-initial_manual)&65535)==world_delta,('Completed BG/widget displacement',act,sub,axis,initial_manual,c.word(manual),world_delta)
   results.append(dict(act=act,subtype=sub,mode=mode,subtype_preserved=True,source_bg_rectangle_exact=True,completed_room_mask_exact=True,coherent_pose_samples=coherent_samples,travel_native_steps=travel_steps,travel_counter_change_samples=len(travel),partner_pull_phase_observations=phases.count(3),camera_start=cam[0],camera_end=cam[-1]))
   print('Checked real trip',act,sub,mode,len(travel),flush=True)
   if after_trip is not None:after_trip(c,act,sub,mode,seen)
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),real_placed_controllers=True,real_player_callbacks=True,scenery_unfrozen=True,trips=results)
 (ROOT/f'32x/generated/test-mm-real-trips-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
