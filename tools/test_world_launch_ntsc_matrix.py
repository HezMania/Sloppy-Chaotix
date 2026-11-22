import os,sys,json,subprocess,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];cases=[]
for kind in('solo','pair','swap'):
 for time in(0,2,4,6):cases.append((kind,time,['regressions']if time==2 else[]))
for time in(0,2,4,6):cases.append(('pair',time,['busy']))
results=[]
sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
file=r/'32x/generated/world-launch-ntsc-matrix.json'
previous=json.loads(file.read_text())if file.exists()else{}
completed={(c['kind'],c['time'],tuple(c['extra'])):c for c in previous.get('cases',[])if c['passed']}if previous.get('rom_sha256')==sha else{}

for kind,time,extra in cases:
 if(kind,time,tuple(extra))in completed:
  results.append(completed[kind,time,tuple(extra)]);continue
 p=subprocess.run([sys.executable,'tools/test_world_launch_ntsc.py',kind,'0',str(time),*extra],capture_output=True,text=True,cwd=r)
 suffix='-busy'if 'busy'in extra else''
 (r/f'32x/generated/world-launch-ntsc-{kind}-{time}{suffix}.log').write_text(p.stdout+p.stderr)
 file=r/f'32x/generated/world-launch-ntsc-{kind}-{time}{suffix}.json'
 results.append(dict(kind=kind,time=time,extra=extra,passed=p.returncode==0,report=json.loads(file.read_text())if file.exists()else None))
 print('PASS'if not p.returncode else'FAIL',kind,time,extra,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
report=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),minimum_updates_per_600=598,minimum_presentations_per_600=598,maximum_hold=1,cases=results,passed=len(results)==len(cases)and all(c['passed']for c in results))
(r/'32x/generated/world-launch-ntsc-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
