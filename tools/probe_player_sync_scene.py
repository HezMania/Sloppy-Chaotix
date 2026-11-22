"""Diagnostic only: isolate actor/SAT synchronization from ordinary scenery objects."""
import json,os,sys,traceback
import test_32x_sonic as fixture

original=fixture.verify_motion_sync
def isolated(core,*args):
    keep={0xd4a0,0xd4ea,0xd5c8}
    for slot in range(0xd940,0xf500,74):
        if slot not in keep:
            core.word(slot,0);core.word(slot+2,0)
    return original(core,*args)
fixture.verify_motion_sync=isolated
try:
    report=fixture.scenario('auto')
    print(json.dumps(dict(diagnostic_only=True,ordinary_scene_objects_removed=True,
                         rom=os.environ.get('ENGINE_TEST_ROM'),result=report)),flush=True)
    sys.stdout.flush();os._exit(0)
except BaseException:
    traceback.print_exc();sys.stderr.flush();os._exit(1)
