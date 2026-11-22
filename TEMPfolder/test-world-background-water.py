import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
R=Path.cwd();rom=R/'TEMPfolder/world-background-finalc.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
def run(job):
 log=R/'TEMPfolder'/('world-water-regression-'+'-'.join(job)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_mm_water.py',*job],env=env,stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if p.returncode==0 else'FAIL',job,flush=True);return dict(job=job,passed=p.returncode==0,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,[('auto',str(t),str(m),'96','2')for t in (0,2,4,6)for m in(1,3)]))
(R/'32x/generated/test-world-background-water-regressions.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2));assert all(v['passed']for v in rows)
