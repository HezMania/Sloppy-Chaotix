import os,sys,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();env=dict(os.environ,WORLD_TEST_ROM=str(r/'TEMPfolder/world-release7.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/world-release7.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/world-release7-sh2.lst'))
cases=[]
for region in('auto','pal'):
 for mode in range(4):cases.append(('objects',region,mode));cases.append(('backtracking',region,mode))
 for kind in('native_contracts','protected_ring_candidates'):cases.append((kind,region))
for region in('auto','pal'):
 for time in(0,2,4,6):
  for mode in(1,3):
   for site in('cabinet','roulette'):cases.append(('busy',region,time,mode,site))
def run(case):
 cmd=[sys.executable,'tools/test_world_'+case[0]+'.py',*[str(v)for v in case[1:]]];p=subprocess.run(cmd,capture_output=True,text=True,env=env);name='-'.join(map(str,case));(r/f'TEMPfolder/world7-{name}.log').write_text(p.stdout+p.stderr);return name,p.returncode,p.stdout+p.stderr
failures=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for name,code,out in pool.map(run,cases):
  print(name,'PASS'if code==0 else'FAIL',flush=True)
  if code:failures.append(name);print(out,flush=True)
print('COMPLETE',len(cases),'FAILURES',failures,flush=True);sys.exit(bool(failures))
