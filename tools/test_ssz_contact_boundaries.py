"""Actual SSZ boundary inputs and nonrolling source damage, no boss-state edits."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]

def main(mode,victim_slot):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,0x304,encounter=3)
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  if c.word(0xf5aa)==0x4250 and c.word(0x7ba4)>=60:break
 else:raise AssertionError('SSZ entry did not own presentation')
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 callback=address('CB_Actor');work=address('CB_Work')&65535;victim=0xd000+victim_slot*74
 assert ptr(victim),'No selected player'
 bounds=[]
 for key in(6,7):
  c.buttons={key};c.buttons2={key}if mode&1 else set();positions=[]
  for _ in range(150):
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   assert c.byte(0xd005)==2 and not c.word(0x7bac)
   positions.append(c.word(0xd010))
   assert 0x70<=positions[-1]<=0x1b0,('Escaped fixed arena',positions[-1])
  bounds.append(dict(input=key,minX=min(positions),maxX=max(positions)))
 c.buttons.clear();c.buttons2.clear();c.word(0xfe20,10);c.word(victim+0x34,0)
 c.byte(0xfe2d,0);initial_health=c.word(work+6);rolling=address('id_Roll');walk=address('id_Walk');contact=None
 for frame in range(3600):
  targets=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.word(a+14)==0x110 and c.byte(a+0x2c)==6]
  if targets:
   target=targets[0];c.word(victim+0x10,c.word(target+8));c.word(victim+0x14,c.word(target+12)-16)
   c.byte(victim+0x2a,(c.byte(victim+0x2a)&~4)|2);c.byte(victim+0x20,walk)
   c.byte(victim+0x1e,19);c.byte(victim+0x1f,9);c.word(victim+0x18,0);c.word(victim+0x1a,0x200)
  other=0xd4a0 if victim_slot==0 else 0xd000;c.word(other+0x34,127)
  if ptr(other):c.word(other+0x10,0x80);c.word(other+0x14,0x150)
  c.run(1)
  assert c.word(work+6)==initial_health,'Nonrolling damage guide changed boss health'
  if c.byte(victim+5)==4 and c.word(victim+0x34)>0:
   contact=dict(frame=frame,routine=c.byte(victim+5),flash=c.word(victim+0x34),rings=c.word(0xfe20));break
 assert contact,('No original nonrolling damage response',mode,victim_slot)
 report=dict(passed=True,sha256=hashlib.sha256(image).hexdigest(),mode=mode,victim_slot=victim_slot,boundaries=bounds,
             damage=contact,boss_health_unchanged=initial_health,real_source_collision=True,guided_player_pose_only=True,
             boss_health_phase_cooldown_not_edited=True,other_player_flash_held_and_placed_away_for_isolation=True,performance_not_tested=True)
 (ROOT/f'32x/generated/test-ssz-contact-boundaries-{mode}-{victim_slot}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
 os._exit(0)

if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

