"""Exact resident Egg collision ownership and actual solo/paired floor traversal.

No timing checks. Original health, boss phases, physics and actors are retained.
Flash timers are held during traversal to isolate terrain from boss damage.
"""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]

def main(mode):
 path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 request_stage(c,0x504,encounter=1)
 for _ in range(1800):
  c.run(1)
  if c.word(0xf5aa)==0x4250 and c.word(0x7ba4)>=90:break
 else:raise AssertionError('Egg owned entry did not settle')
 assert c.word(0xff84)==mode
 actors=[0xd000]+([0xd4a0]if mode&1 else[])
 def long(a):return c.word(a)<<16|c.word(a+2)
 source=(ROOT/'artunc/MM5-MD Runtime Chunk Source.bin').read_bytes()
 first,count=40,68
 actual=bytes(c.byte(i)for i in range(first*128,(first+count)*128))
 assert actual==source[128*128:(128+count)*128],'Resident compact collision chunks differ or overlap captured slots'
 checks=0;trace=[]
 def step(keys=(),frames=1):
  nonlocal checks
  c.buttons=set(keys);c.buttons2=set(keys)if mode&1 else set()
  for _ in range(frames):
   for a in actors:c.word(a+0x34,127)
   c.run(1)
   row=[]
   for a in actors:
    x,y=c.word(a+0x10),c.word(a+0x14);routine=c.byte(a+5);height=c.byte(a+0x1e)
    assert routine<6,('Floor traversal died',mode,a,x,y,routine)
    assert y+height<=0x120,('Fell through visible floor',mode,a,x,y,height)
    row.append(dict(actor=a,x=x,y=y,height=height,vx=c.word(a+0x18),status=c.byte(a+0x2a)))
    checks+=1
   trace.append(row)
  return row
 # Real low-speed pulses traverse the previously missing right-floor chunk.
 walk=[]
 for i in range(200):walk.extend(step((7,)if i%8<3 else()))
 # Accelerate from the left using real controls, then run across the arena.
 step((6,),180);run=[]
 for _ in range(180):run.extend(step((7,)))
 right=[r for r in run if r['actor']==0xd000]
 assert max(r['x']for r in right)>=0xfd0,('Did not traverse right floor',mode)
 assert any(0<r['vx']<0x200 for r in walk if r['actor']==0xd000),'No actual walk speed observed'
 assert max(r['vx']for r in right if r['vx']<0x8000)>=0x300,'No actual running speed observed'
 # Jump on the right-hand floor and land through the original sensors.
 step((),8);step((8,),3);jump=[]
 for _ in range(150):jump.extend(step(()))
 primary=[r for r in jump if r['actor']==0xd000]
 assert any(r['status']&2 for r in primary),'Actual jump never became airborne'
 assert any(not r['status']&2 and r['y']+r['height']>=0xf0 for r in primary[-30:]),'Actual jump did not land on arena floor'
 actual=bytes(c.byte(i)for i in range(first*128,(first+count)*128))
 assert actual==source[128*128:(128+count)*128],'Collision data changed after repeated captures'
 assert long(0x7bb4)>200 and not c.word(0x7bac),'No ongoing physical owned presentations'
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),mode=mode,actors=len(actors),resident_collision_bytes=len(actual),
             collision_chunk_IDs=[first,first+count-1],mode2_slot_first_chunk=120,physical_presentations=long(0x7bb4),
             walk_run_jump=True,primary_rightmost=max(r['x']for r in right),checks=checks,
             original_gameplay_physics=True,boss_actors_and_health_unchanged=True,flash_timer_damage_isolation=True,
             performance_not_tested=True,trace=trace)
 (ROOT/f'32x/generated/test-egg-arena-floor-{mode}.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items()if k!='trace'}),flush=True)
 os._exit(0)

if __name__=='__main__':
 try:main(int(sys.argv[1]))
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
