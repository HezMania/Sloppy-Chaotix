import sys,os,json,hashlib,re,traceback
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
R=Path('.');path=R/'TEMPfolder/chaotix-compare.32x';image=path.read_bytes();base=(R/'TEMPfolder/chaotix-baseline.32x').read_bytes();diff=[i for i,(a,b)in enumerate(zip(base,image))if a!=b];assert len(base)==len(image)==0x300000
assert all(0x3316<=i<0x34b2 or i in(0x18e,0x18f) for i in diff),[hex(i)for i in diff if not 0x3316<=i<0x34b2][:10]
em.test_rom=lambda:image;region=sys.argv[1];c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region)
def tap(b,settle=2):c.buttons.add(b);c.run(2);c.buttons.clear();c.run(settle)
def positions():return [(c.word(c.word(p)+8),c.word(c.word(p)+12))for p in(0xe034,0xe036)]
rows=[]
for zone in range(5):
 for time in range(4):
  if rows:c.dll.retro_reset()
  c.run(240);assert c.word(0xdfde)==0x30 and c.word(0xdfe0)==4 and c.byte(0xffec)==255 and c.byte(0xffee)==255
  for _ in range(zone):tap(7)
  tap(5);stage=1+(zone+time)%5
  for _ in range(stage-1):tap(7)
  tap(5)
  for _ in range(time):tap(7)
  assert (c.word(0xfbc0),c.word(0xdff4),c.word(0xdff6))==(zone,stage,time*2)
  tap(3,600);assert c.word(0xdfde)==0x18 and c.word(0xdff2)==zone
  tap(3);before=positions();c.buttons.add(7);c.run(8);c.buttons.clear();after=positions();assert after==[(x+16,y)for x,y in before],(zone,time,'right',before,after)
  before=after;c.buttons.update((4,8));c.run(8);c.buttons.clear();after=positions();assert after==[(x,y-32)for x,y in before],(zone,time,'upC',before,after)
  tap(3);assert c.word(0xdfde)==0x18
  rows.append(dict(zone=zone,stage=stage,time=time*2,menu_launch=True,paused_free_movement=True,resume=True));print('PASS',region,zone,stage,time,flush=True)
c.dll.retro_reset();c.run(240);assert c.word(0xdfde)==0x30 and c.byte(0xffec)==255
assert path.read_bytes()==image
report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),unmodified_gameplay_and_sh2_binary=True,changed_bytes=len(diff),changed_range=[hex(min(i for i in diff if i>0x200)),hex(max(diff))],startup_level_select=True,debug_default=True,reset_level_select=True,cases=rows)
(R/f'TEMPfolder/chaotix-comparison-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS ALL',region,flush=True);os._exit(0)
