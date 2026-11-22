import subprocess,os,json
from pathlib import Path
root=Path.cwd();env=os.environ.copy();env['ENGINE_TEST_ROM']=str(root/'TEMPfolder/combi-replace.32x');env['ENGINE_TEST_LISTING']=str(root/'TEMPfolder/combi-replace.lst')
cases=[(c,t,0,'solo')for t in (0,2,4,6)for c in range(1,7)]+[(c,0,l,'pair')for l in range(7)for c in range(1,8)if c!=(l or 7)]+[(2 if l!=2 else 1,0,l,'swap')for l in range(1,7)]
results=[]
for c,t,l,k in cases:
 p=subprocess.run(['python','tools/test_combi_replacement.py',str(c),str(t),str(l),k],env=env,capture_output=True,text=True)
 results.append(dict(choice=c,time=t,leader=l,kind=k,passed=p.returncode==0))
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
 print('PASS',l,c,k,t,flush=True)
(root/'32x/generated/combi-replacement-matrix.json').write_text(json.dumps(results,indent=2))
raise SystemExit(0 if len(results)==len(cases)and all(r['passed']for r in results)else 1)
