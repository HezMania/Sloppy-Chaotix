"""Original Marina Madness ship/camera, palette clocks, resident atlas and animated pixels."""
import ctypes as C,json,os,struct,sys,traceback,subprocess
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def scenario(region):
 rom=Path(os.environ.get('MM_TEST_ROM',ROOT/'sonic-engine.32x')).read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);source=json.loads((ROOT/'artunc/MM Scenery/source.json').read_text());maps=json.loads((ROOT/'levels/mm-runtime-tile-remaps.json').read_text())['variants'];atlas=(ROOT/'artunc/MM Scenery/Animation Pixels.bin').read_bytes()
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def signed(v):return v-65536 if v&32768 else v
 def s32(v):return v-(1<<32) if v&(1<<31) else v
 def pause():c.byte(0xffe1,1);c.word(0xf63a,1);c.run(3)
 def step():
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert (c.word(0xfe04)-old)&65535==1,'Single-step did not execute exactlyone update'
 def resume():c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2);assert c.word(0xf63a)==0
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def video(kind):
  assert c.dll.retro_serialize(buffer,size);p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,p);p+=5
   if k==kind:
    raw=buffer.raw[p:p+n];result=bytearray(n);result[::2]=raw[1::2];result[1::2]=raw[::2];return result
   p+=n
  raise AssertionError(('Missingvideochunk',kind))
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);colors_checked=motion_checked=tiles_checked=0;all_poses=set();expected_poses=set()
 for stage in source['stages']:
  level,time=stage['level'],stage['time'];c.word(0xfe30,0);c.word(0xff84,0);c.word(0xff8e,time*2);c.word(0xfe10,0x500+level-1);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('MMentry',level,time,c.byte(0xf600),c.byte(0xd005))
  initial=list(stage['palette'])
  for slot,entry_group in enumerate(source['programs'][stage['program']]):
   entry_cursor=c.byte(0xf650+slot*3);assert entry_cursor<len(entry_group['values'])
   if any(c.byte(0xf650+slot*3+i) for i in range(3)):
    initial[entry_group['destination']//2]=entry_group['values'][entry_cursor][0]
  transfer=source['programs'][source['transfer_program']][0]
  if any(c.byte(0xf65c+i) for i in range(3)):
   initial[transfer['destination']//2]=transfer['values'][c.byte(0xf65c)][0]
  assert [c.word(0xfb00+i*2) for i in range(64)]==initial,('Originalinitialpalette',level,time,[(i,c.word(0xfb00+i*2),v) for i,v in enumerate(initial) if c.word(0xfb00+i*2)!=v])
  assert c.byte(0xff9f)==1,'Atlasnotready'
  resident=bytes(c.byte(0x9000+i) for i in range(3072))+bytes(c.byte(0xb000+i) for i in range(2880));assert resident==atlas,('Residentatlas',level,time)
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return') if slot<32 else 0)
  pause();c.byte(0xf744,0);c.byte(0xffa6,1);c.word(0xffa4,c.word(0xfe04));c.byte(0x9f29,0)
  for a in range(0x9f20,0x9f28,2):c.word(a,0)
  for a in range(0x9f30,0x9f3c,2):c.word(a,0)
  for i in range(48):c.byte(0xf650+i,0)
  for i,color in enumerate(stage['palette']):c.word(0xfb00+i*2,color)
  bg=[c.word(0xf708),c.word(0xf70c)];ship=[0,0];previous=[0,0];acc=[0,0];timer=index=0;clocks=[[0,0,0]for _ in range(4)];palette=list(stage['palette']);stopped=False;script=source['ship_scripts'][str(level)];program=source['programs'][stage['program']]
  from import_mm_palette_programs import extract
  original_programs,original_variants=extract();assert stage['program']==original_variants[level,time] and program==original_programs[stage['program']]
  for tick in range(sum(row[0] for row in script)+64):
   flags=8 if 10<=tick<19 else 16 if 37<=tick<45 else 6 if 90<=tick<99 else 1 if 120<=tick<128 else 0
   c.byte(0x9f29,flags);c.word(0xffa8,5000);c.word(0xffaa,5000)
   step();fg=[c.word(0xf700),c.word(0xf704)]
   if not flags&1:
    previous=ship.copy()
    if not flags&16:
     oldtimer=timer;timer=(timer-1)&65535
     if timer==0:
      index+=1
      if index==len(script):index=0
      timer=script[index][0]
      acc=[(v+d)&0xffffffff for v,d in zip(acc,script[index][1:])];ship=[v>>16 for v in acc];d=ship.copy()
     elif oldtimer!=0:
      acc=[(v+d)&0xffffffff for v,d in zip(acc,script[index][1:])];ship=[v>>16 for v in acc];d=ship.copy()
     else:timer=script[0][0];d=[0,0]
    else:ship=[v>>16 for v in acc];d=ship.copy()
    for axis in range(2):
     target=signed(((5000 if flags&(2<<axis) else fg[axis])-d[axis])&65535);maximum,minimum=stage['background'][4+axis*2:6+axis*2]
     if target>maximum:ship[axis]=(ship[axis]+target-maximum)&65535;target=maximum
     elif target<=minimum:ship[axis]=(ship[axis]+target-minimum)&65535;target=minimum
     bg[axis]=(bg[axis]+max(-16,min(16,signed((target-bg[axis])&65535))))&65535
   actual=[c.word(0x9f20),c.word(0x9f22),c.word(0x9f24),c.word(0x9f26),c.word(0x9f30),c.word(0x9f32),c.word(0x9f34)<<16|c.word(0x9f36),c.word(0x9f38)<<16|c.word(0x9f3a),c.word(0xf708),c.word(0xf70c)]
   expected=ship+previous+[timer,index]+acc+bg;assert actual==expected,('Originalship/camera',level,time,tick,actual,expected);motion_checked+=1
   assert c.word(0xcc00)==(-fg[0])&65535 and c.word(0xcc02)==(-bg[0])&65535,('Fullplanehscroll',level,time,tick)
   if not flags&8:
    for slot,group in enumerate(program):
     pos,hold,direction=clocks[slot];hold=(hold-1)&255
     if hold>=128:pos=0;direction=4;hold=group['values'][0][1]
     elif hold==0:
      pos+=direction//4
      if pos<0:direction=4;pos+=2
      if pos==len(group['values']):
       if group['ending']==65535:pos=0
       else:direction=-4;pos-=2
      hold=group['values'][pos][1]
     clocks[slot]=[pos,hold,direction];palette[group['destination']//2]=group['values'][pos][0]
   actual_palette=[c.word(0xfb00+i*2) for i in range(64)];assert actual_palette==palette,('Originalpalette',level,time,tick,actual_palette,palette)
   expected_clock=[v&255 for clock in clocks for v in clock];assert [c.byte(0xf650+i) for i in range(12)]==expected_clock,('Paletteclock',level,time,tick);colors_checked+=64
  # Exercise the separate source subtype14 only when its global transition starts.
  c.byte(0x9f29,0);long(0xd940,address('MM_StartTransferPalette'));step();long(0xd940,address('TTZ_Return'))
  transfer=source['programs'][source['transfer_program']][0];transfer_clock=[0,5,4];transfer_color=0x444;deleted=False
  assert [c.byte(0xf65c+i)for i in range(3)]==transfer_clock and c.word(0xfb22)==transfer_color
  for tick in range(32):
   flag=8 if 6<=tick<10 else 16 if tick>=19 else 0;c.byte(0x9f29,flag);step()
   if not flag&8 and not deleted:
    if flag&16:deleted=True
    else:
     pos,hold,direction=transfer_clock;hold-=1
     if hold==0:pos=(pos+1)%2;hold=transfer['values'][pos][1]
     transfer_clock=[pos,hold,direction];transfer_color=transfer['values'][pos][0]
   assert [c.byte(0xf65c+i)for i in range(3)]==transfer_clock,('Transferclock',level,time,tick)
   assert c.word(0xfb22)==transfer_color,('Transfercolor',level,time,tick)
  c.byte(0xf744,1);c.byte(0x9f29,0);resume();c.word(0x9f3e,16);mapping=maps[f'MM{level}-'+('MD' if time<2 else 'SN')];seen=[set() for _ in stage['animation_groups']]
  for tick in range(128):
   c.run(1);raw=video(3)
   for slot,g in enumerate(stage['animation_groups']):
    group=source['animation_groups'][g];frame=c.byte(0xf7b0+slot*2)-1;assert 0<=frame<len(group['poses']),('Animationcursor',level,time,slot,frame);seen[slot].add(frame);pose=group['poses'][frame]
    for tile in range(pose['bytes']//32):
     dest=mapping[str(pose['destination']+tile)]*32;at=pose['source_offset']+tile*32;assert raw[dest:dest+32]==atlas[at:at+32],('Originalanimatedpixels',level,time,slot,frame,tile);tiles_checked+=1
   expected=struct.pack('>HH',(-c.word(0xf700))&65535,(-c.word(0xf708))&65535);assert raw[0xfc00:0xfc04]==expected,'Physicalfullplanehscroll'
  assert c.word(0x9f3e)==0,('Trip row redraw did not complete',level,time)
  for slot,g in enumerate(stage['animation_groups']):assert len(seen[slot])==len(source['animation_groups'][g]['poses']),('Missingposes',level,time,slot,seen[slot])
 return dict(variants=20,original_ship_camera_updates=motion_checked,palette_colors_checked=colors_checked,animated_tiles_checked=tiles_checked,all25_original_animation_poses=True,resident5952byte_atlas_exact=True,original_normal_palette_pause_and_room_bit4_survival=True,original_transfer_palette_pause_and_deletion=True,manual_background_targets_and_bounds=True,fullplane_hardware_hscroll=True)
def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 report={}
 for region in('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr;report[region]=json.loads(next(v[7:] for v in p.stdout.splitlines() if v.startswith('REPORT ')))
 (OUT/'test-mm-scenery-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main()
