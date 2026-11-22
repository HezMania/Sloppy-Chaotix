"""Strengthen BBZ's unchanged source-pixel phase test beyond idle grace.

Only the repeat count changes; no state saving/loading, object removal,
classification changes, timing-threshold changes or clock options are used.
"""
import inspect,json,os,sys,traceback
from pathlib import Path
import test_32x_sonic as fixture
R=Path(__file__).resolve().parents[1];original=fixture.verify_motion_sync
source=inspect.getsource(original);assert source.count('for _ in range(24):')==1
source=source.replace('def verify_motion_sync(','def verify_motion_sync_long(',1).replace('for _ in range(24):','for _ in range(1200):',1).replace('frames=24,','frames=1200,',1)
namespace=dict(fixture.__dict__);exec(compile(source,'<unchanged-phase-test-1200-repeats>','exec'),namespace)
def selected(core,*args):return(namespace['verify_motion_sync_long']if core.word(0xfe10)==0x200 else original)(core,*args)
fixture.verify_motion_sync=selected
try:
 result=fixture.scenario('auto');report=dict(rom=os.environ['ENGINE_TEST_ROM'],BBZ_motion_video_frames=1200,unchanged_classification_and_assertions=True,no_state_saves_or_loads=True,all_scene_objects_retained=True,passed=True,result=result)
 (R/'TEMPfolder/test-bbz-long-motion.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True);sys.stdout.flush();os._exit(0)
except BaseException:
 report=dict(rom=os.environ['ENGINE_TEST_ROM'],passed=False,error=traceback.format_exc());(R/'TEMPfolder/test-bbz-long-motion.json').write_text(json.dumps(report,indent=2));traceback.print_exc();sys.stderr.flush();os._exit(1)
