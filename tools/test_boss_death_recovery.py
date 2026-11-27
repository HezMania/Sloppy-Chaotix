"""Actual boss contact death: solo retry and surviving-partner promotion."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]
def main(mode):
 encounter=int(os.environ.get('BOSS_DEATH_ENCOUNTER','4'))
 assert encounter in (2,4)
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:raw
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,mode);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0)
 for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 c.byte(0xffcd,0);c.word(0xff00,0);request_stage(c,{2:0x204,4:0x404}[encounter],encounter=encounter)
 live=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if live==120:break
 assert live==120
 callback=address('CB_Actor')
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def roots():return[a for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.byte(a+8+0x24)==0]
 before=roots();gfx=c.word(0xd00a);lives=c.byte(0xfe12)
 death=False;promoted=False;contact=0
 for frame in range(2400):
  c.word(0xd4d4,123)
  if death:c.word(0xd034,127)
  if not death:
   targets=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.byte(a+8+0x24)==2]
   if targets:
    a=targets[0];contact+=1;c.word(0xfe20,0);c.byte(0xfe2d,0);c.word(0xd034,0)
    c.word(0xd010,c.word(a+8));c.word(0xd014,c.word(a+12)-4)
    c.byte(0xd020,0);c.byte(0xd02a,0);c.word(0xd018,0);c.word(0xd01a,0)
  c.run(1)
  death=death or c.byte(0xd005)>=6 or c.byte(0xfe12)<lives or bool(mode&1 and c.byte(0xd4a5)>=6)
  if mode&1 and not ptr(0xd4a0):promoted=True;death=True;break
  if not mode&1 and death and c.byte(0xd005)==2 and c.byte(0xf600)==12:break
 assert death and contact>0,('No actual contact death',mode,contact,c.byte(0xd005))
 for _ in range(120):c.word(0xd034,127);c.run(1)
 report=dict(rom_sha256=hashlib.sha256(raw).hexdigest(),mode=mode,encounter=encounter,contact_frames=contact,death_observed=death,
  partner_promoted=promoted,one_live_boss=len(roots())==1,boss_encounter=c.byte(0xff8d),
  primary_routine=c.byte(0xd005),old_and_new_graphics=[gfx,c.word(0xd00a)],
  follower_present=bool(ptr(0xd4a0)),native_controls=[c.byte(0xd033),c.byte(0xd4d3)],
  scope='Guided unprotected contact with actual boss; boss health and phases untouched; no timing conclusion.')
 suffix='' if encounter==4 else f'-encounter-{encounter}'
 (ROOT/f'32x/generated/test-boss-death-recovery-{mode}{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report),flush=True)
 assert report['one_live_boss'] and report['boss_encounter']==encounter and report['primary_routine']==2,report
 if mode&1:assert promoted and not report['follower_present'] and report['native_controls']==[0,0],report
if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
