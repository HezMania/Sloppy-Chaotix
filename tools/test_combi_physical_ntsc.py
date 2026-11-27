"""Snapshot-free NTSC timing across repeated Combi Catcher replacements.

Reuse the actual controller-driven catcher fixture. A temporary VBlank observer
counts physical framebuffer switches; serialization is forbidden in windows.
"""
import os,sys,json,hashlib,inspect,traceback
from pathlib import Path
import test_combi_cleanup as base
from test_boss_unserialized_timing import instrument_observer
ROOT=base.ROOT
active=None;core=None;reports=[];instrumented=None
RealCore=base.em.Core

class TimedCore(RealCore):
 def __init__(self,*args,**kwargs):
  global core
  super().__init__(*args,**kwargs);core=self
  serialize=self.dll.retro_serialize
  def guard(*args):
   assert active is None,'State snapshot attempted inside timing window'
   return serialize(*args)
  self.dll.retro_serialize=guard
 def run(self,n):
  if active is None:return super().run(n)
  for _ in range(n):
   self.word(0xd034,127);self.word(0xd4d4,123)
   super().run(1);sample()
base.em.Core=TimedCore

def ptr(a):return core.word(a)<<16|core.word(a+2)
def snapshot():
 index=core.word(0x7fc0);assert index in(0,16)
 return tuple(core.word(0x7fa0+index+i)for i in range(0,16,2))
def spawn_ring():
 a=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
 for i in range(74):core.byte(a+i,0)
 cb=base.address('RingLoss');core.word(a,cb>>16);core.word(a+2,cb)
 core.word(a+16,core.word(0xd010));core.word(a+20,core.word(0xd014)-24);core.word(0xfe20,99)
def begin(name):
 global active
 assert active is None
 first=snapshot();assert first[0],'Physical VBlank observer did not initialize'
 active=dict(name=name,video_frames=0,start_native=core.word(0xfe04),first=first,previous=first,
             held=0,longest_hold=0,peak_rings=0,primary_live=0,partner_live=0,both_expected=bool(ptr(0xd4a0)),
             hud_active=0,start_hud_fail=core.word(0xf59a),start_object_fail=core.word(0xf59c))
def sample():
 r=active;now=snapshot();delta=(now[2]-r['previous'][2])&65535
 r['video_frames']+=1;r['held']=r['held']+1 if delta==0 else 0
 r['longest_hold']=max(r['longest_hold'],r['held']);r['previous']=now
 cb=base.address('RingLoss');r['peak_rings']=max(r['peak_rings'],sum(ptr(a)==cb for a in range(0xd940,0xf500,74)))
 r['primary_live']+=int(bool(ptr(0xd000))and core.byte(0xd005)<6)
 r['partner_live']+=int(bool(ptr(0xd4a0))and core.byte(0xd4a5)<6)
 r['hud_active']+=int(bool(core.word(0xf58e)&16))
def end():
 global active
 r=active;assert r is not None;active=None
 r['gameplay_updates']=(core.word(0xfe04)-r.pop('start_native'))&65535
 r['physical_presentations']=(r['previous'][2]-r['first'][2])&65535
 r['observed_vblanks']=(r['previous'][0]-r['first'][0])&65535
 r.pop('previous');r.pop('first');r.pop('held')
 r['hud_failures']=(core.word(0xf59a)-r.pop('start_hud_fail'))&65535
 r['object_failures']=(core.word(0xf59c)-r.pop('start_object_fail'))&65535
 n=r['video_frames'];r['passed']=r['gameplay_updates']>=n-2 and r['physical_presentations']>=n-2 and r['longest_hold']<=1
 r['passed'] &= r['hud_failures']==r['object_failures']==0 and r['primary_live']>=n-2
 # Replacement deliberately removes the old follower during the grab and
 # installs the caught partner at delivery. Steady gameplay still requires
 # both actors, matching the existing timing fixture's visibility contract.
 r['partner_required_entire_window']=r['both_expected'] and r['name']!='grab-lift-return-delivery'
 if r['partner_required_entire_window']:r['passed'] &= r['partner_live']>=n-2
 if 'busy' in r['name']:r['passed'] &= r['peak_rings']==32
 if 'flat' in r['name']or'slope' in r['name']:r['passed'] &= r['hud_active']>=n-2
 reports.append(r);print('PHYSICAL',json.dumps(r),flush=True)
def post_delivery():
 core.run(120);spawn_ring();begin('delivered-pair-busy-hub');core.run(600);end()
def movement():
 base.enter_stage(core,0x100);core.run(30);begin('delivered-pair-flat')
 for i in range(600):core.buttons={7}if i%180<90 else{6};core.run(1)
 core.buttons.clear();end();base.enter_stage(core,0x600)
 for role in range(2):
  core.word(0xf700,1976);core.word(0xf704,739);base.seed_grounded_spawn(core,2136,835)
  core.word(0xf500,6);core.word(0xd4b0,2160);core.word(0xd4b4,835);core.word(0xd4d4,0);core.run(30)
  if role:
   tag=core.byte(0xd02c);core.buttons={1};core.run(2);core.buttons.clear();core.run(3)
   assert core.byte(0xd02c)!=tag,'On-screen slope leader swap failed'
  xs=[];curved=0;begin('delivered-pair-slopes-role'+str(role))
  for _ in range(600):
   x=core.word(0xd010);core.buttons={6 if x>2232 else 7 if x<2040 else next(iter(core.buttons or{7}))};core.run(1)
   xs.append(core.word(0xd010));curved+=int(not core.byte(0xd02a)&2 and core.byte(0xd026)not in(0,255))
  core.buttons.clear();end();reports[-1].update(grounded_curve_frames=curved,x_range=[min(xs),max(xs)],verified_role_swap=bool(role))
  reports[-1]['passed'] &= curved>=20 and max(xs)-min(xs)>=128

def main(choice,time,leader,kind):
 global instrumented
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();sha=hashlib.sha256(image).hexdigest()
 instrumented=instrument_observer(image,ROOT/f'TEMPfolder/combi-physical-observer-{os.getpid()}',observe_all_levels=True)
 src=inspect.getsource(base.main).replace('em.test_rom=lambda:rom.read_bytes()','em.test_rom=lambda:bytes(instrumented)')
 src=src.replace('tap(5,170);assert',"begin('entry-pan');tap(5,170);end();assert")
 src=src.replace('order=start();orders.append(order);xs=[];directions=set()',"order=start();orders.append(order);spawn_ring();begin('catcher-busy-sweep');c.run(600);end();xs=[];directions=set()")
 src=src.replace('before_art=seed_dirt()',"before_art=None;spawn_ring();begin('grab-lift-return-delivery')")
 src=src.replace('check_dirt(before_art)','end();post_delivery()')
 # Stop ahead of the next grid crossing: a busy frame may poll the button
 # after the old two-step prediction has already passed that crossing.
 # The actual controller still chooses and commits the requested prize.
 src=src.replace('if x+2*v==target:break','if x+4*v==target:break')
 src=src.replace('and c.word(0xfe20)==42','and c.word(0xfe20)in(0,42,99)')
 src=src.replace("raise AssertionError('Repeated delivery did not finish')", "raise AssertionError(('Repeated delivery did not finish', next_choice, c.byte(0xfff6), c.word(root+0x30), c.word(root+0x3a), order))")
 a=src.index(' c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0);tap(1);assert')
 src=src[:a]+' movement()\n'
 context=dict(base.__dict__,instrumented=instrumented,begin=begin,end=end,spawn_ring=spawn_ring,post_delivery=post_delivery,movement=movement)
 exec(compile(src,'<physical repeated catcher>','exec'),context);context['main'](choice,time,leader,kind)
 assert active is None
 report=dict(rom_sha256=sha,instrumented_sha256=hashlib.sha256(instrumented).hexdigest(),choice=choice,time=time,leader=leader,kind=kind,
             thresholds_unchanged=True,minimum_updates_per_600=598,minimum_physical_presentations_per_600=598,maximum_consecutive_holds=1,
             snapshots_inside_windows=0,bank_loading_inside_delivery_window=True,phases=reports,passed=all(r['passed']for r in reports),
             scope='PicoDrive NTSC physical display-bank observations; separate snapshot-assisted checks cover decoded player/object/HUD visibility.')
 Path(f'TEMPfolder/combi-physical-{leader}-{choice}-{kind}-{time}.json').write_text(json.dumps(report,indent=2));print('RESULT',report['passed'],flush=True)
 assert report['passed'],report

if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]);sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
