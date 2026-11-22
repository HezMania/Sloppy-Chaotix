"""NTSC launch timing: unchanged N-2 native/presented updates, at most one hold."""
import os,sys,json,traceback,hashlib,struct,inspect
from pathlib import Path
import test_world_launch_pad as base
from test_ring_loss import RenderState
ROOT=base.ROOT;RealCore=base.em.Core;phases={};trace=[];last_core=None;forced_phase=None
class TimedCore(RealCore):
 def __init__(self,*a,**k):
  global last_core
  super().__init__(*a,**k);self.meter=None;self.wheel=None;self.busy_phases=set();last_core=self
 def run(self,n):
  if self.meter is None and self.word(0xfe10)==0x800 and self.byte(0xf600)==12:self.meter=RenderState(self)
  if self.meter is None:return super().run(n)
  for _ in range(n):
   if self.wheel is None:
    obj=base.address('World_Obj274')
    self.wheel=next((a for a in range(0xd940,0xf500,74)if self.word(a)<<16|self.word(a+2)==obj and self.byte(a+0x2c)==0x14),None)
   state=self.word(self.wheel+0x30)if self.wheel else 0
   phase=('flight'if self.word(self.wheel+0x34)else'ride')if state==15 else('charge'if self.word(self.wheel+0x32)else'waiting')if state==14 else None
   if forced_phase is not None:phase=forced_phase
   measuring=phase is not None and(forced_phase is not None or self.word(0xfe10)==0x800)and self.byte(0xf600)==12 and not self.word(0xfe02)
   if measuring and 'busy'in sys.argv[4:] and phase in('ride','flight')and phase not in self.busy_phases:
    obj=next(a for a in range(0xd940,0xf500,74)if not(self.word(a)|self.word(a+2)))
    cb=base.address('RingLoss');self.word(obj,cb>>16);self.word(obj+2,cb);self.word(obj+16,self.word(0xd010));self.word(obj+20,self.word(0xd014)-24);self.word(0xfe20,99);self.busy_phases.add(phase)
   if measuring and 'busy'in sys.argv[4:]:self.word(0xd034,127);self.word(0xd4d4,123)
   if measuring:
    before=self.meter.sample()[0];native=self.word(0xfe04);hud_fail=self.word(0xf59a)
   super().run(1)
   if not measuring:continue
   after,models=self.meter.sample();dn=(self.word(0xfe04)-native)&65535;dp=(after-before)&0xffffffff
   r=phases.setdefault(phase,dict(frames=0,updates=0,presentations=0,current_hold=0,longest_hold=0,scroll_failures=0,hud_failures=0,hud_active=0,busy_ring_peak=0,boundary_samples=[]))
   r['frames']+=1;r['updates']+=dn;r['presentations']+=dp;r['current_hold']=r['current_hold']+1 if not dp else 0;r['longest_hold']=max(r['longest_hold'],r['current_hold'])
   r['hud_failures']+=(self.word(0xf59a)-hud_fail)&65535;r['hud_active']+=int(bool(self.word(0xf58e)&16))
   r['busy_ring_peak']=max(r['busy_ring_peak'],sum((self.word(a)<<16|self.word(a+2))==base.address('RingLoss')for a in range(0xd940,0xf500,74)))
   row=dict(phase=phase,frame=r['frames'],updates=dn,presentations=dp,camera_x=self.word(0xf700),player_x=self.word(0xd010),player_y=self.word(0xd014),models=len(models),native_pc=hex(struct.unpack_from('<I',self.meter.buffer.raw,81)[0]))
   trace.append(row)
   if phase in('ride','flight'):
    camera=self.word(0xf700);fg=(-self.word(0xcc00))&65535
    delta=(camera-fg+32768)%65536-32768
    row['foreground_scroll_lag']=delta
    if abs(delta)>16:r['scroll_failures']+=1

   if (not dp or not dn)and len(r['boundary_samples'])<12:r['boundary_samples'].append(row)
base.em.Core=TimedCore
source=inspect.getsource(base.main).replace('c.run(240);assert','c.run(600);assert')
exec(compile(source,'<NTSC launch fixture>','exec'),base.__dict__)
def regressions():
 global forced_phase
 c=last_core
 base.enter_stage(c,0x100);c.run(30);forced_phase='flat-HUD'
 for i in range(600):c.buttons={7}if i%180<90 else{6};c.run(1)
 c.buttons.clear();forced_phase=None
 base.enter_stage(c,0x600)
 for role in range(2 if c.word(0xff84)&1 else 1):
  c.word(0xf700,1976);c.word(0xf704,739);base.seed_grounded_spawn(c,2136,835);c.run(30)
  if role:
   c.word(0xf500,6);c.buttons={1};c.run(2);c.buttons.clear();c.run(3)
  forced_phase='slopes-role'+str(role);curves=0
  for _ in range(600):
   x=c.word(0xd010);c.buttons={6 if x>2232 else 7 if x<2040 else next(iter(c.buttons or{7}))};c.run(1)
   curves+=int(not c.byte(0xd02a)&2 and c.byte(0xd026)not in(0,255))
  phases[forced_phase]['curved_frames']=curves
  assert curves>=100,('Insufficient actual slope motion',role,curves)
  forced_phase=None;c.buttons.clear()

if __name__=='__main__':
 error=None
 try:
  base.main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
  if 'regressions'in sys.argv[4:]:regressions()
 except BaseException as e:traceback.print_exc();error=str(e)
 for name,r in phases.items():r['passed']=r['updates']>=r['frames']-2 and r['presentations']>=r['frames']-2 and r['longest_hold']<=1 and r['scroll_failures']==0 and r['hud_failures']==0
 for name,r in phases.items():
  if 'busy'in sys.argv[4:]and name in('ride','flight'):r['passed'] &= r['busy_ring_peak']>=32
  if name.startswith(('flat-','slopes-')):r['passed'] &= r['hud_active']>=r['frames']-2
 report=dict(kind=sys.argv[1],phases=phases,trace=trace,fixture_error=error,passed=not error and bool(phases)and all(r['passed']for r in phases.values()),rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),minimum_updates_per_600=598,minimum_presentations_per_600=598,maximum_hold=1)
 (ROOT/f"32x/generated/world-launch-ntsc-{sys.argv[1]}-{sys.argv[3]}{'-busy'if 'busy'in sys.argv[4:]else ''}.json").write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='trace'}),flush=True);os._exit(0 if report['passed']else 1)
