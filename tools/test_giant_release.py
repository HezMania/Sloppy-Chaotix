"""Pinned giant-ring release validation; timing limits remain unchanged."""
import os,sys,json,hashlib,subprocess,concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);sha=hashlib.sha256(rom.read_bytes()).hexdigest()
jobs=[('test_giant_ring.py',k,r)for k in ('functional','pixels')for r in ('auto','pal')]
jobs += [('test_giant_ring.py','busy',r,hex(z),str(m))for r in('auto','pal')for z in (0x200,0x300,0x400,0x500,0x501,0x600)for m in (1,3,5)]
jobs += [('test_32x_bbz_art.py',r)for r in('auto','pal')]
def run(job):
 p=R/'TEMPfolder'/('giant-final-'+ '-'.join(job)+'.log')
 with p.open('w')as f:r=subprocess.run([sys.executable,'tools/test_staged.py',*job],stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if not r.returncode else'FAIL',job,flush=True)
 return dict(job=job,passed=not r.returncode,log=str(p))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:rows=list(p.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==sha
(R/'32x/generated/test-giant-release.json').write_text(json.dumps(dict(rom_sha256=sha,thresholds_unchanged=True,results=rows),indent=2))
assert all(r['passed']for r in rows)
