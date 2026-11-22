"""Original AA half-scroll, source palette clocks/fade and power-gated native art."""
import ctypes as C,json,os,struct,sys,traceback,subprocess
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path.cwd();OUT=ROOT/'32x/generated'
def scenario(region):
 em.test_rom=lambda:Path(os.environ.get('AA_TEST_ROM',ROOT/'sonic-engine.32x')).read_bytes()
 rom=em.test_rom()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 source=json.loads((ROOT/'artunc/AA Scenery/source.json').read_text());metadata=json.loads((ROOT/'levels/aa-import.json').read_text())['levels']
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def colors():return [c.word(0xfb00+i*2) for i in range(64)]
 def clocks():return [c.byte(0xf650+i) for i in range(48)]
 def vram():
  c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();state=C.create_string_buffer(size);assert c.dll.retro_serialize(state,size);p=12
  while p+5<size:
   kind,length=struct.unpack_from('<BI',state.raw,p);p+=5
   if kind==3:
    raw=state.raw[p:p+length];out=bytearray(length);out[::2]=raw[1::2];out[1::2]=raw[::2];return out
   p+=length
  raise AssertionError('No native VRAM')
 def pause():c.byte(0xffe1,1);c.word(0xf63a,1);c.run(3)
 def resume():
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
  assert not c.word(0xf63a)
 def step():
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4)
  assert (c.word(0xfe04)-old)&65535==1,'Frame advance did not produce exactly one gameplay update'
 def cycle(program,state,palette):
  for i,g in enumerate(program):
   base=i*3;index=state[base];timer=(state[base+1]-1)&255;direction=state[base+2];direction=direction-256 if direction&128 else direction
   if timer>=128:index=0;direction=4;timer=g['values'][0][1]
   elif timer==0:
    offset=index*4+direction
    if offset<0:direction=4;offset+=8
    index=offset//4
    if index==len(g['values']):
     if g['ending']==65535:index=0
     else:direction=-4;index-=2
    assert 0<=index<len(g['values']),(i,index,len(g['values']))
    timer=g['values'][index][1]
   assert 0<=index<len(g['values']),(i,index,len(g['values']))
   palette[g['destination']//2]=g['values'][index][0];state[base:base+3]=[index,timer,direction&255]
 def inside(stage,x,y):return any(loX<x<=hiX and loY<y<=hiY for hiX,loX,hiY,loY in stage['areas'])
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 checked=animated=fade_steps=clock_checks=0
 for level in range(1,6):
  for ordinal in range(4):
   c.word(0xfe30,0);c.word(0xff84,0);c.word(0xff98,ordinal*2);c.word(0xfe10,0x400+level-1);c.word(0xfe02,1);c.run(480)
   assert c.byte(0xf600)==12 and c.byte(0xd005)==2 and c.word(0xfe04)>0,('AA level entry/progress',level,ordinal,c.byte(0xf600),c.byte(0xd005),c.word(0xfe04))
   assert c.byte(0xff9f)==1,('Native animation atlas not resident',level,ordinal)
   descriptor=struct.unpack_from('>I',rom,address('AA_AnimationAtlasSets')+(level-1)*8)[0]
   size,at=struct.unpack_from('>HI',rom,descriptor)
   assert 0<size<=3072 and size%4==0
   resident=b''.join(struct.pack('>H',c.word(0x9000+i)) for i in range(0,size,2))
   assert resident==rom[at:at+size],('Resident animation atlas differs',level,ordinal)
   display=address('DisplaySprite');long(0xd000,display)
   for slot in range(1,128):long(0xd000+slot*0x4a,0)
   c.byte(0xd022,1);c.word(0xf744,0)
   for x,y in ((400,400),(1000,1800),(1200,4096)):
    c.word(0xf700,x);c.word(0xf704,y);c.word(0xd010,x+160);c.word(0xd014,y+96);c.run(140)
    cx,cy=c.word(0xf700),c.word(0xf704)
    assert c.word(0xf708)==cx//2 and c.word(0xf70c)==cy//2,('Half-scroll',level,ordinal,cx,cy,c.word(0xf708),c.word(0xf70c))
    assert c.word(0xcc00)==(-cx)&65535 and c.word(0xcc02)==(-(cx//2))&65535
   c.byte(0xf744,1);pause();stage=source['stages'][(level-1)*4+ordinal]
   hardware=vram()
   resident=b''.join(struct.pack('>H',c.word(0x9000+i)) for i in range(0,size,2))
   assert resident==rom[at:at+size],('Atlas overwritten after camera',level,ordinal)
   assert hardware[0xfc00:0xfc04]==struct.pack('>HH',(-c.word(0xf700))&65535,(-c.word(0xf708))&65535),'Full-plane hardware scroll DMA'
   initial_info=next(v for v in metadata if v['level']==level and v['variant']==('MD' if ordinal<2 else 'SN'));initial_ids={int(k):v for k,v in initial_info['source_tile_remap'].items()}
   for poses in stage['animations']:
    initial=poses[0];image=bytes.fromhex(initial['pixels'])
    for tile in range(len(image)//32):
     old=initial['destination']+tile
     if old in initial_ids:
      at=initial_ids[old]*32
      assert hardware[at:at+32]==image[tile*32:tile*32+32],('Unpowered initial animation',level,ordinal,old,at,hardware[at:at+32].hex(),image[tile*32:tile*32+32].hex(),[c.byte(0xf7b0+i) for i in range(6)])
   assert not c.byte(0xf56c)&1 and c.byte(0xffa6)==1,('Unexpected initial power',level,ordinal)
   states=clocks();palette=colors();area=False;fading=False;seen=False;timer=0;time=ordinal*2
   initial_palette=list(stage['dark'])
   for index,group in enumerate(source['programs'][stage['programs'][0]]):
    initial_palette[group['destination']//2]=group['values'][states[index*3]][0]
   assert palette==initial_palette,('Original initial dark palette',level,ordinal,[(i,a,b) for i,(a,b) in enumerate(zip(palette,initial_palette)) if a!=b][:4])
   def model():
    nonlocal area,fading,seen,timer,states,palette,stage,fade_steps
    stage=source['stages'][(level-1)*4+((time&6)//2)]
    power=bool(c.byte(0xf56c)&1)
    if power and not seen:seen=True;fading=True;timer=8
    if fading:
     timer-=1
     if not timer:
      timer=8;changed=False;next_colors=[]
      for actual,target in zip(palette,stage['powered']):
       result=actual
       for mask,unit in ((0xf00,0x200),(0xf0,0x20),(0xf,2)):
        a,b=actual&mask,target&mask
        if a!=b:changed=True;result+=unit if a<b else -unit
       next_colors.append(result)
      palette=next_colors;fade_steps+=1
      if not changed:fading=False;states=[0]*48;area=False
    else:
     if seen:
      new=inside(stage,c.word(0xf700),c.word(0xf704))
      if new!=area:states[:10]=[0]*10;area=new
      key=stage['programs'][2 if area else 1]
     else:key=stage['programs'][0]
     cycle(source['programs'][key],states,palette)
   def verify():
    nonlocal checked,clock_checks
    assert colors()==palette,('Source colors',level,ordinal,time,seen,fading,[(i,a,b) for i,(a,b) in enumerate(zip(colors(),palette)) if a!=b][:6])
    assert clocks()==states,('Original three-byte clocks',level,ordinal,time,clocks(),states)
    assert bool(c.byte(0xffa6)&4)==fading,('Fade active state',level,ordinal)
    checked+=64;clock_checks+=1
   for _ in range(12):model();step();verify()
   # With power off, the source's first animation pose and timer remain fixed.
   assert [c.byte(0xf7b0+i*2) for i in range(3)]==[1,1,1]
   c.byte(0xf56c,c.byte(0xf56c)|1)
   for _ in range(80):model();step();verify()
   assert seen and not fading
   if stage['areas']:
    hiX,loX,hiY,loY=stage['areas'][0];c.word(0xf700,(hiX+loX)//2);c.word(0xf704,(hiY+loY)//2)
    for _ in range(22):model();step();verify()
   c.word(0xf700,0);c.word(0xf704,0)
   for _ in range(8):model();step();verify()
   for _ in range(2):
    time=(time+1)&7;c.word(0xff98,time);model();step();verify()
   c.byte(0xffe1,0);resume();seen_frames=[set() for _ in range(3)]
   for tick in range(80):
    c.run(1);raw=vram();stage=source['stages'][(level-1)*4+((time&6)//2)];variant='MD' if time&6<4 else 'SN';info=next(v for v in metadata if v['level']==level and v['variant']==variant);ids={int(k):v for k,v in info['source_tile_remap'].items()}
    for g,poses in enumerate(stage['animations']):
     cursor=c.byte(0xf7b0+g*2);assert 1<=cursor<=len(poses);seen_frames[g].add(cursor-1);pose=poses[cursor-1];pixels=bytes.fromhex(pose['pixels'])
     for tile in range(len(pixels)//32):
      old=pose['destination']+tile
      if old not in ids:continue
      at=ids[old]*32
      assert raw[at:at+32]==pixels[tile*32:tile*32+32],('Source animated tile',level,ordinal,g,cursor,old)
      animated+=1
   assert all(len(v)==len(stage['animations'][g]) for g,v in enumerate(seen_frames)),('Missing original animation poses',level,ordinal,seen_frames)
 return dict(variants=20,palette_colors_checked=checked,clock_updates_checked=clock_checks,fade_steps_checked=fade_steps,animated_tiles_checked=animated,power_gated_first_poses=True,all_original_animation_frames=True,resident_native_animation_atlas=True,half_speed_full_plane_scroll=True,electrical_regions=True,single_step_time_wheels=True)
def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 report={}
 for region in ('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],capture_output=True,text=True,cwd=ROOT);assert not p.returncode,p.stdout+p.stderr
  report[region]=json.loads(next(s[7:] for s in p.stdout.splitlines() if s.startswith('REPORT ')))
 (OUT/'test-aa-scenery-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
