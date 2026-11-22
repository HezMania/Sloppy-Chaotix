"""Selected camera-control and Spring Yard rebound checks; no timing suite."""
import os,sys,json,struct,hashlib,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from mm_busy_fixture import seed_grounded_spawn
from test_level_entry import enter_stage
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def main(action='idle',partner=False,direction='left',time=2):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.word(0xff84,int(partner));c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xffe8,time);enter_stage(c,0x800);c.word(0xf700,2540);c.word(0xf704,0);seed_grounded_spawn(c,2700,169)
 if action=='left':c.buttons={6}
 if action=='right':c.buttons={7}
 if action=='fast':c.word(0xd018,0x600);c.word(0xd01c,0x600)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 wheel=None;trace=[]
 for frame in range(900):
  c.run(1)
  if wheel is None:wheel=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14),None)
  if not wheel:continue
  state=c.word(wheel+0x30);x=c.word(0xd010);cam=c.word(0xf700)
  assert c.byte(0xd033)==0 and c.word(0x9f08)==0,'Roulette captured the leader'
  if state>=1:
   assert x>=cam+16,('Outside moving left screen edge',action,frame,x,cam)
   if action=='idle'and cam+16<=2700:assert x==2700,('Automatic right movement',frame,x,cam)
   trace.append((frame,cam,x,state))
  if frame==35:c.buttons.clear()
  if state==7:break
 else:raise AssertionError('Roulette failed to open')
 assert c.word(0xf700)==2816 and len(trace)>30
 c.buttons.clear();c.save_frame(str(ROOT/f'TEMPfolder/roulette-entry-{action}-{int(partner)}.png'))
 if action=='cancel':
  c.buttons={3};c.run(2);c.buttons.clear();c.run(2);c.buttons={1};c.run(2);c.buttons.clear();c.run(480)
  assert c.word(0xfe10)==0x800 and c.byte(0xf600)==12 and c.byte(0xd033)==0
  assert c.word(0x9fa0)==0 and c.byte(0x9fdc)==0,'Cancelled roulette left scripted camera ownership'
  c.word(0xf700,2540);c.word(0xf704,0);seed_grounded_spawn(c,2700,169)
  for _ in range(700):
   c.run(1);again=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14),None)
   if again and c.word(again+0x30)==7:break
  else:raise AssertionError('Roulette could not be entered again after cancellation')
  assert c.word(0xf700)==2816 and c.byte(0xd033)==0
  result=dict(passed=True,action=action,partner=partner,time=time,paused_return_to_hub=True,reentry_after_cancellation=True,performance_not_selected=True)
  (ROOT/f'32x/generated/roulette-entry-cancel-{int(partner)}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True);return
 # Isolate the collision callback for a precise reference launch vector.
 touched=0xd4a0 if direction.startswith('partner')else 0xd000
 direction=direction.replace('partner-','')
 offsets={'left':(-24,0),'right':(24,0),'above':(0,-36),'below':(0,36),'diagonal':(-20,-24)}
 dx,dy=offsets[direction]
 code=struct.pack('>HI',0x4ef9,address('DisplaySprite'))
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 original=ptr(touched)
 for a in(0xd000,0xd4a0):
  if ptr(a):
   c.word(a+16,2832);c.word(a+20,169)
   c.word(a,0xffff);c.word(a+2,0xf5c0)
 c.word(touched+16,c.word(wheel+16)+dx);c.word(touched+20,c.word(wheel+20)+dy);c.word(touched+24,0);c.word(touched+26,0)
 c.byte(touched+0x2a,2)
 for _ in range(8):
  c.run(1)
  if c.word(wheel+0x30)!=7:break
 assert c.word(wheel+0x30)==8,'Bumper contact did not stop roulette'
 signed=lambda v:v-65536 if v&32768 else v
 vx,vy=signed(c.word(touched+24)),signed(c.word(touched+26))
 if dx==0:assert vx==0 and vy==(0x700 if dy>0 else-0x700),(direction,vx,vy)
 elif dy==0:assert vy==0 and vx==(0x700 if dx>0 else-0x700),(direction,vx,vy)
 else:assert vx<0 and vy<0 and abs((vx*vx+vy*vy)**0.5-0x700)<20,(direction,vx,vy)
 assert c.byte(touched+0x2a)&2 and not c.byte(touched+0x33)
 c.word(touched,original>>16);c.word(touched+2,original);before=(c.word(touched+16),c.word(touched+20));c.run(8)
 after=(c.word(touched+16),c.word(touched+20));assert after!=before,'Rebound erased by scripted holding'
 assert c.word(wheel+0x30)>=8
 if direction=='below':
  # This isolated downward-hit fixture starts below the solid room floor.
  # Restore a valid landing position before checking the separate stage exit.
  c.word(touched+16,2832);c.word(touched+20,169);c.word(touched+26,0)
 # Prepare the now-manual pad gate before checking the separate stage exit.
 for _ in range(1200):
  if c.word(wheel+0x30)==14:
   pad=c.word(wheel+0x3a)
   if pad and c.word(pad+0x30)==1:
    for actor in(0xd000,0xd4a0):
     if ptr(actor):
      c.word(actor+16,c.word(pad+16)+8);c.word(actor+20,188-c.byte(actor+0x1e));c.word(actor+24,0);c.word(actor+26,0);c.byte(actor+0x2a,0)
  c.run(1)
  if c.word(0xfe10)!=0x800:break
 assert c.word(0xfe10)in(0x200,0x300,0x400,0x500,0x600),('Selected stage did not start',c.word(0xfe10))
 result=dict(passed=True,action=action,partner=partner,direction=direction,time=time,launch_velocity=[vx,vy],camera_samples=len(trace),selection_destination=c.word(0xfe10),rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
 (ROOT/f'32x/generated/roulette-entry-bumper-{action}-{int(partner)}-{direction}-{time}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1],bool(int(sys.argv[2])),sys.argv[3],int(sys.argv[4]))
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
