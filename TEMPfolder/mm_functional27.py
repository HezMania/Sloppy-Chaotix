import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
root=Path.cwd();rom=root/'TEMPfolder/mm-lifetime27.32x';expected='d12cd74862d28379848a742076255dedad7bdd19ccfe5153df64225b5fdbc179';assert hashlib.sha256(rom.read_bytes()).hexdigest()==expected
os.environ.update(MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-lifetime27.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-lifetime27-sh2.lst'))
cases=[(s,r)for s in('test_mm_spawn_lifetime','test_mm_persistence','test_mm_objects','test_mm_allocation','test_mm_real_trips','test_mm_unload_bounds')for r in('auto','pal')]
def run(c):
 s,r=c;p=root/f'TEMPfolder/mm27-{s}-{r}.log'
 with p.open('w')as f:q=subprocess.run([sys.executable,'tools/'+s+'.py',r],stdout=f,stderr=subprocess.STDOUT)
 return dict(test=s,region=r,exit_code=q.returncode,log=str(p))
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for row in ex.map(run,cases):results.append(row);print(row,flush=True)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==expected
report=dict(rom_path=str(rom),rom_sha256=expected,results=results,all_pass=all(r['exit_code']==0 for r in results));(root/'32x/generated/test-mm-functional-attestation27.json').write_text(json.dumps(report,indent=2)+'\n');print('ALL_PASS',report['all_pass'],flush=True)
