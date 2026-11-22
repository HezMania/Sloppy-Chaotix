"""Knuckles source-art, real movement, bank restoration and strict timing checks.

Use immutable ENGINE_TEST_ROM, ENGINE_TEST_LISTING, ENGINE_TEST_SH2_LISTING.
"""
import hashlib,json,math,os,struct,sys
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,pixels
from test_level_entry import enter_stage
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';P=0xd000

def boot(region='auto'):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,int(os.environ.get('KNUCKLES_TEST_MODE','4')));c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 return c,image

def menu(region):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720)
 assert c.word(0xff84)==1
 def tap(button):c.buttons.add(button);c.run(2);c.buttons.clear();c.run(8)
 tap(5);tap(3);assert c.word(0xa822)==2,'Options did not open'
 tap(5)
 for _ in range(3):tap(7)
 assert c.word(0xff84)==4
 tap(7);assert c.word(0xff84)==5
 for placeholder in range(6,10):
  tap(7);assert c.byte(0xff97)==placeholder and c.word(0xff84)==0
 tap(7);assert c.word(0xff84)==0 and c.byte(0xff97)==0
 for placeholder in range(9,5,-1):
  tap(6);assert c.byte(0xff97)==placeholder and c.word(0xff84)==0
 tap(6);assert c.word(0xff84)==5
 tap(6);assert c.word(0xff84)==4
 chosen=int(os.environ.get('KNUCKLES_TEST_MODE','4'))
 if chosen==5:tap(7)
 c.save_frame(str(ROOT/'TEMPfolder'/f'knuckles-options-{region}.png'))
 tap(0);tap(3);c.run(480)
 assert c.word(0xfe10)==0x800 and c.word(0xff84)==chosen and c.byte(P+5)==2 and c.byte(P+0x2c)==0
 if chosen==4:assert c.word(0xd4a0)==0 and c.word(0xd4a2)==0,'Solo Knuckles spawned a partner'
 else:assert c.byte(0xd4a5)==2,'Knuckles & Tails did not spawn the partner'
 return dict(default_sonic_and_tails=True,real_options_inputs=True,wrap_both_directions=True,knuckles_world_start=True,solo=chosen==4,paired=chosen==5)

def raster(region,cold=False):
 c,image=boot(region)
 if cold:
  assert c.word(0xfe10)==0x800
  for slot in range(P+74,0xf500,74):c.word(slot,0);c.word(slot+2,0)
 else:enter_stage(c,0)
 display=address('DisplaySprite');c.word(P,display>>16);c.word(P+2,display)
 c.run(6);c.byte(0xf744,1);c.word(P+16,c.word(0xf700)+160);c.word(P+20,c.word(0xf704)+96)
 if cold:c.word(P+16,c.word(0xf700)+80);c.word(P+20,c.word(0xf704)+40)
 c.word(P+10,0x8780);c.byte(P+4,4);c.byte(P+0x20,0);c.byte(P+0x2a,0)
 bank=json.loads((OUT/'knuckles-bank.json').read_text());source=json.loads((ROOT/'artunc/Players/Knuckles/Source.json').read_text())['frames']
 colors=[((v&31)<<11)|(((((v>>5)&31)*2)+1)<<5)|((v>>10)&31)for v in bank['rgb555']]
 checked=0;cases=0
 def verify(n,angle=0,flip=0):
  nonlocal checked,cases
  c.byte(P+0x22,bank['poses'][str(n)]);c.byte(P+0x26,angle);c.byte(P+0x2a,flip);c.run(6)
  if cold:c.save_frame(str(ROOT/'TEMPfolder'/'knuckles-cold-inspect.png'))
  actual=pixels(c);ox=c.word(0xf58a)-128;oy=c.word(0xf58c)-128
  r=source[n];raw=bytes.fromhex(r['pixels']);sin=round(math.sin(angle*math.tau/256)*256);cos=round(math.cos(angle*math.tau/256)*256)
  count=0
  for dy in range(-40,40):
   for dx in range(-40,40):
    u=cos*dx+sin*dy
    if flip:u=-u-256
    sx=(u>>8)-r['x'];sy=((-sin*dx+cos*dy)>>8)-r['y']
    v=raw[sy*r['width']+sx]if 0<=sx<r['width']and 0<=sy<r['height']else 0
    if v and 0<=ox+dx<320 and 0<=oy+dy<224:
     assert actual[oy+dy][ox+dx]==colors[v],('Knuckles source pixel',n,angle,flip,dx,dy,hex(actual[oy+dy][ox+dx]),hex(colors[v]))
     count+=1
  assert count>100,(n,angle,flip,count)
  checked+=count;cases+=1
 for n in ([86]if cold else map(int,bank['poses'])):
  for flip in (0,1):verify(n,flip=flip)
 for angle in ([]if cold else range(0,256,8)):
  for flip in (0,1):verify(7,angle,flip)
 if cold:return dict(cold_world_original_knuckles_pixels=True,cases=cases,checked_pixels=checked)
 from build_title_art import png_pixels
 _,_,hud=png_pixels(ROOT/'artunc/Players/Knuckles/Life32X.png',alpha=True);actual=pixels(c);life_pixels=0
 for y in range(16):
  for x in range(56):
   red,green,blue,alpha=hud[y][x]
   if not alpha:continue
   expected=((red*31+127)//255)<<11|((((green*31+127)//255)*2+1)<<5)|(blue*31+127)//255
   assert actual[200+y][16+x]==expected,('Supplied Knuckles life art',x,y,hex(actual[200+y][16+x]),hex(expected))
   life_pixels+=1
 assert life_pixels>100
 c.save_frame(str(ROOT/'TEMPfolder'/f'knuckles-rotation-{region}.png'))
 return dict(cases=cases,checked_pixels=checked,original_shapes=True,original_rgb555=True)

def tails_pixels(region):
 from test_32x_sonic import verify_tails_pixels
 c,image=boot(region);assert c.word(0xff84)==5 and c.byte(0xd4a5)==2
 enter_stage(c,0);verify_tails_pixels(c,address('DisplaySprite'))
 return dict(paired_tails_original_pixels=True,body_tail_mirrors_and_rotation=True)


def mechanics(region):
 from test_spring2 import Native
 n=Native(region);c=n.c;c.word(0xff84,4);press=address('v_jpadpress2')&65535;hold=address('v_jpadhold2')&65535
 def start(vy=-100):
  n.actor(P,1000,400,0,vy,True,True);c.byte(P+0x40,1);c.byte(0xf538,0);c.byte(press,32);c.byte(hold,32)
 for mode,wet,expected in ((4,False,0xFA00),(4,True,0xFD00),(5,False,0xFA00),(5,True,0xFD00),(0,False,0xF980)):
  c.word(0xff84,mode);n.actor(P,1000,400);c.byte(P+0x2a,64 if wet else 0);c.byte(press,32);c.byte(hold,32)
  n.call('Sonic_MdNormal',a0=P);assert c.word(P+0x1a)==expected,('Character jump strength',mode,wet,hex(c.word(P+0x1a)))
 c.word(0xff84,5)
 n.actor(0xd4a0,1000,400);c.byte(0xd4ca,0);c.byte(press,32);c.byte(hold,32)
 n.call('Sonic_MdNormal',a0=0xd4a0);assert c.word(0xd4ba)==0xF980,'Partner inherited Knuckles jump'
 c.word(0xff84,4)
 # Original Legacy Tower solid wall: use the real foreground collision map.
 n.actor(P,2006,136,1024,0,False,True);c.byte(P+0x1e,10);c.byte(P+0x1f,10);c.word(P+0x1c,1024)
 c.byte(0xf538,1);c.byte(P+0x40,1);c.byte(0xf539,0);c.byte(press,0);c.byte(hold,32)
 n.call('Knuckles_Physics',a0=P);assert c.byte(0xf538)==4 and c.word(P+16)==2005
 c.byte(hold,33);n.call('Knuckles_Physics',a0=P);assert c.word(P+20)==135
 c.byte(hold,34);n.call('Knuckles_Physics',a0=P);assert c.word(P+20)==136
 c.byte(hold,32);c.byte(press,32);n.call('Knuckles_Physics',a0=P)
 assert c.byte(0xf538)==0 and c.word(P+0x18)==0xFC00 and c.word(P+0x1a)==0xFC80 and c.byte(P+0x2a)&4 and c.byte(P+0x40)==1
 start(-0x500);r=n.call('Knuckles_Physics',a0=P);assert c.byte(0xf538)==0 and r[0]==0,'Cannot glide during initial ascent'
 start();r=n.call('Knuckles_Physics',a0=P)
 assert c.byte(0xf538)==1 and c.word(P+0x18)==0x404 and c.byte(P+0x1e)==10 and r[0]==1
 c.byte(press,0);c.byte(hold,32|4)
 for _ in range(4):n.call('Knuckles_Physics',a0=P)
 c.byte(hold,32);before=c.byte(0xf539);n.call('Knuckles_Physics',a0=P);assert c.byte(0xf539)==before+2,'A started glide turn must complete after releasing left/right'
 c.byte(hold,0);n.call('Knuckles_Physics',a0=P);assert c.byte(0xf538)==2 and c.byte(P+0x1e)==19
 # A moving object pushing the climber off his saved wall must release him.
 c.byte(0xf538,4);c.word(0xf53c,c.word(P+16)-1);c.byte(hold,0);n.call('Knuckles_Physics',a0=P);assert c.byte(0xf538)==2
 # Source ledge offsets total (+11,-30); final radius restores without another
 # center adjustment (the glide-floor landing does need a nine-pixel offset).
 n.actor(P,1000,400,0,0,False,True);c.byte(P+0x1e,10);c.byte(P+0x40,1);c.byte(0xf538,5);c.byte(0xf53a,0)
 for _ in range(25):n.call('Knuckles_Physics',a0=P)
 assert (c.word(P+16),c.word(P+20),c.byte(P+0x1e),c.byte(P+0x2a)&2)==(1011,370,19,0)
 c.byte(0xf538,5);c.byte(P+0x40,0);c.byte(P+0x2a,2);c.byte(P+0x1e,10);n.call('Knuckles_Physics',a0=P);assert c.byte(0xf538)==0 and c.byte(P+0x1e)==19,'Debug return retained special control'
 # Hurt/death clear special movement before it can seize normal controls again.
 c.byte(0xf538,4);c.byte(P+5,4);c.byte(P+0x20,26);n.call('Knuckles_Animate',a0=P);assert c.byte(0xf538)==0
 return dict(debug_return=True,lower_jump=True,underwater_jump=True,sonic_jump_unchanged=True,real_wall_grab=True,climb_up_down=True,wall_jump=True,initial_ascent=True,glide=True,completed_turn=True,release=True,pushed_off_wall=True,ledge_source_offsets=True,hurt_reset=True)

def timing(region,stage):
 from mm_busy_fixture import seed_grounded_spawn
 c,image=boot(region);enter_stage(c,stage)
 sites={0:(840,688),0x100:(1016,749),0x200:(536,1103),0x300:(632,237),0x400:(632,237),0x500:(632,237),0x600:(632,237),0x700:(1016,749),0x800:(560,300)}
 if stage==0x700:
  x,y=1016,749;c.word(0xf700,x-160);c.word(0xf704,y-96);seed_grounded_spawn(c,x,y);c.run(30)
 state=RenderState(c);first=previous=state.sample()[0];start=c.word(0xfe04);held=longest=curved=0;xs=[]
 for frame in range(600):
  c.word(P+0x34,127)
  if stage==0x700:
   if frame==0:direction=7
   if c.word(P+16)>1112:direction=6
   elif c.word(P+16)<920:direction=7
   c.buttons.clear();c.buttons.add(direction)
   if not c.byte(P+0x2a)&2 and c.byte(P+0x26)not in(0,255):curved+=1
  c.run(1);current=state.sample()[0];held=held+1 if current==previous else 0;longest=max(longest,held);previous=current;xs.append(c.word(P+16))
 updates=(c.word(0xfe04)-start)&65535;presented=previous-first
 assert updates>=598 and presented>=598 and longest<=1,(stage,updates,presented,longest)
 if stage==0x700:assert curved>=20 and max(xs)-min(xs)>=128,(curved,min(xs),max(xs))
 return dict(stage=stage,updates=updates,presented=presented,max_hold=longest,grounded_curve_frames=curved,x_range=[min(xs),max(xs)])

def banks(region):
 import re
 c,image=boot(region);state=RenderState(c);listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff
 def ram():
  state.sample();raw=state.buffer.raw;at=12
  while at+5<len(raw):
   kind,size=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+size];result=bytearray(size);result[::2]=data[1::2];result[1::2]=data[::2];return result
   at+=size
  raise AssertionError('Missing SDRAM')
 cases=[]
 for step,mode in enumerate((4,5,1,5,2,4,3,5,4,5,1,5)):
  # Change characters only after the production paused-B exit has unwound the
  # old actor callback. Changing mode underneath an old Tails callback is not a
  # supported user path and can prevent the forced restart from being consumed.
  def tap(button):c.buttons.add(button);c.run(2);c.buttons.clear();c.run(8)
  tap(3);tap(0);c.run(120);assert c.byte(0xf600)==4,('Title exit',step)
  c.word(0xff84,mode);c.word(0xff8e,0);tap(5);tap(5);tap(3)
  assert c.word(0xa822)==1,('Level select',step)
  stage=0x501 if step>=8 else(0,0x501,0x800)[step%3]
  row={0:0,0x501:20,0x800:34}[stage];c.word(0xa820,row)
  if stage==0x501:c.byte((address('v_mm_menu_times')&65535)+1,0)
  tap(3);c.run(480);assert c.byte(0xf600)==12 and c.word(0xfe10)==stage and c.word(0xfe02)==0
  data=ram()
  if mode<4:
   for name,size in (('SonicCacheOffsets',16),('SonicFrames',94*16),('SonicPixels',23440),('TailsPixels',3680),('TailsFrames',139*16),('BGPalette',512),('SpritePairTables',1024)):
    a=label(name);assert data[a:a+size]==image[0xa0000+a:0xa0000+a+size],('Original bank restoration',mode,name)
   assert struct.unpack_from('>I',data,label('PlayerWaterPlans'))[0]==0
  else:
   assert struct.unpack_from('>I',data,label('PlayerWaterPlans'))[0]!=0,(step,mode,hex(c.word(0xfe10)))
   a=label('TailsFrames');assert data[a:a+139*16]==image[0xa0000+a:0xa0000+a+139*16],'Knuckles changed Tails descriptors'
   a=label('TailsPixels');assert data[a:a+26387]==image[0xa0000+a:0xa0000+a+26387],'Knuckles changed Tails art'
  if step>=8:
   c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742);c.run(12);state.sample();raw=state.buffer.raw;at=12
   expected=json.loads((OUT/('knuckles-water-palette-plans.json'if mode>=4 else'water-palette-plans.json')).read_text())['plans'][0]['palette']
   while at+5<len(raw):
    kind,size=struct.unpack_from('<BI',raw,at);at+=5
    if kind==38:
     assert list(struct.unpack('<256H',raw[at:at+size]))==expected,('Same-stage water bank palette',mode)
     break
    at+=size
  cases.append(mode)
 return dict(character_switches=cases,original_banks_restored=True,solo_water_plan=True)

def busy(region):
 from mm_busy_fixture import seed_grounded_spawn
 c,image=boot(region);enter_stage(c,0x501);c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742)
 seed_grounded_spawn(c,2010,1830);c.run(1);c.word(P+0x34,127);c.byte(P+0x40,1)
 slots=range(0xd940,0xf500,74)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 burst=next(a for a in slots if not ptr(a));ring=address('RingLoss')
 for n in range(74):c.byte(burst+n,0)
 c.word(burst,ring>>16);c.word(burst+2,ring);c.word(burst+16,2010);c.word(burst+20,1806);c.word(0xfe20,99)
 state=RenderState(c);first=previous=state.sample()[0];start=c.word(0xfe04);held=longest=peak=0;abilities=set();wet=False;holds=[]
 for frame in range(600):
  c.word(P+0x34,127);c.buttons.clear()
  if frame<120:c.buttons.add(8)
  c.buttons.add(6 if c.word(P+16)>2070 else 7)
  c.run(1);current=state.sample()[0];held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held:
   raw=state.buffer.raw;at=12;pcs=[]
   while at+5<len(raw):
    kind,size=struct.unpack_from('<BI',raw,at);at+=5
    if kind in(26,29):pcs.append(hex(struct.unpack_from('<I',raw,at+64)[0]))
    at+=size
   listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();import re
   stage=int(re.search(r'^([0-9A-F]+)[^\n]*\bStageMaskSpace:',listing,re.M)[1],16)&0x3ffff
   at=12;detail={}
   while at+5<len(raw):
    kind,size=struct.unpack_from('<BI',raw,at);at+=5
    if kind==36:
     b=raw[at:at+size];ram=bytearray(size);ram[::2]=b[1::2];ram[1::2]=b[::2]
     bins=ram[stage+19456+1024:stage+19456+2144];detail['bins']=sum(v.bit_count()for v in bins);detail['line']=struct.unpack_from('>I',ram,stage+19456+2944+8)[0]
    if kind in(26,29):detail[str(kind)]=list(struct.unpack_from('<16I',raw,at))
    at+=size
   holds.append((frame,held,c.byte(P+0x22),c.byte(0xd4c2),c.byte(0xf538),pcs,detail))
  peak=max(peak,sum(ptr(a)==ring for a in slots));abilities.add(c.byte(0xf538));wet|=bool(c.byte(P+0x2a)&64)
 updates=(c.word(0xfe04)-start)&65535;presented=previous-first
 assert updates>=598 and presented>=598 and longest<=1 and peak==32,(updates,presented,longest,peak,holds)
 assert 1 in abilities and wet,('Glide/water fixture did not exercise new behavior',abilities,wet)
 return dict(updates=updates,presented=presented,max_hold=longest,peak_rings=peak,abilities=sorted(abilities),submerged=wet)

if __name__=='__main__':
 kind=sys.argv[1];region=sys.argv[2]if len(sys.argv)>2 else'auto'
 result=tails_pixels(region)if kind=='tails'else menu(region)if kind=='menu'else raster(region,kind=='cold')if kind in('pixels','cold')else mechanics(region)if kind=='mechanics'else banks(region)if kind=='banks'else busy(region)if kind=='busy'else timing(region,int(sys.argv[3],0))
 result.update(test=kind,region=region,mode=int(os.environ.get('KNUCKLES_TEST_MODE','4')),rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest())
 target=OUT/f'test-knuckles-{kind}-{region}-mode{os.environ.get("KNUCKLES_TEST_MODE","4")}{"-"+sys.argv[3]if len(sys.argv)>3 else ""}.json';target.write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result))
