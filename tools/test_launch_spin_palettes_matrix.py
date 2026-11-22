import os,sys,json,subprocess,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1]
cases=[(k,c,s,2)for k in('swap','follower')for c in range(3,7)for s in range(5)]
cases += [(k,c,(c-3)%5,2)for k in('solo','leader','tails','knuckles','recovery')for c in range(3,7)]
cases += [('swap',3,0,0),('follower',4,1,4),('swap',5,2,6),('follower',6,3,6)]
results=[]
sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
file=r/'32x/generated/launch-spin-palettes-matrix.json';old=json.loads(file.read_text())if file.exists()else{}
completed={(c['kind'],c['clone'],c['selection'],c['time']):c for c in old.get('cases',[])if c['passed']}if old.get('rom_sha256')==sha else{}

from concurrent.futures import ThreadPoolExecutor

def run(case):
 kind,clone,selection,time=case
 if case in completed:return completed[case]
 p=subprocess.run([sys.executable,'tools/test_launch_spin_palettes.py',kind,str(selection),str(time),str(clone)],cwd=r,capture_output=True,text=True)
 file=r/f'32x/generated/launch-spin-{kind}-{clone}-{selection}-{time}.json'
 (r/f'32x/generated/launch-spin-{kind}-{clone}-{selection}-{time}.log').write_text(p.stdout+p.stderr)
 result=json.loads(file.read_text())if file.exists()else None
 if result and result.get('rom_sha256')!=sha:result=None
 print('PASS'if not p.returncode else'FAIL',kind,clone,selection,time,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True)
 return dict(kind=kind,clone=clone,selection=selection,time=time,passed=p.returncode==0,result=result)

# Independent functional consoles; this runner performs no timing benchmarks.
with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(run,cases))
report=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_groups=[1,2,3],cases=results,passed=len(results)==len(cases)and all(c['passed']for c in results),performance_not_selected=True)
(r/'32x/generated/launch-spin-palettes-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
