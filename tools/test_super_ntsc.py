"""Selected snapshot-free NTSC windows; existing 598/600, max one hold."""
import os,sys,json,traceback
from pathlib import Path
import test_super_sonic as t
from test_boss_unserialized_timing import instrument_observer
from mm_busy_fixture import seed_grounded_spawn

def scenario(stage,time,kind,choice=1):
 image=instrument_observer(t.ROM.read_bytes(),t.OUT/f'super-ntsc-observer-{os.getpid()}',observe_all_levels=True)
 c=t.boot(0,choice,stage,time,image=image)
 if kind=='transform':
  c.word(0xfe20,999);t.tap(c,8);c.run(6)
 elif kind=='baseline-slope':c.run(120)
 else:t.transform(c,999);c.run(120)
 ring=t.address('RingLoss')
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 if kind.endswith('slope'):
  c.word(0xf700,1976);c.word(0xf704,739);seed_grounded_spawn(c,2136,835);c.run(30)
 if kind in ('stars-slope','stars-only-slope'):
  # Seed a Super-speed entry before measurement; the real player callback,
  # slopes, input changes and inertia determine every measured update.
  c.word(0xd018,0xA00);c.word(0xd01c,0xA00)
 if kind in ('busy','stars-slope'):
  a=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
  for i in range(74):c.byte(a+i,0)
  t.put(c,a,t.address('RingLoss'));c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,999);c.run(3);c.word(0xfe20,999)
 def sample():
  i=c.word(0x7fc0);assert i in(0,16)
  return tuple(c.word(0x7fa0+i+n)for n in range(0,16,2))
 first=previous=sample();native=c.word(0xfe04);hf=c.word(0xf59a);of=c.word(0xf59c);hold=longest=peak=curved=live=pair=hud=0;xs=[];holds=[]
 stars=t.address('SuperStars');star_visible=0;star_frames=set()
 # No serialize/state saves occur in this window, including measurement.
 for i in range(600):
  c.word(0xd034,127);c.word(0xd4d4,123)
  if kind=='transform':c.buttons={8}if i==0 else set()
  if kind.endswith('slope'):
   x=c.word(0xd010);c.buttons={6 if x>2232 else 7 if x<2040 else next(iter(c.buttons or{7}))}
  c.run(1);now=sample();d=(now[2]-previous[2])&65535;hold=hold+1 if not d else 0;longest=max(longest,hold);previous=now
  if not d:holds.append(dict(frame=i,x=c.word(0xd010),y=c.word(0xd014),cam=[c.word(0xf700),c.word(0xf704)],angle=c.byte(0xd026),pose=c.byte(0xd022)))
  peak=max(peak,sum(ptr(a)==ring for a in range(0xd940,0xf500,74)))
  for a in range(0xd940,0xf500,74):
   if ptr(a)==stars and c.byte(a+0x30) and c.byte(a+0x22)<5:
    x=(c.word(a+16)-c.word(0xf700)+32768)%65536-32768;y=(c.word(a+20)-c.word(0xf704)+32768)%65536-32768
    if -48<x<368 and -48<y<272:star_visible+=1;star_frames.add(c.byte(a+0x22))
  live+=bool(ptr(0xd000))and c.byte(0xd005)<6;pair+=bool(ptr(0xd4a0))and c.byte(0xd4a5)<6;hud+=bool(c.word(0xf58e)&16)
  curved+=not c.byte(0xd02a)&2 and c.byte(0xd026)not in(0,255);xs.append(c.word(0xd010))
 result=dict(rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),choice=choice,stage=stage,time=time,kind=kind,video_frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,physical_presentations=(previous[2]-first[2])&65535,longest_hold=longest,hud_failures=(c.word(0xf59a)-hf)&65535,object_failures=(c.word(0xf59c)-of)&65535,primary_live=live,partner_live=pair,hud_active=hud,peak_rings=peak,curved_frames=curved,x_range=[min(xs),max(xs)],super_active=c.byte(0xf7f4))
 result['passed']=result['gameplay_updates']>=598 and result['physical_presentations']>=598 and longest<=1 and live>=598 and pair>=598 and (hud==0 if stage==0x800 else hud>=598) and not result['hud_failures'] and not result['object_failures'] and (not result['super_active'] if kind=='baseline-slope'else bool(result['super_active']))
 if kind in ('busy','stars-slope'):result['passed'] &= peak==32
 if kind in ('stars-slope','stars-only-slope'):result['passed'] &= star_visible>=20 and star_frames==set(range(5))
 if kind.endswith('slope'):result['passed'] &= curved>=20 and max(xs)-min(xs)>=128
 memory=t.memory(c);import struct
 result['holds']=holds
 result['visible_star_frames']=star_visible;result['star_animation_frames']=sorted(star_frames)
 result['layout']=struct.unpack_from('>I',memory,t.labels['LevelLayout'])[0]
 print(json.dumps(result),flush=True);(t.OUT/(f'super-ntsc-{stage}-{time}-{kind}'+(''if choice==1 else '-choice'+str(choice))+'.json')).write_text(json.dumps(result,indent=2))
 assert result['passed'],result
if __name__=='__main__':
 try:scenario(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4])if len(sys.argv)>4 else 1)
 except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

