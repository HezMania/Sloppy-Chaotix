import subprocess,sys,os,json,concurrent.futures
from pathlib import Path
root=Path.cwd();env=os.environ.copy();stem='mm-ringcache11';env.update(MM_TEST_ROM=str(root/f'TEMPfolder/{stem}.32x'),ENGINE_TEST_LISTING=str(root/f'TEMPfolder/{stem}.lst'),ENGINE_TEST_SH2_LISTING=str(root/f'TEMPfolder/{stem}-sh2.lst'))
jobs=[(a,m,t) for a in range(1,6) for m in (1,3) for t in (0,2,4,6)]
def run(j):
 a,m,t=j;p=subprocess.run([sys.executable,'tools/test_mm_32x.py','busy-auto',str(a),str(m),'30',str(t)],env=env,capture_output=True,text=True)
 path=root/f'TEMPfolder/{stem}-busy-{a}-{m}-{t}.log';path.write_text(p.stdout+p.stderr)
 if p.returncode==0:
  r=json.loads(next(x[7:] for x in p.stdout.splitlines() if x.startswith('REPORT ')));msg=f"{r['gameplay_updates']}/{r['longest_renderer_hold']}"
 else:msg='FAIL'
 print(j,msg,flush=True);return dict(act=a,mode=m,time=t,passed=p.returncode==0,log=str(path))
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p:r=list(p.map(run,jobs))
(root/f'TEMPfolder/{stem}-matrix.json').write_text(json.dumps(r,indent=2))
