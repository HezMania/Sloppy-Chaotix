import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
R=Path.cwd();rom=R/'TEMPfolder/world-background-repro.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),WORLD_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
jobs=[(r,str(t),str(m),'repair')for r in ('auto','pal')for t in (0,2,4,6)for m in (1,3)]
def run(job):
 log=R/'TEMPfolder'/('world-background-repair-'+'-'.join(job)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_world_busy.py',*job],env=env,stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if p.returncode==0 else'FAIL',job,flush=True);return dict(job=job,passed=p.returncode==0,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
(R/'32x/generated/test-world-background-repair.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2));assert all(v['passed']for v in rows)
