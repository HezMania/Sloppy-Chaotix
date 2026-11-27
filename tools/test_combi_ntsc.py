"""NTSC catcher and replacement timing; fixed >=N-2 updates/presentations, <=1 hold."""
import os,sys,json,hashlib,re,struct,inspect,traceback
from pathlib import Path
from functools import lru_cache
import test_combi_replacement as base
from test_ring_loss import RenderState
from test_mm_32x import coherent_native_source
ROOT=base.ROOT;reports=[];active=None;meter=None;core=None;shlabels=None
RealCore=base.em.Core
class TimedCore(RealCore):
 def __init__(self,*a,**k):
  global core
  super().__init__(*a,**k);core=self
 def run(self,n):
  if active is None:return super().run(n)
  for _ in range(n):
   self.word(0xd034,127);self.word(0xd4d4,123)
   super().run(1);sample()
base.em.Core=TimedCore

def ptr(a):return core.word(a)<<16|core.word(a+2)
def spawn_ring():
 a=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
 for i in range(74):core.byte(a+i,0)
 cb=base.address('RingLoss');core.word(a,cb>>16);core.word(a+2,cb)
 core.word(a+16,core.word(0xd010));core.word(a+20,core.word(0xd014)-24);core.word(0xfe20,99)

def begin(name):
 global active,meter
 if meter is None:meter=RenderState(core)
 first=meter.sample()[0]
 active=dict(name=name,video_frames=0,start_native=core.word(0xfe04),first=first,previous=first,held=0,longest_hold=0,peak_rings=0,model_frames=0,player_frames=0,coherent=0,submitted_both=0,decoded_both=0,decoded_primary=0,both_expected=bool(ptr(0xd4a0)),hud_active=0,start_hud_fail=core.word(0xf59a),hold_trace=[])
def sample():
 global shlabels
 r=active;now,models=meter.sample();r['video_frames']+=1;r['held']=r['held']+1 if now==r['previous']else 0;r['previous']=now;r['longest_hold']=max(r['longest_hold'],r['held']);r['model_frames']+=bool(models)
 r['peak_rings']=max(r['peak_rings'],sum(ptr(a)==base.address('RingLoss')for a in range(0xd940,0xf500,74)))
 r['player_frames']+=int(ptr(0xd000)==base.address('SonicPlayer'))
 p=((base.address('Mars_Publish'),base.address('Mars_SendStage')),(base.address('Mars_ReadPose'),base.address('Mars_TailFrameIDs')))
 safe=coherent_native_source(meter.buffer.raw,core.word(0xf586),p)
 if safe is not None:r['coherent']+=1;r['submitted_both']+=int(safe)
 r['hud_active']+=int(bool(core.word(0xf58e)&16))
 if shlabels is None:
  ls=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',ROOT/'32x/generated/sh2.lst')).read_text();shlabels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',ls,re.M)[1],16)&0x3ffff for n in('PackedFrame','TailsCommands','Command','DrawTarget')}
 raw=meter.buffer.raw;at=12
 while at+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,at);at+=5
  if k==36:
   d=raw[at:at+n]
   def w(name):p=shlabels[name];return d[p+1]<<8|d[p]
   p=shlabels['DrawTarget'];target=int.from_bytes(bytes((d[p+1],d[p],d[p+3],d[p+2])),'big')
   r['decoded_primary']+=int(bool(w('PackedFrame')&127)and(target!=0 or bool(w('Command')&0x200)))
   r['decoded_both']+=int(bool(w('PackedFrame')&127)and bool(w('TailsCommands')&0x200)and(target!=0 or bool(w('Command')&0x200)))
   break
  at+=n
 if r['held']>1 and len(r['hold_trace'])<8:r['hold_trace'].append(dict(frame=r['video_frames'],held=r['held'],native=core.word(0xfe04)))
def end():
 global active
 r=active;active=None;r['gameplay_updates']=(core.word(0xfe04)-r.pop('start_native'))&65535;r['presented_frames']=(r.pop('previous')-r.pop('first'))&0xffffffff;r.pop('held')
 r['hud_submission_failures']=(core.word(0xf59a)-r.pop('start_hud_fail'))&65535
 r['passed']=r['gameplay_updates']>=r['video_frames']-2 and r['presented_frames']>=r['video_frames']-2 and r['longest_hold']<=1
 if r['name']in('catcher-busy-sweep','delivered-pair-busy-hub'):
  r['passed'] &= r['peak_rings']==32 and r['decoded_primary']>=r['video_frames']-2 and r['model_frames']>=100
  if r['both_expected']:r['passed'] &= r['submitted_both']>=r['video_frames']-2 and r['decoded_both']>=r['video_frames']-2
 if r['name'].startswith('delivered-pair-flat')or r['name'].startswith('delivered-pair-slopes'):r['passed'] &= r['hud_active']>=r['video_frames']-2
 r['passed'] &= r['hud_submission_failures']==0
 reports.append(r);print('TIMING',json.dumps(r),flush=True)

def delivered():
 # Transition loading is outside the gameplay measurement window.
 core.run(360)
 core.word(0xf700,1552);base.seed_grounded_spawn(core,1712,169);core.run(40)
 spawn_ring();begin('delivered-pair-busy-hub');core.run(600);end()

def movement():
 base.enter_stage(core,0x100);core.run(30)
 begin('delivered-pair-flat')
 for i in range(600):
  core.buttons={7}if i%180<90 else{6};core.run(1)
 core.buttons.clear();end()
 base.enter_stage(core,0x600)
 for role in range(2):
  core.word(0xf700,1976);core.word(0xf704,739);base.seed_grounded_spawn(core,2136,835)
  core.word(0xf500,6);core.byte(0xd4a5,2);core.word(0xd4b0,2160);core.word(0xd4b4,835);core.word(0xd4d4,0);core.run(30)
  if role:
   before_tag=core.byte(0xd02c)
   core.word(0xf500,6);core.buttons={1};core.run(2);core.buttons.clear();core.run(3)
   assert core.byte(0xd02c)!=before_tag,'Slope leader swap did not occur'
  xs=[];curved=0;begin('delivered-pair-slopes-role'+str(role))
  for _ in range(600):
   x=core.word(0xd010);core.buttons={6 if x>2232 else 7 if x<2040 else next(iter(core.buttons or{7}))};core.run(1)
   xs.append(core.word(0xd010));curved+=int(not core.byte(0xd02a)&2 and core.byte(0xd026)not in(0,255))
  core.buttons.clear();end();reports[-1].update(grounded_curve_frames=curved,x_range=[min(xs),max(xs)],leader_render_tag=core.byte(0xd02c),verified_role_swap=bool(role))
  reports[-1]['passed'] &= curved>=20 and max(xs)-min(xs)>=128

src=inspect.getsource(base.main)
src=src.replace('tap(5,100);assert',"begin('entry-pan');tap(5,100);end();assert")
a=src.index(' orders=[]');b=src.index(' for _ in range(160):',a)
src=src[:a]+''' order=start();orders=[order];spawn_ring();begin('catcher-busy-sweep');c.run(600);end()
 target=1592+48*order.index(choice)
'''+src[b:]
src=src.replace(' c.buttons.add(8);c.run(2);'," spawn_ring();begin('grab-lift-return-delivery');c.buttons.add(8);c.run(2);")
src=src.replace(' assert c.byte(0xffe3)==leader+1'," end()\n assert c.byte(0xffe3)==leader+1")
src=src.replace(" c.run(360);assert", " delivered();assert")
a=src.index(' c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0);tap(1);assert')
src=src[:a]+''' movement()
'''
ctx=dict(base.__dict__,begin=begin,end=end,spawn_ring=spawn_ring,delivered=delivered,movement=movement)
exec(compile(src,'<selected Combi NTSC>','exec'),ctx)
if __name__=='__main__':
 choice,time,leader=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);kind=sys.argv[4]
 try:
  ctx['main'](choice,time,leader,kind)
  result=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),choice=choice,time=time,leader=leader,kind=kind,emulator='PicoDrive libretro NTSC',minimum_updates_per_600=598,minimum_presentations_per_600=598,maximum_hold=1,loading_excluded=True,phases=reports,passed=all(r['passed']for r in reports))
  (ROOT/f'32x/generated/test-combi-ntsc-{leader}-{choice}-{kind}-{time}.json').write_text(json.dumps(result,indent=2)+'\n')
  assert result['passed'],result
  print('PASS',flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

