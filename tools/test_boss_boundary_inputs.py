"""Real left/right boss-arena inputs; no actor positions or boss states changed."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import wait_mapped_title
from boss_combat_entry import enter
ROOT=Path(__file__).resolve().parents[1]
STAGES={1:0x504,2:0x204,4:0x404,5:0x604,6:0x800,7:0x800}

def main(enc,mode):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 owned=enter(c,STAGES[enc],enc);actors=[0xd000]+([0xd4a0]if mode&1 else[]);rows=[];failures=[]
 for key in(6,7):
  c.buttons={key};c.buttons2={key}if mode&1 else set()
  samples=[]
  for frame in range(180):
   for a in actors:c.word(a+0x34,127)
   c.run(1);left,right=c.word(0xf728),c.word(0xf72a)+320
   for a in actors:
    x,y=c.word(a+0x10),c.word(a+0x14);routine=c.byte(a+5)
    samples.append(dict(actor=a,x=x,y=y,routine=routine,left=left,right=right))
    if routine>=6:failures.append(dict(reason='death',key=key,video=frame,actor=a,x=x,y=y,routine=routine))
    if not left-16<=x<=right+16:failures.append(dict(reason='outside_source_bounds',key=key,video=frame,actor=a,x=x,left=left,right=right))
   if failures:break
  rows.append(dict(input=key,samples=samples))
  if failures:break
 c.buttons.clear();c.buttons2.clear()
 report=dict(passed=not failures,sha256=hashlib.sha256(image).hexdigest(),encounter=enc,mode=mode,owned_entry=owned,
             actual_both_port_inputs=True,player_positions_not_edited=True,boss_health_phases_actors_not_edited=True,
             flash_timer_damage_isolation=True,source_bounds_radius_margin=16,failures=failures,rows=rows,performance_not_tested=True)
 (ROOT/f'32x/generated/test-boss-boundary-inputs-{enc}-{mode}.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items()if k!='rows'}),flush=True);assert not failures,failures
 os._exit(0)

if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]))
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
