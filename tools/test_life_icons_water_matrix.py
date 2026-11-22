import os,sys,subprocess,json,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];rows=[]
cases=[(i,2,t,False)for i in range(3,7)for t in(0,6)]+[(i,0,2,True)for i in range(3,7)]
for l,c,t,legacy in cases:
 p=subprocess.run([sys.executable,'tools/test_clone_palette_visual.py',str(l),str(c),str(t)]+(['legacy']if legacy else[]),capture_output=True,text=True)
 (r/f'32x/generated/life-water-{l}-{c}-{t}-{int(legacy)}.log').write_text(p.stdout+p.stderr)
 print('PASS' if p.returncode==0 else 'FAIL',l,c,t,legacy,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True);raise SystemExit(1)
 rows.append(dict(leader=l,choice=c,time=t,legacy=legacy,passed=True))
(r/'32x/generated/life-icons-water-visual-matrix.json').write_text(json.dumps(dict(passed=True,cases=rows,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),performance_not_selected=True),indent=2)+'\n')
