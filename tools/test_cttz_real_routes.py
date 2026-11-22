"""Actual placed CTTZ transports with live Sonic/Tails callbacks and scenery."""
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as source_address
from import_cttz_objects import source
from test_ring_loss import RenderState
address=lru_cache(None)(source_address)
ROOT=Path(__file__).resolve().parents[1];P=0xD000;Q=P+16*74

def scenario(region='auto',only_kind=None):
 path=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x')).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);timing=None;render=None
 def code(a):return c.word(a)<<16|c.word(a+2)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def setup(a,x,y):
  long(a,address('TTZ_Return'));c.word(a+16,x);c.word(a+18,0);c.word(a+20,y);c.word(a+22,0);c.byte(a+5,2);c.byte(a+0x2a,2)
  for off in(0x18,0x1a,0x1c,0x34):c.word(a+off,0)
 def step():
  c.byte(0xFE2D,1);c.run(1)
  if timing is not None:
   try:current,_=render.sample()
   except struct.error:
    data=render.buffer.raw;offset=12
    while offset+5<len(data):
     kind,length=struct.unpack_from('<BI',data,offset);offset+=5
     if kind==36:
      chunk=data[offset:offset+length];ram=bytearray(length);ram[::2]=chunk[1::2];ram[1::2]=chunk[::2]
      diagnostic={name:struct.unpack_from('>I',ram,position)[0]for name,position in render.labels.items()}
      dump=ROOT/f'TEMPfolder/cttz-invalid-renderer-{region}.bin';dump.write_bytes(ram)
      count=c.word(0xF590);poses=[bytes(c.byte(0xC800+i*6+j)for j in range(6)).hex()for i in range(min(count,128))]
      diagnostic.update(ram_dump=str(dump),native_poses=poses,native_object_count=count,objects=[(hex(a),hex(code(a)),c.word(a+16),c.word(a+20),c.byte(a+0x22),c.word(a+0x3E))for a in range(P+32*74,0xF500,74)if code(a)],camera=[c.word(0xF700),c.word(0xF704)],mode=c.word(0xFF84),native=c.word(0xFE04));print('INVALID_RENDERER_COUNT '+json.dumps(diagnostic),flush=True);break
     offset+=length
    raise
   timing['video_frames']+=1;timing['held']=timing['held']+1 if current==timing['previous']else 0;timing['longest_renderer_hold']=max(timing['longest_renderer_hold'],timing['held']);timing['previous']=current
  assert c.byte(0xF600)==12 and c.byte(P+5)<6,('Native gameplay stopped',c.byte(0xF600),c.byte(P+5),c.word(0xFE10))
 def fullpos(a):return(c.word(a+16)<<16|c.word(a+18),c.word(a+20)<<16|c.word(a+22))
 c.run(720);c.word(0xFF84,int(os.environ.get("CTTZ_TRIP_MODE","1")));c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 reports=[]
 for stage in range(1,6):
  if os.environ.get("CTTZ_TRIP_STAGE")and stage!=int(os.environ["CTTZ_TRIP_STAGE"]):continue
  placements=[(x,y,k,s)for x,y,k,s in source(stage,1)if k in(0x84,0x138,0x128)and(only_kind is None or k==only_kind)]
  for x,y,kind,sub in placements:
   for mode in(0,1,2,3):
    if os.environ.get("CTTZ_TRIP_MODE")and mode!=int(os.environ["CTTZ_TRIP_MODE"]):continue
    print('Starting placed CTTZ route',stage,hex(kind),sub,mode,flush=True)
    c.word(0xFF84,mode);c.word(0xFFD6,2);c.byte(0xFE30,0);c.word(0xFE10,0x600+stage-1);c.word(0xFE02,1);c.run(480)
    assert c.byte(0xF600)==12 and c.byte(P+5)==2,('Entry',stage,mode)
    primary,partner=code(P),code(Q);c.byte(0xF744,0);alternate=bool(os.environ.get('CTTZ_ALT_FERRY'))and kind==0x84 and stage>=3;button_pressed=False
    c.word(0xF700,max(0,x-160));c.word(0xF702,0);c.word(0xF704,max(0,y-128));c.word(0xF706,0)
    setup(P,x,y+(40 if kind==0x138 else 1-c.byte(P+0x1e)-7 if kind==0x84 else -25));setup(Q,x+8,y+(40 if kind==0x138 else 1-c.byte(Q+0x1e)-7 if kind==0x84 else -25))
    if alternate:setup(P,x+192,y-100);setup(Q,x+192,y-100)
    target=None;name=f'CTTZ_Obj{kind:03X}'
    for tick in range(240):
     nodes=[a for a in range(P+32*74,0xF500,74)if code(a)==address(name)and c.byte(a+0x2c)==(sub&255)]
     if nodes:
      target=nodes[0];px,py=c.word(target+16),c.word(target+20)
      if alternate and not button_pressed:
       button=c.word(target+0x38)
       if button and code(button)==address('CTTZ_Button188'):
        setup(P,c.word(button+16),c.word(button+20)+1-c.byte(P+0x1E)-6);setup(Q,c.word(button+16)+100,c.word(button+20)-80);step();button_pressed=bool(c.byte(button+0x3A))
       else:step()
       continue
      setup(P,px,py+(40 if kind==0x138 else 1-c.byte(P+0x1e)-7 if kind==0x84 else -25));setup(Q,px+8,py+(40 if kind==0x138 else 1-c.byte(Q+0x1e)-7 if kind==0x84 else -25))
     step()
     if target and c.word(0xF568)==target:break
    assert target and c.word(0xF568)==target,('Actual placement did not capture',stage,kind,sub,mode,target,c.word(P+16),c.word(P+20),[c.byte(P+off)for off in(5,0x1e,0x1f,0x2a,0x41)],c.word(P+0x1a),c.word(0xF568),c.word(0xF56A),c.byte(target+0x3c)if target else None,[(hex(a),hex(code(a)),c.word(a+16),c.word(a+20),hex(c.byte(a+0x2c)))for a in range(P+32*74,0xF500,74)if code(a)], [c.word(a)for a in range(0xf76c,0xf780,2)] )
    assert c.word(0xF56A)==(target if mode&1 else 0)
    if kind==0x84 and stage>=3:
     assert c.word(target+0x38)and code(c.word(target+0x38))==address('CTTZ_Button188'),('Ferry route button missing',stage,mode,c.word(target+0x38))
    identity=(c.byte(target+0x2c),c.byte(target+0x47),c.word(target+0x48));long(P,primary);long(Q,partner)
    phase_goal=5 if kind in(0x84,0x128)else 4;phases=[];first=fullpos(target);native_start=c.word(0xFE04)
    if os.environ.get('CTTZ_RENDER_TIMING','1')=='1':
     render=RenderState(c);first_present=render.sample()[0];timing=dict(video_frames=0,held=0,longest_renderer_hold=0,previous=first_present)
    for tick in range(1800):
     phases.append(c.byte(target+0x3c));step()
     assert(c.byte(target+0x2c),c.byte(target+0x47),c.word(target+0x48))==identity,('S3K metadata overwritten',stage,kind,mode)
     if c.byte(target+0x3c)==phase_goal:break
    assert c.byte(target+0x3c)==phase_goal,('Placed route did not finish',stage,kind,sub,mode,phases[-12:],c.word(target+16),c.word(target+20))
    if alternate:assert button_pressed and c.word(target+20)==3173+(752 if stage==3 else 624),('Alternate ferry endpoint',stage,mode,c.word(target+20))
    # A video IRQ can expose the terminal state store before its following
    # release call. Finish that native callback before inspecting lock ownership.
    for _ in range(2):
     if not c.word(0xF568)and not c.word(0xF56A):break
     step()
    assert not c.word(0xF568)and not c.word(0xF56A),('Held after source released',stage,kind,mode,hex(target),c.word(target+16),c.word(target+20),hex(c.word(0xF568)),hex(c.word(0xF56A)),[(hex(a),hex(code(a)),c.word(a+16),c.word(a+20),c.byte(a+0x3c))for a in range(P+32*74,0xF500,74)if code(a)])
    # A released ferry remains a legitimate solid support during its opening
    # animation; retain that new contact and verify walking off below.
    for actor in(P,Q)if mode&1 else(P,):
     if c.byte(actor+0x2a)&8:
      owner=P+c.byte(actor+0x41)*74
      assert code(owner),('Standing owner is a deleted object',stage,kind,mode,hex(actor),hex(owner))
    # Control and ordinary gravity continue after release; use actual D-pad
    # input and normal callbacks, retaining the restored source terrain.
    before=(c.word(P+16),c.word(P+20));c.buttons.add(7)
    post=[]
    for _ in range(45):step();post.append((c.word(P+16),c.word(P+20),c.byte(P+0x2a)))
    c.buttons.clear();assert any(p[:2]!=before for p in post),('Actor failed to resume physics',stage,kind,mode)
    route_timing={}
    if timing is not None:
     route_timing=dict(video_frames=timing['video_frames'],gameplay_updates=(c.word(0xFE04)-native_start)&65535,presented_frames=timing['previous']-first_present,longest_renderer_hold=timing['longest_renderer_hold'])
     assert route_timing['longest_renderer_hold']<=1 and route_timing['gameplay_updates']>=route_timing['video_frames']-2,('Actual route timing',stage,kind,sub,mode,route_timing)
     timing=None
    reports.append(dict(stage=stage,kind=hex(kind),subtype=sub,mode=mode,source_placement=True,native_player_callbacks=True,scenery_unfrozen=True,source_metadata_preserved=True,standing_owner_valid=True,start=first,end=fullpos(target),native_steps=(c.word(0xFE04)-native_start)&65535,postrelease_motion=True,alternate_button_route=alternate,timing=route_timing))
    print('Checked placed CTTZ route',stage,hex(kind),sub,mode,flush=True)
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),routes=reports)
 suffix=("-alt"if os.environ.get("CTTZ_ALT_FERRY")else "")+("-s"+os.environ["CTTZ_TRIP_STAGE"]if os.environ.get("CTTZ_TRIP_STAGE")else "")+("-m"+os.environ["CTTZ_TRIP_MODE"]if os.environ.get("CTTZ_TRIP_MODE")else "")
 output=ROOT/f'32x/generated/test-cttz-real-routes-{region}{"-"+format(only_kind,"X")if only_kind is not None else""}{suffix}.json';output.write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1]if len(sys.argv)>1 else'auto',int(sys.argv[2],16)if len(sys.argv)>2 else None)),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
