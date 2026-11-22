import os,sys,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();p=r/'TEMPfolder/mm-first'
os.environ.update(MM_TEST_ROM=str(p.with_suffix('.32x')),ENGINE_TEST_LISTING=str(p.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-first-sh2.lst'))
jobs=[['pal'],['effects-auto','0'],['effects-auto','2']]+[['busy-auto',str(a),str(m),'30','2']for a in range(1,6)for m in(1,3)]+[[k+'-auto',str(m)]for k in('children','blast')for m in(1,3)]
def run(args):
 f=r/('TEMPfolder/mm-first-'+ '-'.join(args)+'.log')
 with f.open('w')as log:x=subprocess.run([sys.executable,'tools/test_mm_32x.py',*args],stdout=log,stderr=subprocess.STDOUT)
 print('PASS'if x.returncode==0 else 'FAIL',args,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(run,jobs))
