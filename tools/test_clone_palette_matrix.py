"""Run only selected placeholder visual checks, without performance/gameplay suites."""
import subprocess,sys,os,json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];profiles=json.loads((r/'32x/generated/clone-palettes.json').read_text())['profiles']
cases=[(p['leader'],p['choice'],t,False)for p in profiles for t in(0,2,4,6)]+[(l,0,2,True)for l in range(3,7)]
results=[]
sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
previous=r/'32x/generated/clone-palette-visual-matrix.json'
old=json.loads(previous.read_text())if previous.exists()else{}
passed={(c['leader'],c['choice'],c['time'],c['legacy'])for c in old.get('cases',[])if c['passed']}if old.get('rom_sha256')==sha else set()
for l,c,t,legacy in cases:
 if(l,c,t,legacy)in passed:
  results.append(dict(leader=l,choice=c,time=t,legacy=legacy,passed=True));continue
 args=[sys.executable,'tools/test_clone_palette_visual.py',str(l),str(c),str(t)]+(['legacy']if legacy else [])
 p=subprocess.run(args,capture_output=True,text=True,cwd=r)
 (r/f'32x/generated/clone-visual-{l}-{c}-{t}-{int(legacy)}.log').write_text(p.stdout+p.stderr)
 print('PASS'if not p.returncode else'FAIL',l,c,t,legacy,flush=True)
 results.append(dict(leader=l,choice=c,time=t,legacy=legacy,passed=p.returncode==0))
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
report=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_groups=[1,2],cases=results,passed=len(results)==len(cases)and all(x['passed']for x in results),gameplay_not_selected=True,performance_not_selected=True)
(r/'32x/generated/clone-palette-visual-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
