import os,sys,json,hashlib,subprocess,concurrent.futures,time
from pathlib import Path
R=Path.cwd();rom=R/'TEMPfolder/world-background-finalc.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),WORLD_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
jobs=[('test_world_background_route.py',r,str(m),str(t))for r in ('auto','pal')for m in (0,1,2,3)for t in (0,2,4,6)]
jobs += [('test_world_busy.py',r,str(t),str(m),site)for r in ('auto','pal')for t in (0,2,4,6)for m in (1,3)for site in ('cabinet','roulette','repair')]
jobs += [(script,r)for script in ('test_world_scenery.py','test_world_native_contracts.py','test_world_32x.py','test_world_stream.py','test_world_transitions.py','test_world_hub_presentation.py','test_world_md_queue.py','test_world_art_vram.py','test_world_backtracking.py','test_world_roulette_music.py','test_world_music.py')for r in ('auto','pal')]
def run(job):
 log=R/'TEMPfolder'/('world-background-final-'+ '-'.join(job)+'.log');start=time.time()
 with log.open('w')as out:p=subprocess.run([sys.executable,str(R/'tools'/job[0]),*job[1:]],env=env,stdout=out,stderr=subprocess.STDOUT)
 row=dict(job=job,passed=p.returncode==0,seconds=round(time.time()-start,2),log=str(log));print('PASS'if row['passed']else'FAIL',job,flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
(R/'32x/generated/test-world-background-release.json').write_text(json.dumps(dict(rom=str(rom),rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2));assert all(v['passed']for v in rows)
