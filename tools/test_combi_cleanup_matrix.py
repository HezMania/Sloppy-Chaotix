import subprocess,os,json,sys,hashlib
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env['ENGINE_TEST_ROM']=str(r/'TEMPfolder/combi-jaws-cleanup.32x');env['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/combi-jaws-cleanup.lst')
cases=[]
for leader,choice,kind,x in((0,2,'solo',1440),(1,2,'pair',1664),(2,1,'pair',1440),(3,2,'pair',1664)):
 p=subprocess.run([sys.executable,'tools/test_combi_cleanup.py',str(choice),'0',str(leader),kind,str(x)],env=env,capture_output=True,text=True)
 (r/f'32x/generated/combi-cleanup-{leader}-{choice}-{kind}.log').write_text(p.stdout+p.stderr)
 f=r/f'32x/generated/test-combi-cleanup-{leader}-{choice}-{kind}-0-{x}.json'
 cases.append(dict(leader=leader,choice=choice,kind=kind,passed=p.returncode==0,result=json.loads(f.read_text())if f.exists()else None));print('PASS'if not p.returncode else'FAIL',leader,choice,kind,flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True)
result=dict(rom_sha256=hashlib.sha256(Path(env['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=cases,passed=all(c['passed']for c in cases),performance_not_selected=True)
(r/'32x/generated/combi-cleanup-matrix.json').write_text(json.dumps(result,indent=2)+'\n');assert result['passed']
