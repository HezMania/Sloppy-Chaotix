"""Native experimental frame ownership smoke test; not NTSC-speed evidence.

Reads native counters without save/load after activation. The independent
physical-FS observer remains the strict synchronization/performance authority.
"""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]
STAGES={1:0x504,2:0x204,3:0x304,4:0x404,5:0x604,6:0x800,7:0x800}

def main(encounter=3,frames=240):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
 if os.environ.get('BOSS_PIPELINE_HV')=='1':
  from probe_boss_pipeline_native_hv import patch
  image=patch(image)
 if os.environ.get('BOSS_PIPELINE_COMMAND_HV'):
  assert os.environ.get('BOSS_PIPELINE_HV')!='1'
  from probe_boss_pipeline_command_hv import patch
  image=patch(image,int(os.environ['BOSS_PIPELINE_COMMAND_HV'],16))
 if os.environ.get('BOSS_PIPELINE_CAPTURE_HV')=='1':
  assert not os.environ.get('BOSS_PIPELINE_COMMAND_HV') and os.environ.get('BOSS_PIPELINE_HV')!='1'
  from probe_boss_pipeline_capture_hv import patch
  image=patch(image)
 if os.environ.get('BOSS_PIPELINE_PHASE'):
  assert not os.environ.get('BOSS_PIPELINE_CAPTURE_HV') and not os.environ.get('BOSS_PIPELINE_COMMAND_HV') and os.environ.get('BOSS_PIPELINE_HV')!='1'
  from probe_boss_pipeline_phase_hv import patch
  image=patch(image,os.environ['BOSS_PIPELINE_PHASE'])
 em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 request_stage(c,STAGES[encounter],encounter=encounter)
 settled=0
 for _ in range(1800):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
  if settled==120:break
 assert settled==120,'Live encounter entry'
 def long(a):return c.word(a)<<16|c.word(a+2)
 c.word(0x7bd0,1 if os.environ.get("BOSS_PIPELINE_DELTA")=="1" else 0)
 c.word(0x7b80,2)
 observations=[];main_enabled=False
 for frame in range(frames):
  if os.environ.get('BOSS_MAIN_CAPTURE')=='1' and not main_enabled and c.word(0x7b82)==2 and long(0x7bb4)>=5:
   c.byte(0x7d79,1);main_enabled=True
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  row=dict(frame=frame,native_hv=[c.word(0x7ff0+i*2)for i in range(8)] if os.environ.get("BOSS_PIPELINE_HV")=="1" or os.environ.get("BOSS_PIPELINE_COMMAND_HV") or os.environ.get("BOSS_PIPELINE_CAPTURE_HV")=="1" or os.environ.get("BOSS_PIPELINE_PHASE") else None,hblank_line=c.byte(0xf625),water=c.byte(0xf64c),deferred=c.byte(0xf64f),native_frame=c.word(0xfe04),legacy_published=c.word(0xf59e),mode=c.word(0x7b82),epoch=c.word(0x7b84),fault=c.word(0x7bac),configured=c.word(0x7bae),captured=long(0x7bb0),armed=long(0x7bb8),presented=long(0x7bb4),stalls=long(0x7bbc),captured_ticket=c.word(0x7b98),armed_ticket=c.word(0x7ba0),presented_ticket=c.word(0x7ba4),pending_command=c.word(0x7bce),slot_states=[c.word(0x3c00),c.word(0x4e00)],slot_counts=[c.word(a+0x20) for a in (0x3c00,0x4e00)],slot_previous_counts=[c.word(a+0x22) for a in (0x3c00,0x4e00)],slot_dirty_pairs=[sum(bool(c.byte(a+0x28+i//8)&(1<<(i&7))) for i in range((c.word(a+0x20)+1)//2)) for a in (0x3c00,0x4e00)])
  observations.append(row)
  assert not row['fault'],row
  assert row['presented']<=row['armed']<=row['captured'],row
  assert row['captured']-row['presented']<=2,row
 last=observations[-1]
 assert last['mode']==2 and last['configured']==1,last
 assert last['presented']>=10,('No continuous presentation progress',last)
 exits=None
 if os.environ.get('BOSS_PIPELINE_EXIT')=='1':
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(30)
  assert c.word(0xf63a)==1,('Pause barrier did not finish',c.word(0x7bac),c.word(0x7bce))
  assert c.word(0x7b82)==0 and long(0x7b92)==0,'Paused with armed pipeline ownership'
  c.buttons.add(1);c.run(2);c.buttons.clear();c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xff8d)==0 and c.word(0xfe10)==0x800,'Hub drain exit'
  exits=dict(pause_drained=True,hub_exit=True)
  if main_enabled:
   c.word(0xf5ac,2);request_stage(c,STAGES[encounter],encounter=encounter)
   for _ in range(1200):
    c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    if c.byte(0xff8d)==encounter and c.word(0x7b82)==2 and long(0x7bb4)>=10:break
   else:raise AssertionError('Fresh scene failed after main-owned exit')
   assert c.byte(0x7d79)==0 and c.byte(0x7d78)==0 and c.word(0x7d30)==0,'Fresh scene retained diagnostic credit ownership'
   exits['fresh_scene_revokes_main_credit_optin']=True
 report=dict(passed=True,exits=exits,main_capture=main_enabled,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,frames=frames,last=last,observations=observations,performance_not_established=True,physical_FS_MD_pixel_equivalence_not_established=True)
 out=ROOT/f'TEMPfolder/test-native-pipeline-{encounter}.json';out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='observations'}),flush=True)
if __name__=='__main__':
 try:main(*(int(x)for x in sys.argv[1:]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
