import os,subprocess,sys,json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1]
cases=[(a,p,'left',2)for a in('idle','left','right','fast','cancel')for p in(0,1)]+[('idle',p,d,t)for p,d,t in((0,'right',0),(0,'above',4),(0,'below',6),(0,'diagonal',2),(1,'partner-left',0),(1,'partner-right',2),(1,'partner-above',4),(1,'partner-below',6),(1,'partner-diagonal',2))]
results=[]
for action,partner,direction,time in cases:
 p=subprocess.run([sys.executable,'tools/test_roulette_entry_bumper.py',action,str(partner),direction,str(time)],cwd=r,capture_output=True,text=True)
 (r/f'32x/generated/roulette-entry-{action}-{partner}-{direction}-{time}.log').write_text(p.stdout+p.stderr)
 print('PASS'if not p.returncode else'FAIL',action,partner,direction,time,flush=True)
 results.append(dict(action=action,partner=partner,direction=direction,time=time,passed=p.returncode==0))
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
report=dict(selected_groups=[1,2,3],cases=results,passed=len(results)==len(cases)and all(x['passed']for x in results),rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),performance_not_selected=True)
(r/'32x/generated/roulette-entry-bumper-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
