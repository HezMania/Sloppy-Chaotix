"""Selected catapult trajectory check: real launch plus shared vertical physics."""
import json,os,hashlib,sys
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
R=Path(__file__).resolve().parents[1]
n=Native('auto');c=n.c;cases=[]
for mode,name in ((0,'Sonic'),(2,'Tails'),(4,'Knuckles')):
 for sub in range(6):
  for held in (False,True):
   c.word(0xff84,mode);c.word(0xfe08,0);c.word(0xf700,1040);c.word(0xf704,1440)
   for a in range(0xd940,0xf500,74):n.blank(a)
   n.actor(P,1440,1600);n.actor(Q,1440,1600)
   n.long(O,address('AA_Obj034'));c.word(O+16,1200);c.word(O+20,1600);c.byte(O+0x2c,sub)
   n.call('AA_Obj034');cats=[a for a in range(0xd940,0xf500,74)if n.readlong(a)==address('AA_Catapult')];assert len(cats)==1
   cat=cats[0];n.call('AA_Catapult',a0=cat);n.actor(P,1200,c.word(cat+20)-27)
   c.byte(0xf602,0x70 if held else 0)
   for tick in range(40):
    n.call('AA_Catapult',a0=cat)
    if c.word(P+0x1a)&0x8000:break
   force=-(0xa00,0xc00,0xf00)[sub%3];actual=(c.word(P+0x1a)+32768)%65536-32768
   assert actual==force,('Initial launch',name,sub,actual,force)
   start=(c.word(P+20)<<16)|c.word(P+22);expected=start;minimum=start;velocity=force;frames=0
   while velocity<0:
    c.byte(0xf602,0x70 if held else 0)
    n.call('Sonic_JumpHeight',a0=P);n.call('ObjectFall',a0=P)
    expected+=velocity*256;velocity+=0x38;frames+=1
    actual=(c.word(P+20)<<16)|c.word(P+22);vy=(c.word(P+0x1a)+32768)%65536-32768
    assert actual==expected and vy==velocity,('Launch shortened',name,sub,held,frames,hex(actual),hex(expected),vy,velocity)
    minimum=min(minimum,actual)
   cases.append(dict(character=name,variant=sub,jump_held=held,initial_velocity=force,ascent_updates=frames,rise_pixels=round((start-minimum)/65536,3)))
report=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_test='Launch trajectory only',region='NTSC',cases=cases,real_catapult_compression_and_launch=True,real_jump_height_and_gravity_routines=True,independent_fixed_point_trajectory=True,collision_recoil_and_timing_not_run=True)
(R/'32x/generated/test-aa-catapult-trajectory.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
