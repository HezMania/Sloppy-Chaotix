"""Run Knuckles-specific checks against a pinned, immutable cartridge."""
import concurrent.futures,hashlib,json,os,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
os.environ['WORLD_TEST_ROM']=os.environ['ENGINE_TEST_ROM'];os.environ['ISLAND_TEST_ROM']=os.environ['ENGINE_TEST_ROM']
stages=[0,0x100,*[z*256+a for z in range(2,7)for a in range(5)],0x700,0x800]
jobs=[('test_knuckles.py',kind,r)for r in('auto','pal')for kind in('menu','cold','pixels','mechanics','banks','busy')]
jobs+=[('test_knuckles.py','timing','auto',hex(stage))for stage in stages]
jobs+=[('test_knuckles.py','timing','pal','0x700')]
jobs+=[('test_water_pixels.py',r,str(t),os.environ.get('KNUCKLES_TEST_MODE','4'))for r in('auto','pal')for t in(0,2,4,6)]
jobs += [('test_knuckles.py','tails',r)for r in('auto','pal')if os.environ.get('KNUCKLES_TEST_MODE')=='5']
jobs += [('test_world_busy.py','auto',str(t),'5',site)for t in(0,2,4,6)for site in('cabinet','entrance','roulette','repair')if os.environ.get('KNUCKLES_TEST_MODE')=='5']
jobs += [('test_island_slopes.py','auto',str(a),'5')for a in range(1,6)if os.environ.get('KNUCKLES_TEST_MODE')=='5']
rom=Path(os.environ['ENGINE_TEST_ROM']);digest=hashlib.sha256(rom.read_bytes()).hexdigest();folder=OUT/('knuckles-pair-release-mode'+os.environ.get('KNUCKLES_TEST_MODE','4')+'-logs');folder.mkdir(exist_ok=True)
def run(job):
 start=time.time();log=folder/('-'.join(job)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,str(ROOT/'tools'/job[0]),*job[1:]],cwd=ROOT,env=os.environ,stdout=f,stderr=subprocess.STDOUT)
 report=[line[7:]for line in log.read_text().splitlines()if line.startswith('REPORT ')]
 result=json.loads(report[-1])if report else None
 print('PASS'if not p.returncode else'FAIL',job,flush=True)
 return dict(test=job,passed=p.returncode==0,result=result,log=str(log.relative_to(ROOT)),seconds=round(time.time()-start,2))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
(OUT/('test-knuckles-pair-release-mode'+os.environ.get('KNUCKLES_TEST_MODE','4')+'.json')).write_text(json.dumps(dict(rom=str(rom),rom_sha256=digest,thresholds=dict(video_frames=600,minimum_updates=598,minimum_presented=598,maximum_renderer_hold=1),cases=rows),indent=2)+'\n')
assert all(row['passed']for row in rows),'See Knuckles release logs'
print('PASS',len(rows),'Knuckles release checks',digest)
