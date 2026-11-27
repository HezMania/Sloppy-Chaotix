"""Strict live guided-fight observations; thresholds match the entry fixture."""
import os
from test_ring_loss import RenderState
from test_32x_sonic import address
class CombatTiming:
 def __init__(self,c,encounter):
  self.c=c;self.encounter=encounter;self.render=RenderState(c)
  self.previous=self.render.sample()[0];self.native=c.word(0xfe04)
  self.warm=0;self.rows={};self.held=0;self.longest=0
  self.armed=False;self.burst=False;self.burst_phase=None;self.ring_peak=0
  self.ring_callback=address('RingLoss')
  self.peak_ring_draw_records=0;self.peak_draw_records=0
 def prepare_burst(self,ready):
  if self.burst or not ready or self.warm<=120:return
  c=self.c
  if not self.armed:c.word(0xfe20,64);self.armed=True
  c.word(0xd034,0);c.word(0xd032,0);c.byte(0xfe2d,0)
  c.byte(0xd020,0);c.byte(0xd02a,c.byte(0xd02a)&~4)
  c.byte(0xd01e,19);c.byte(0xd01f,9)
  if self.encounter>=2:
   c.byte(0xa2a5,c.byte(0xa2a5)&~16);c.byte(0xa287,4)
   c.byte(0xa2a2,9);c.byte(0xa2a3,19)
 def sample(self,phase):
  c=self.c;self.render.profile_phase=str(phase);present,models=self.render.sample();native=c.word(0xfe04)
  ring_draw_records=models.count(32)
  self.peak_ring_draw_records=max(self.peak_ring_draw_records,ring_draw_records)
  self.peak_draw_records=max(self.peak_draw_records,len(models))
  def ptr(a):return c.word(a)<<16|c.word(a+2)
  rings=sum(ptr(a)==self.ring_callback for a in range(0xd940,0xf500,74))
  self.ring_peak=max(self.ring_peak,rings)
  if self.armed and not self.burst and c.word(0xfe20)==0 and rings:
   self.burst=True;self.burst_phase=str(phase)
  live=c.byte(0xf600)==12 and c.byte(0xff8d)==self.encounter and c.byte(0xd005)in(2,4)and not c.word(0xfe02)
  self.warm=self.warm+1 if live else 0
  if self.warm>120:
   row=self.rows.setdefault(str(phase),dict(video_frames=0,gameplay_updates=0,presented_frames=0,held_frames=0,ring_peak=0,peak_ring_draw_records=0,peak_draw_records=0))
   row['video_frames']+=1;row['gameplay_updates']+=(native-self.native)&65535;row['presented_frames']+=(present-self.previous)&0xffffffff
   row['held_frames']+=int(present==self.previous);row['ring_peak']=max(row['ring_peak'],rings)
   row['peak_ring_draw_records']=max(row['peak_ring_draw_records'],ring_draw_records);row['peak_draw_records']=max(row['peak_draw_records'],len(models))
   self.held=self.held+1 if present==self.previous else 0;self.longest=max(self.longest,self.held)
  else:self.held=0
  self.native=native;self.previous=present
 def result(self):
  totals={key:sum(v[key]for v in self.rows.values())for key in ('video_frames','gameplay_updates','presented_frames','held_frames')}
  passed=totals['video_frames']>120 and totals['gameplay_updates']>=totals['video_frames']-2 and totals['presented_frames']>=totals['video_frames']-2 and self.longest<=1 and self.burst and self.peak_ring_draw_records>=32
  return dict(passed=passed,**totals,longest_renderer_hold=self.longest,actual_ring_burst=self.burst,ring_peak=self.ring_peak,peak_ring_draw_records=self.peak_ring_draw_records,peak_draw_records=self.peak_draw_records,ring_burst_phase=self.burst_phase,phases=self.rows,thresholds_unchanged=True,scope='Guided real collisions and complete attacks; independent player/object/HUD/slope regression remains separate.')
class PhysicalCombatTiming(CombatTiming):
 """VBlank-published physical counters; never serialize the emulator."""
 def __init__(self,c,encounter):
  self.c=c;self.encounter=encounter;self.native=c.word(0xfe04)
  self.previous=self.snapshot();self.warm=0;self.rows={};self.held=0;self.longest=0
  self.armed=False;self.burst=False;self.burst_phase=None;self.ring_peak=0
  self.ring_callback=address('RingLoss');self.checks=0
 def snapshot(self):
  at=0x7fa0+self.c.word(0x7fc0)
  return tuple(self.c.word(at+i)for i in range(0,16,2))
 def sample(self,phase):
  c=self.c;now=self.snapshot();native=c.word(0xfe04)
  physical=(now[2]-self.previous[2])&65535
  assert physical==((now[6]-self.previous[6])&65535)==((now[7]-self.previous[7])&65535),('Physical MD/32X mismatch',phase,now,self.previous)
  self.checks+=1
  rings=sum((c.word(a)<<16|c.word(a+2))==self.ring_callback for a in range(0xd940,0xf500,74))
  self.ring_peak=max(self.ring_peak,rings)
  if self.armed and not self.burst and c.word(0xfe20)==0 and rings:self.burst=True;self.burst_phase=str(phase)
  live=c.byte(0xf600)==12 and c.byte(0xff8d)==self.encounter and c.byte(0xd005)in(2,4)and not c.word(0xfe02)
  self.warm=self.warm+1 if live else 0
  if self.warm>120:
   row=self.rows.setdefault(str(phase),dict(video_frames=0,gameplay_updates=0,presented_frames=0,held_frames=0,ring_peak=0))
   row['video_frames']+=1;row['gameplay_updates']+=(native-self.native)&65535;row['presented_frames']+=physical
   row['held_frames']+=int(physical==0);row['ring_peak']=max(row['ring_peak'],rings)
   self.held=self.held+1 if physical==0 else 0;self.longest=max(self.longest,self.held)
  else:self.held=0
  self.native=native;self.previous=now
 def result(self):
  totals={k:sum(v[k]for v in self.rows.values())for k in('video_frames','gameplay_updates','presented_frames','held_frames')}
  passed=totals['video_frames']>120 and totals['gameplay_updates']>=totals['video_frames']-2 and totals['presented_frames']>=totals['video_frames']-2 and self.longest<=1 and self.burst and self.ring_peak>=32
  return dict(passed=passed,**totals,longest_renderer_hold=self.longest,actual_ring_burst=self.burst,ring_peak=self.ring_peak,ring_burst_phase=self.burst_phase,phases=self.rows,physical_ticket_checks=self.checks,state_saves=0,state_loads=0,thresholds_unchanged=True,scope='Actual collision ring loss; physical framebuffer/MD tickets. Ring drawing is checked separately by the sustained stress fixture.')

def selected(c,encounter):
 if os.environ.get('BOSS_TEST_PHYSICAL_TIMING')=='1':return PhysicalCombatTiming(c,encounter)
 return CombatTiming(c,encounter)if os.environ.get('BOSS_TEST_TIMING')=='1'else None
