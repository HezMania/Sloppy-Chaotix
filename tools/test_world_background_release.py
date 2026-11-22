"""Pinned World background/music regressions, including strict NTSC/PAL busy cases.
Set ENGINE_TEST_ROM, ENGINE_TEST_LISTING and ENGINE_TEST_SH2_LISTING.
Run test_mm_release_regressions.py --suite shared for shared renderer checks.
"""
import os,sys,json,hashlib,subprocess,concurrent.futures,time
from pathlib import Path
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']).resolve();env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),WORLD_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=os.environ['ENGINE_TEST_LISTING'],ENGINE_TEST_SH2_LISTING=os.environ['ENGINE_TEST_SH2_LISTING'])
jobs=[('test_world_background_route.py',r,str(m),str(t))for r in ('auto','pal')for m in (0,1,2,3)for t in (0,2,4,6)]
jobs += [('test_world_busy.py',r,str(t),str(m),site)for r in ('auto','pal')for t in (0,2,4,6)for m in (1,3)for site in ('cabinet','roulette','repair')]
jobs += [(script,r)for script in ('test_world_scenery.py','test_world_native_contracts.py','test_world_32x.py','test_world_stream.py','test_world_transitions.py','test_world_hub_presentation.py','test_world_md_queue.py','test_world_art_vram.py','test_world_backtracking.py','test_world_roulette_music.py','test_world_music.py')for r in ('auto','pal')]
def run(job):
 log=R/'TEMPfolder'/('world-background-final-'+ '-'.join(job)+'.log');start=time.time()
 with log.open('w')as out:p=subprocess.run([sys.executable,str(R/'tools'/job[0]),*job[1:]],env=env,stdout=out,stderr=subprocess.STDOUT)
 row=dict(job=job,passed=p.returncode==0,seconds=round(time.time()-start,2),log=str(log));print('PASS'if row['passed']else'FAIL',job,flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
(R/'32x/generated/test-world-background-release.json').write_text(json.dumps(dict(rom=str(rom),rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2));assert all(v['passed']for v in rows)
