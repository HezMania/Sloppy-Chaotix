import subprocess,os,json,sys,hashlib
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env.setdefault('ENGINE_TEST_ROM',str(r/'TEMPfolder/combi-seamless-muted.32x'));env.setdefault('ENGINE_TEST_LISTING',str(r/'TEMPfolder/combi-seamless-muted.lst'))
cases=[(c,t,0,'solo')for t in(0,2,4,6)for c in range(1,7)]+[(c,0,l,'pair')for l in range(7)for c in range(1,8)if c!=(l or 7)]+[(2 if l!=2 else 1,0,l,'swap')for l in range(1,7)]
results=[]
for c,t,l,k in cases:
 x=1440 if(c+l+t//2)%2==0 else 1664
 p=subprocess.run([sys.executable,'tools/test_combi_seamless.py',str(c),str(t),str(l),k,str(x)],env=env,capture_output=True,text=True)
 log=r/f'32x/generated/combi-seamless-{l}-{c}-{k}-{t}-{x}.log';log.write_text(p.stdout+p.stderr)
 f=r/f'32x/generated/test-combi-live-{l}-{c}-{k}-{t}-{x}.json'
 results.append(dict(choice=c,time=t,leader=l,kind=k,entryx=x,passed=p.returncode==0,result=json.loads(f.read_text())if f.exists()else None))
 print('PASS'if not p.returncode else'FAIL',l,c,k,t,x,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True);break
report=dict(rom_sha256=hashlib.sha256(Path(env['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_test_groups=[1,2,3],cases=results,passed=len(results)==len(cases)and all(x['passed']for x in results),performance_not_selected=True)
(r/'32x/generated/combi-seamless-matrix.json').write_text(json.dumps(report,indent=2)+'\n');raise SystemExit(0 if report['passed']else 1)
