import sys,os,json,hashlib,ctypes as C,struct
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,'tools')
import test_sound as e
from test_32x_sonic import address as lookup
from mm_busy_fixture import seed_grounded_spawn
from test_ring_loss import RenderState
from test_level_entry import enter_stage
r=Path.cwd();rom=Path(os.environ.get('ENGINE_TEST_ROM',str(r/'TEMPfolder/combi-catcher-wip.32x')));e.test_rom=lambda:rom.read_bytes();os.environ.setdefault('ENGINE_TEST_LISTING',str(r/'TEMPfolder/combi-catcher-wip.lst'));address=lru_cache(None)(lookup)
choice=int(sys.argv[1]);c=e.Core(r/'tools/32x/picodrive_libretro.dll');c.run(720);assert c.word(0xff84)==0
c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);assert not c.word(0xd4a0)
c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
ptr=lambda a:c.word(a)<<16|c.word(a+2)
root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
def press(button,frames=1):c.buttons.add(button);c.run(frames);c.buttons.clear();c.run(2)
press(5);c.run(12);assert c.word(root+0x30)==1
# Cancel and re-enter; ensure the owned prize objects disappear.
press(1);c.run(8);assert not c.word(root+0x30)
press(5);c.run(12);assert c.word(root+0x30)==1
for _ in range(choice-1):press(7)
assert c.word(root+0x3a)==choice-1
c.save_frame(str(r/f'TEMPfolder/combi-choice-{choice}.png'))
busy_report=None
if choice==3:
 burst=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
 for n in range(74):c.byte(burst+n,0)
 ring=address('RingLoss');c.word(burst,ring>>16);c.word(burst+2,ring);c.word(burst+16,1712);c.word(burst+20,144);c.word(0xfe20,99)
 busy=RenderState(c);first=prev=busy.sample()[0];native=c.word(0xfe04);hold=longest=peak=0
 for _ in range(600):
  c.run(1);now=busy.sample()[0];hold=hold+1 if now==prev else 0;longest=max(longest,hold);prev=now
  peak=max(peak,sum(ptr(a)==ring for a in range(0xd940,0xf500,74)))
 assert ((c.word(0xfe04)-native)&65535)>=598 and prev-first>=598 and longest<=1 and peak==32,('busy menu',peak,longest,prev-first)
 busy_report=dict(video_frames=600,updates=(c.word(0xfe04)-native)&65535,presented=prev-first,longest_hold=longest,peak_lost_rings=peak,sonic_prizes=6)
 print('PASS busy menu',busy_report,flush=True)
press(8);states=set()
for i in range(400):
 c.run(1);states.add(c.word(root+0x30))
 if c.byte(0xfff6):break
assert c.byte(0xfff6)==choice and set(range(2,9))<=states,(choice,states)
c.run(360);assert ptr(0xd4a0)==address('TailsFollower') and c.byte(0xd4a5)==2
assert c.byte(0xfff7)==0
expected=(1,0)if choice==2 else(0,1)
assert (c.byte(0xd02c),c.byte(0xd4cc))==expected,(choice,c.byte(0xd02c),c.byte(0xd4cc))
c.save_frame(str(r/f'TEMPfolder/combi-delivered-{choice}.png'))
print('delivery',choice,'mode',c.word(0xff84),'tags',expected,flush=True)
# Check leader control, A swapping, and retained identity through a standard stage load.
c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0)
press(1);assert c.byte(0xd02c)==expected[1],('swap',choice,c.byte(0xd02c),c.word(0xf500))
press(1);assert c.byte(0xd02c)==expected[0]
enter_stage(c,0x100);assert c.byte(0xfff6)==choice
assert (c.byte(0xd02c),c.byte(0xd4cc))==expected,('transition tags',choice,c.byte(0xd02c),c.byte(0xd4cc))
c.save_frame(str(r/f'TEMPfolder/combi-ghz-{choice}.png'))
state=RenderState(c);first=prev=state.sample()[0];native=c.word(0xfe04);hold=longest=0
for i in range(600):
 c.word(0xd034,127);c.word(0xd4d4,123)
 c.buttons={7}if i%180<90 else{6};c.run(1);now=state.sample()[0];hold=hold+1 if now==prev else 0;longest=max(longest,hold);prev=now
c.buttons.clear();updates=(c.word(0xfe04)-native)&65535;presented=prev-first
assert updates>=598 and presented>=598 and longest<=1,(choice,updates,presented,longest)
report=dict(choice=choice,default_solo=True,cancel_reentry=True,delivery_states=sorted(states),partner_tags=expected,leader_swap=True,stage_transition=True,updates=updates,presented=presented,longest_hold=longest,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest())
if busy_report:report['busy_catcher']=busy_report
if choice in(2,3):
 enter_stage(c,0x600)
 slope_rows=[]
 for role in range(2):
  c.word(0xf700,1976);c.word(0xf704,739);seed_grounded_spawn(c,2136,835)
  for _ in range(30):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  if role:
   c.word(0xf500,6);press(1)
  first=prev=state.sample()[0];native=c.word(0xfe04);hold=longest=curved=0;xs=[]
  for _ in range(600):
   x=c.word(0xd010);c.buttons={6 if x>2232 else 7 if x<2040 else next(iter(c.buttons or {7}))}
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);now=state.sample()[0];hold=hold+1 if now==prev else 0;longest=max(longest,hold);prev=now
   xs.append(c.word(0xd010));curved+=int(not c.byte(0xd02a)&2 and c.byte(0xd026)not in(0,255))
  c.buttons.clear();u=(c.word(0xfe04)-native)&65535;p=prev-first
  assert u>=598 and p>=598 and longest<=1 and curved>=20 and max(xs)-min(xs)>=128,('caught slope',choice,role,u,p,longest,curved)
  slope_rows.append(dict(role=role,updates=u,presented=p,longest_hold=longest,curve_frames=curved))
 report['slopes']=slope_rows
(r/f'32x/generated/test-combi-{choice}.json').write_text(json.dumps(report,indent=2));print('PASS',report,flush=True);os._exit(0)
