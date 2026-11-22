import sys,os,json,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/water-final-repro.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
jobs=[(region,str(time),str(mode),'96','2')for region in ('auto','pal')for time in (0,2,4,6)for mode in (1,3)]
def run(job):
 log=r/'TEMPfolder'/('water-final-moving-'+'-'.join(job)+'.log')
 with log.open('w')as out:p=subprocess.run([sys.executable,'tools/test_mm_water.py',*job],env=env,stdout=out,stderr=subprocess.STDOUT)
 print('PASS'if p.returncode==0 else'FAIL',job,flush=True);return dict(job=job,passed=p.returncode==0,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
(r/'32x/generated/test-water-final-moving.json').write_text(json.dumps(rows,indent=2));assert all(v['passed']for v in rows)
