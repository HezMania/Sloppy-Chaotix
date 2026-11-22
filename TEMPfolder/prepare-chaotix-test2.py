from pathlib import Path
s=Path('TEMPfolder/test-chaotix-comparison.py').read_text();s=s.replace('chaotix-compare.32x','chaotix-compare2.32x').replace('chaotix-comparison-','chaotix-comparison2-')
s=s.replace("assert all(0x3316<=i<0x34b2 or i in(0x18e,0x18f) for i in diff)","assert all(0x348c<=i<0x351c or 0x396a<=i<0x3970 or i in(0x18e,0x18f) for i in diff)")
s=s.replace('for time in range(4):','for stage in range(1,6):\n  for time in range(4):')
a=s.index('  if rows:');b=s.index('c.dll.retro_reset();c.run(240);assert',a);block=s[a:b];block=block.replace('tap(5);stage=1+(zone+time)%5','tap(5)')
needle="  tap(3);before=positions();"
insert='''  # Normal play, not just a loaded scene: real walking, jumping and follower AI.
  start_time=c.word(0xe010);motion=set();rises=0;camera=set()
  for frame in range(240):
   c.buttons={7} if frame<180 else set()
   if frame%60 in range(20,28):c.buttons.add(8)
   c.run(1);motion.add(tuple(positions()));camera.add((c.word(0xc1de),c.word(0xc1ee)))
  c.buttons.clear()
  assert len(motion)>30 and c.word(0xe010)!=start_time,(zone,stage,time,'normal physics froze',len(motion),start_time,c.word(0xe010))
  '''
block=block.replace(needle,insert+'tap(3);before=positions();')
block=block.replace('menu_launch=True,paused_free_movement=True,resume=True','menu_launch=True,normal_play_frames=240,normal_motion_samples=len(motion),camera_samples=len(camera),level_timer_advanced=True,paused_free_movement=True,resume=True')
block=block.replace("print('PASS',region,zone,stage,time,flush=True)","print('PASS',region,zone,stage,time,len(motion),flush=True)")
s=s[:a]+''.join(' '+line+'\n'for line in block.splitlines())+s[b:]
Path('TEMPfolder/test-chaotix-comparison2.py').write_text(s)
