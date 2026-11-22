import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
root=Path.cwd();rom=root/'TEMPfolder/mm-protected38.32x';expected='1a6371803267364377cd5a0e4a62684759493981e8a98acf941462305c12e2d9';assert hashlib.sha256(rom.read_bytes()).hexdigest()==expected
os.environ.update(MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-protected38-sh2.lst'))
cases=[(s,r)for s in('test_mm_spawn_lifetime','test_mm_persistence','test_mm_objects','test_mm_allocation','test_mm_real_trips','test_mm_unload_bounds','test_mm_executor_equivalence')for r in('auto','pal')]+[('test_mm_oscillator_dependency',None),('test_mm_oscillator_policy',None)]
def run(c):
 s,r=c;p=root/f'TEMPfolder/mm38-{s}-{r or "all"}.log'
 with p.open('w')as f:q=subprocess.run([sys.executable,'tools/'+s+'.py']+([r]if r else[]),stdout=f,stderr=subprocess.STDOUT)
 return dict(test=s,region=r,exit_code=q.returncode,log=str(p))
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for row in ex.map(run,cases):results.append(row);print(row,flush=True)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==expected
report=dict(rom_path=str(rom),rom_sha256=expected,results=results,all_pass=all(r['exit_code']==0 for r in results));(root/'32x/generated/test-mm-functional-attestation38.json').write_text(json.dumps(report,indent=2)+'\n');print('ALL_PASS',report['all_pass'],flush=True)
