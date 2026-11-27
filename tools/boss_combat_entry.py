"""Optional real cold-owned entry for guided gameplay; no save-state timing observer."""
import os
from test_level_entry import request_stage

def enter(c,stage,encounter):
 owned=os.environ.get('BOSS_COMBAT_PIPELINE')=='1'
 if owned:
  assert 1<=encounter<=7,'Main producer predicate requires a boss encounter'
  c.word(0xf5ac,2)
 request_stage(c,stage,encounter=encounter)
 if not owned:return None
 def lng(a):return c.word(a)<<16|c.word(a+2)
 for frame in range(1200):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  if c.word(0x7b82)==2 and c.word(0x7bae)==1 and lng(0x7bb4)>=5:break
 else:raise AssertionError(('Cold combat failed',encounter,c.word(0x7b82),c.word(0x7bac)))
 c.word(0x7bda,1);c.byte(0x7d79,1)
 for _ in range(60):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 assert c.word(0x7b82)==2 and c.word(0x7bae)==1 and not c.word(0x7bac) and c.byte(0x7d79)==1
 return dict(cold_frames=frame+1,epoch=c.word(0x7b84),presented_before_guidance=lng(0x7bb4),MainEnable=1,FIFO=1,no_state_save_load=True)

def finish(c,entry,encounter,next_encounter=0):
 if entry is None:return None
 if next_encounter:
  for frame in range(1800):
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   if c.byte(0xf600)==12 and c.byte(0xff8d)==next_encounter and c.word(0xf5aa)==0x4250 and c.word(0x7b82)==2 and c.word(0x7b84)!=entry['epoch'] and not c.word(0x7bac):
    result=dict(real_source_chain_loaded=True,next_encounter=next_encounter,OwnerMagic=0x4250,Mode=2,epoch=c.word(0x7b84),loading_video_frames=frame+1)
    if os.environ.get('BOSS_TEST_PHYSICAL_TIMING')=='1':
     for _ in range(120):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
     def snapshot():
      at=0x7fa0+c.word(0x7fc0)
      return tuple(c.word(at+i)for i in range(0,16,2))
     prior=snapshot();native=c.word(0xfe04);updates=flips=held=longest=0
     for _ in range(600):
      c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);now=snapshot()
      delta=(now[2]-prior[2])&65535
      assert delta==((now[6]-prior[6])&65535)==((now[7]-prior[7])&65535),'Kai physical presentation mismatch'
      assert c.byte(0xff8d)==next_encounter and not c.word(0x7bac),'Kai transition did not remain live'
      value=c.word(0xfe04);updates+=(value-native)&65535;flips+=delta
      held=held+1 if delta==0 else 0;longest=max(longest,held);prior=now;native=value
     result['post_transition_timing']=dict(passed=updates>=598 and flips>=598 and longest<=1,video_frames=600,gameplay_updates=updates,physical_presentations=flips,longest_renderer_hold=longest,physical_ticket_checks=600,state_saves=0,loading_excluded_from_live_gameplay_window=True,thresholds_unchanged=True)
    return result
  raise AssertionError(('Source chain barrier failed',encounter,next_encounter,c.byte(0xff8d),c.word(0x7b84),c.word(0x7bac)))
 c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xff8d)==0 and c.word(0x7b82)==0 and c.word(0xf5aa)==0,('Defeat barrier failed',encounter,c.byte(0xf600),c.byte(0xff8d),c.word(0x7b82),c.word(0x7bac))
 return dict(real_defeat_hub_loaded=True,OwnerMagic=0,Mode=0)
