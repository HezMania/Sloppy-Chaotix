"""Real B/C jump input during Selector entry and its active fight."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import wait_mapped_title,address
from boss_combat_entry import enter
ROOT=Path(__file__).resolve().parents[1]

def main(mode):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);wait_mapped_title(c);c.buttons={3};c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,mode)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned=enter(c,0x800,6);rows=[];actor=address('CB_Actor')
 def tick(keys):
  c.buttons=set(keys);c.buttons2.clear()
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  assert c.byte(0xd005)<6,'Player died'
 def phase():
  for a in range(0xd940,0xf500,74):
   if (c.word(a)<<16|c.word(a+2))==actor and c.word(a+14)==0x110 and c.byte(a+44)==0:return c.byte(a+45)
 for attempt in range(12):
  baseline=c.word(0xd014);state=phase();samples=[];key=0 if attempt%2==0 else 8
  for f in range(120):
   tick({key}if f<2 else set());samples.append(c.word(0xd014))
  row=dict(attempt=attempt,key=key,root_phase=state,baseline=baseline,min_y=min(samples),final_y=samples[-1])
  rows.append(row)
  assert baseline-min(samples)>=24,('Jump cancelled',row)
  assert abs(samples[-1]-baseline)<=6,('Did not land',row)
  if attempt in(0,11):c.save_frame(ROOT/f'TEMPfolder/selector-vertical-{mode}-{attempt}.png')
 report=dict(passed=True,sha256=hashlib.sha256(image).hexdigest(),mode=mode,owned=owned,rows=rows,real_primary_input=True,no_position_or_boss_state_edits=True,damage_isolated_by_flash_timers=True)
 (ROOT/f'TEMPfolder/selector-vertical-{mode}.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)

if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
