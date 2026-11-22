"""Authorized background scroll consistency and strict NTSC busy checks."""
import os,sys,json,subprocess,concurrent.futures,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);sha=hashlib.sha256(rom.read_bytes()).hexdigest();jobs=[]
for s in ('test_bbz_scenery.py','test_ssz_scenery.py','test_mm_scenery.py','test_cttz_scenery.py','test_island_scenery.py','test_world_scenery.py','test_island_stream.py','test_world_stream.py','test_mm_row_stream.py','test_mm_column_stream.py'):jobs.append((s,'auto'))
for a in range(1,6):
 for m in (1,3):
  for t in (0,2,4,6):
   jobs.append(('test_32x_bbz_art.py','perf'+(str(a)if a>1 else'')+'-auto',str(m),str(t)))
   jobs.append(('test_mm_32x.py','busy-auto',str(a),str(m),'30',str(t)))
   jobs.append(('test_cttz_busy.py','auto',str(a),str(m),str(t)))
  jobs.append(('test_ssz_32x.py','placed-live-auto',str(a),str(m)))
  jobs.append(('test_island_busy.py','auto',str(a-1),str(m)))
for t in(0,2,4,6):
 for m in(1,3):
  for site in('cabinet','entrance','roulette','repair'):jobs.append(('test_world_busy.py','auto',str(t),str(m),site))
def run(job):
 log=R/'TEMPfolder'/('background-audit-'+ '-'.join(job)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_staged.py',*job],stdout=f,stderr=subprocess.STDOUT)
 reports=[json.loads(l[7:])for l in log.read_text().splitlines()if l.startswith('REPORT ')];d=reports[-1]if reports else None
 passed=p.returncode==0
 if d and 'gameplay_updates'in d:passed &=d['gameplay_updates']>=598 and d.get('presented_frames',0)>=598 and d['longest_renderer_hold']<=1
 if d and 'native_updates'in d:passed &=d['native_updates']>=598 and d['presented_frames']>=598 and d['max_hold']<=1
 print('PASS'if passed else'FAIL',job,flush=True);return dict(job=job,passed=passed,report=d,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==sha
(R/'32x/generated/test-chaotix-background-scroll-timing.json').write_text(json.dumps(dict(rom_sha256=sha,thresholds_unchanged=True,results=rows),indent=2));assert all(x['passed']for x in rows)
