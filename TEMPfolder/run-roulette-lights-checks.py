import os,sys,json,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env.update(WORLD_TEST_ROM=str(r/'TEMPfolder/world-roulette-lights.32x'),ENGINE_TEST_ROM=str(r/'TEMPfolder/world-roulette-lights.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/world-roulette-lights.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/world-roulette-lights-sh2.lst'))
jobs=[('test_world_busy.py','auto',str(time),'1',site)for time in(0,2,4,6)for site in('cabinet','roulette')]
jobs += [('test_world_busy.py','auto','6','3','roulette'),('test_world_hub_presentation.py','auto'),('test_world_backtracking.py','auto','1'),('test_32x_hud.py','auto'),('test_world_objects.py','auto','3','2'),('test_world_palette_program.py',)]
def run(job):
 log=r/'TEMPfolder'/('roulette-lights-'+ '-'.join(job)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,str(r/'tools'/job[0]),*job[1:]],env=env,stdout=f,stderr=subprocess.STDOUT)
 row=dict(job=job,passed=p.returncode==0,log=str(log));print(('PASS 'if row['passed']else'FAIL ')+str(job),flush=True)
 if not row['passed']:print(log.read_text()[-3000:],flush=True)
 return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
(r/'32x/generated/world-roulette-lights-checks.json').write_text(json.dumps(rows,indent=2)+'\n');sys.exit(0 if all(x['passed']for x in rows)else 1)
