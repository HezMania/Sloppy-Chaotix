import sys,os,json,hashlib,re,traceback
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
R=Path('.');path=R/'TEMPfolder/chaotix-compare3.32x';image=path.read_bytes();base=(R/'TEMPfolder/chaotix-baseline.32x').read_bytes();diff=[i for i,(a,b)in enumerate(zip(base,image))if a!=b];assert len(base)==len(image)==0x300000
assert all(0x348c<=i<0x351c or 0x3d32<=i<0x3d36 or 0x396a<=i<0x3970 or i in(0x18e,0x18f) for i in diff),[hex(i)for i in diff if not 0x3316<=i<0x34b2][:10]
em.test_rom=lambda:image;region=sys.argv[1];c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region)
def tap(b,settle=2):c.buttons.add(b);c.run(2);c.buttons.clear();c.run(settle)
def positions():return [(c.word(c.word(p)+8),c.word(c.word(p)+12))for p in(0xe034,0xe036)]
rows=[]
for zone in range(5):
 for stage in (1,):
  for time in (1,):
   if rows:c.dll.retro_reset()
   c.run(240);assert c.word(0xdfde)==0x30 and c.word(0xdfe0)==4 and c.byte(0xffec)==255 and c.byte(0xffee)==255
   for _ in range(zone):tap(7)
   tap(5)
   for _ in range(stage-1):tap(7)
   tap(5)
   for _ in range(time):tap(7)
   assert (c.word(0xfbc0),c.word(0xdff4),c.word(0xdff6))==(zone,stage,time*2)
   tap(5);tap(5);tap(5);tap(7) # Two-player mode
   tap(3,600);assert c.word(0xdfde)==0x18 and c.word(0xdff2)==zone and c.byte(0xe05c)==0x10
   # Normal play, not just a loaded scene: real walking, jumping and follower AI.
   start_time=c.word(0xe010);motion=set();rises=0;camera=set()
   for frame in range(240):
    c.buttons={7} if frame<180 else set()
    if frame%60 in range(20,28):c.buttons.add(8)
    c.buttons2=set(c.buttons);c.run(1);motion.add(tuple(positions()));camera.add((c.word(0xc1de),c.word(0xc1ee)))
   c.buttons.clear();c.buttons2.clear()
   assert len(motion)>30 and c.word(0xe010)!=start_time,(zone,stage,time,'normal physics froze',len(motion),start_time,c.word(0xe010))
   tap(3);before=positions();c.buttons.add(7);c.run(8);c.buttons.clear();after=positions();assert after==[(x+16,y)for x,y in before],(zone,time,'right',before,after)
   before=after;c.buttons.update((4,8));c.run(8);c.buttons.clear();after=positions();assert after==[(x,y-32)for x,y in before],(zone,time,'upC',before,after)
   tap(3);assert c.word(0xdfde)==0x18
   rows.append(dict(zone=zone,stage=stage,time=time*2,menu_launch=True,normal_play_frames=240,normal_motion_samples=len(motion),camera_samples=len(camera),level_timer_advanced=True,paused_free_movement=True,resume=True));print('PASS',region,zone,stage,time,len(motion),flush=True)
c.dll.retro_reset();c.run(240);assert c.word(0xdfde)==0x30 and c.byte(0xffec)==255
assert path.read_bytes()==image
report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),unmodified_gameplay_and_sh2_binary=True,changed_bytes=len(diff),changed_range=[hex(min(i for i in diff if i>0x200)),hex(max(diff))],startup_level_select=True,debug_default=True,reset_level_select=True,cases=rows)
(R/f'TEMPfolder/chaotix-comparison3-two-player-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS ALL',region,flush=True);os._exit(0)
