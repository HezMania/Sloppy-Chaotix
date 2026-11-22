import os,sys,json,subprocess,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];cases=[(i,7)for i in range(3,7)]+[(0,i)for i in range(3,7)]+[(i,3+(i-2)%4)for i in range(3,7)]+[(2,i)for i in range(3,7)]
rows=[]
for leader,choice in cases:
 p=subprocess.run([sys.executable,'tools/test_life_icons.py',str(leader),str(choice)],capture_output=True,text=True)
 (r/f'32x/generated/life-icons-{leader}-{choice}.log').write_text(p.stdout+p.stderr)
 print('PASS' if p.returncode==0 else 'FAIL',leader,choice,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True);raise SystemExit(1)
 rows.append(json.loads((r/f'32x/generated/life-icons-{leader}-{choice}.json').read_text()))
(r/'32x/generated/life-icons-visual-gameplay-matrix.json').write_text(json.dumps(dict(passed=True,cases=rows,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_groups=[1,2,3],performance_not_selected=True),indent=2)+'\n')
