"""Exact water row-crossing and dry-color restoration for all character modes."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);digest=hashlib.sha256(rom.read_bytes()).hexdigest()
folder=ROOT/'32x/generated/water-motion-logs';folder.mkdir(exist_ok=True)
jobs=[(r,str(t),str(m),'motion')for r in('auto','pal')for t in(0,2,4,6)for m in range(6)]
def run(job):
 log=folder/('-'.join(job)+'.log')
 with log.open('w')as out:p=subprocess.run([sys.executable,str(ROOT/'tools/test_water_pixels.py'),*job],cwd=ROOT,env=os.environ,stdout=out,stderr=subprocess.STDOUT)
 reports=[json.loads(line[7:])for line in log.read_text().splitlines()if line.startswith('REPORT ')]
 print('PASS'if not p.returncode else'FAIL',job,flush=True)
 return dict(job=job,passed=p.returncode==0,report=reports[-1]if reports else None,log=str(log.relative_to(ROOT)))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
(ROOT/'32x/generated/test-water-motion-release.json').write_text(json.dumps(dict(rom_sha256=digest,cases=rows),indent=2)+'\n')
assert all(x['passed']for x in rows)
print('PASS',len(rows),'reversible water cases',digest,flush=True)
