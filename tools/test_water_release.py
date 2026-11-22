"""Pinned full water release checks; set ENGINE_TEST_ROM/LISTING/SH2_LISTING.

Includes strict player/objects/HUD regressions separately through
 test_mm_release_regressions.py --suite shared. No timing limits are altered.
"""
import os,sys,subprocess,concurrent.futures,json,hashlib,time
from pathlib import Path
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']).resolve();digest=hashlib.sha256(rom.read_bytes()).hexdigest()
env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=os.environ['ENGINE_TEST_LISTING'],ENGINE_TEST_SH2_LISTING=os.environ['ENGINE_TEST_SH2_LISTING'],ENGINE_TEST_EXPLICIT_START='0',WORLD_TEST_ROM=str(rom),ISLAND_TEST_ROM=str(rom),SPRING_TEST_ROM=str(rom))
jobs=[('test_mm_water.py',r,str(t),str(m),str(y),str(f))for r in ('auto','pal')for t in (0,2,4,6)for m in (1,3)for y,f in ((1,0),(96,0),(223,0),(0,0),(96,1),(96,2))]
jobs += [('test_water_pixels.py',r,str(t),str(m))for r in ('auto','pal')for t in (0,2,4,6)for m in range(4)]
jobs += [('test_mm_32x.py',r) for r in ('auto','pal')]
jobs += [('test_mm_water.py','native',r) for r in ('auto','pal')]
jobs += [('test_mm_32x.py','busy-auto',str(a),str(m),'30',str(t))for a in (1,3,4,5)for m in (1,3)for t in (0,2,4,6)]
jobs += [(script,r)for script in ('test_water_effects.py','test_mm_objects.py','test_mm_gradient_full.py','test_spring2.py')for r in ('auto','pal')]
jobs += [('test_water_object_pixels.py',r,str(t))for r in ('auto','pal')for t in (0,2,4,6)]
jobs += [('test_island_slopes.py',r,str(a),str(m))for r in ('auto','pal')for a in range(1,6)for m in (1,3)]
jobs += [('test_world_busy.py','auto',str(t),str(m),site)for t in (0,2,4,6)for m in (1,3)for site in ('cabinet','entrance')]
def run(job):
 log=R/'TEMPfolder'/('water-release-'+ '-'.join(job)+'.log');start=time.time()
 with log.open('w')as out:p=subprocess.run([sys.executable,str(R/'tools'/job[0]),*job[1:]],env=env,stdout=out,stderr=subprocess.STDOUT)
 row=dict(job=job,passed=p.returncode==0,seconds=round(time.time()-start,2),log=str(log));print('PASS'if row['passed']else'FAIL',job,flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
(R/'32x/generated/test-water-release-suite.json').write_text(json.dumps(dict(rom=str(rom),rom_sha256=digest,results=rows),indent=2))
assert all(x['passed']for x in rows)


