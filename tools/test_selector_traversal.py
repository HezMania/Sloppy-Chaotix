"""Selector real-input traversal: no player positions or boss states edited."""
import os,sys,json,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import wait_mapped_title
from boss_combat_entry import enter
ROOT=Path(__file__).resolve().parents[1]
def main(mode):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.buttons={3};c.run(2);c.buttons.clear();c.run(480);c.word(0xff84,mode)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned=enter(c,0x800,6);rows=[]
 def run(keys,n,label):
  c.buttons=set(keys);c.buttons2.clear();samples=[]
  for _ in range(n):
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   samples.append([c.word(0xd010),c.word(0xd014),c.byte(0xd005),c.byte(0xd02c),c.word(0xd018),c.word(0xd01c),c.byte(0xd02a),c.byte(0xd01e),c.byte(0xd01f)])
   assert c.byte(0xd005)<6,('death',label,samples[-1])
  rows.append(dict(label=label,samples=samples));return samples
 start=c.word(0xd010);r=run({7},180,'right_run');assert max(s[0]for s in r)-start>=160,('no_right_traversal',start,r[-1])
 right=c.word(0xd010);l=run({6},180,'left_run');assert right-min(s[0]for s in l)>=200,('no_left_traversal',right,l[-1])
 run(set(),720,'intro_complete');base=c.word(0xd014);j=run({7,8},2,'jump_press');j+=run({7},65,'jump_release');assert min(s[1]for s in j)<base-24,('no_jump',base,min(s[1]for s in j))
 run(set(),180,'landing');assert abs(c.word(0xd014)-base)<=6,('no_landing',base,c.word(0xd014))
 swapped=False
 if mode&1:
  before=c.byte(0xd02c)
  for attempt in range(12):
   run({1},2,'swap_press');run(set(),45,'swap_release')
   if c.byte(0xd02c)!=before:swapped=True;break
  assert swapped,('swap_failed',before,c.byte(0xd02c))
  x=c.word(0xd010);key=6 if x>2970 else 7;s=run({key},100,'swapped_traversal')
  c.save_frame(ROOT/f'TEMPfolder/selector-fixed-mode{mode}-active.png')
  from test_32x_sonic import address
  callback=address('CB_Actor');states=[]
  for a in range(0xd940,0xf500,74):
   if (c.word(a)<<16|c.word(a+2))==callback:states.append([hex(a),hex(c.word(a+8+0x24))])
  print('SWAP_TRACE',x,s[:8],s[-8:],c.byte(0xd033),c.word(0xf602),states[:4],[c.word(a)for a in(0xf7c0,0xf7c8,0xf7ca,0xf7cc)],flush=True)
  (ROOT/'TEMPfolder/selector-swap-trace.json').write_text(json.dumps(rows,indent=2))
  if max(abs(v[0]-x)for v in s)<80:
   x=c.word(0xd010);opposite=run({6 if key==7 else 7},100,'swapped_opposite')
   assert max(abs(v[0]-x)for v in opposite)>=60,('swapped_both_directions_stuck',x,opposite[-1])
   base=c.word(0xd014);run({7,8},2,'swapped_jump_press');air=run({7},90,'swapped_jump_right')
   assert min(v[1]for v in air)<base-24,('swapped_no_jump',base,min(v[1]for v in air))
 c.save_frame(ROOT/f'TEMPfolder/selector-fixed-mode{mode}-active.png')
 out=dict(passed=True,sha256=hashlib.sha256(image).hexdigest(),mode=mode,owned=owned,primary_port_only=True,positions_not_edited=True,boss_state_not_edited=True,flash_timer_damage_isolation=True,swap=swapped,rows=rows,NTSC_not_tested=True)
 (ROOT/f'32x/generated/test-selector-traversal-{mode}.json').write_text(json.dumps(out,indent=2));print('PASS',mode,flush=True);os._exit(0)
if __name__=='__main__':main(int(sys.argv[1]))
