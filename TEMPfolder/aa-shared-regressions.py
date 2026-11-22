import concurrent.futures,subprocess,sys,json,hashlib,os
from pathlib import Path
root=Path.cwd(); os.environ.update(ENGINE_TEST_ROM=str(root/'TEMPfolder/aa-engine3.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/aa-engine3.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/aa-engine3-sh2.lst'))
jobs=[(n,r) for n in ('test_32x_sonic','test_32x_objects','test_32x_explosions','test_32x_hud','test_spindash_curves','test_bbz_times','test_powerup_timers','test_ssz_stage_loading','test_ssz_scenery') for r in ('auto','pal')]
jobs += [('test_32x_bbz_art',f'perf{n if n>1 else ""}-auto') for n in range(1,6)]+[('test_32x_bbz_art','perf5-pal')]
def run(job):
 n,r=job;p=root/'32x/generated'/f'aa3-shared-{n}-{r}.log'
 with p.open('w') as f:ret=subprocess.run([sys.executable,'tools/test_staged.py',n+'.py',r],stdout=f,stderr=subprocess.STDOUT).returncode
 print('PASS' if not ret else 'FAIL',n,r,flush=True);return dict(test=n,case=r,passed=not ret,log=str(p))
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(run,jobs))
(root/'32x/generated/test-aa-shared-regressions.json').write_text(json.dumps(dict(sha256=hashlib.sha256((root/'TEMPfolder/aa-engine3.32x').read_bytes()).hexdigest(),results=results),indent=2)+'\n')
assert all(x['passed'] for x in results)
