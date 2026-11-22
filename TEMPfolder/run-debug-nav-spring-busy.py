import concurrent.futures,json,os,subprocess,sys
from pathlib import Path
root=Path.cwd();os.environ.update(ENGINE_TEST_ROM=str(root/'TEMPfolder/debug-nav3.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/debug-nav3.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/debug-nav3-sh2.lst'))
jobs=[('auto',z,m,s)for z in range(8)for m in(1,3)for s in('resident','launch')]+[('auto',0,m,'launch','1')for m in(1,3)]
def run(j):
 p=root/('TEMPfolder/debug-nav-spring-busy-'+'-'.join(map(str,j))+'.log')
 env=os.environ.copy();env['SPRING_TEST_FACING']=str(j[4]if len(j)>4 else 0)
 with p.open('w')as f:r=subprocess.run([sys.executable,'tools/test_spring2_busy.py',*map(str,j[:4])],env=env,stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if r.returncode==0 else'FAIL',j,flush=True);return dict(case=j,passed=r.returncode==0,log=str(p.relative_to(root)))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:r=list(pool.map(run,jobs))
(root/'32x/generated/test-debug-nav-spring-busy-matrix.json').write_text(json.dumps(dict(cases=r),indent=2)+'\n');assert all(v['passed']for v in r)

