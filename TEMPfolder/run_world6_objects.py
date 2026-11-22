import os,subprocess,sys,json
from pathlib import Path
r=Path.cwd();env=dict(os.environ,WORLD_TEST_ROM=str(r/'TEMPfolder/world-release6.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/world-release6.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/world-release6-sh2.lst'))
for region in('auto','pal'):
 for mode in range(4):
  p=subprocess.run([sys.executable,'tools/test_world_objects.py',region,str(mode)],capture_output=True,text=True,env=env);print(region,mode,'PASS'if p.returncode==0 else'FAIL',flush=True)
  (r/f'TEMPfolder/world6-objects-{region}-{mode}.log').write_text(p.stdout+p.stderr)
  if p.returncode:print(p.stdout+p.stderr,flush=True);sys.exit(p.returncode)
