import os,subprocess,sys,concurrent.futures
from pathlib import Path
r=Path.cwd();env=dict(os.environ,WORLD_TEST_ROM=str(r/'TEMPfolder/world-release7.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/world-release7.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/world-release7-sh2.lst'))
def run(case):
 region,mode=case;p=subprocess.run([sys.executable,'tools/test_world_objects.py',region,str(mode)],capture_output=True,text=True,env=env);(r/f'TEMPfolder/world7-objects-{region}-{mode}.log').write_text(p.stdout+p.stderr);return case,p.returncode,p.stdout+p.stderr
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for case,code,out in pool.map(run,[(region,mode)for region in('auto','pal')for mode in range(4)]):
  print(case,'PASS'if code==0 else'FAIL',flush=True)
  if code:print(out,flush=True);sys.exit(code)
