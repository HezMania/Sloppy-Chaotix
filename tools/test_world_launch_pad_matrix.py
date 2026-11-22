import os,sys,subprocess,json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1]
cases=[(kind,selection,time)for kind,selection,time in [('solo',s,2)for s in range(5)]+[('pair',s,2)for s in range(5)]+[('swap',s,2)for s in range(5)]+[('missing',0,2),('solo',0,0),('pair',1,4),('swap',2,6)]]
results=[]
for kind,selection,time in cases:
 p=subprocess.run([sys.executable,'tools/test_world_launch_pad.py',kind,str(selection),str(time)],cwd=r,capture_output=True,text=True)
 (r/f'32x/generated/world-launch-{kind}-{selection}-{time}.log').write_text(p.stdout+p.stderr)
 print('PASS'if not p.returncode else'FAIL',kind,selection,time,flush=True);results.append(dict(kind=kind,selection=selection,time=time,passed=p.returncode==0))
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
report=dict(selected_groups=[1,2,3],cases=results,passed=len(results)==len(cases)and all(x['passed']for x in results),rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),performance_not_selected=True)
(r/'32x/generated/world-launch-pad-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
