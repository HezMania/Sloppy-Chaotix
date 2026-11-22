import os,sys,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();p=r/'TEMPfolder/mm-integrated3-renderfix'
os.environ.update(MM_TEST_ROM=str(p.with_suffix('.32x')),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integrated3.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-backdrop-fixed.lst'))
jobs=[['busy-auto',str(a),str(m),'30','2']for a in(1,5)for m in(1,3)]
def run(args):
 f=r/('TEMPfolder/mm-renderfix-'+ '-'.join(args)+'.log')
 with f.open('w')as log:x=subprocess.run([sys.executable,'tools/test_mm_32x.py',*args],stdout=log,stderr=subprocess.STDOUT)
 print('PASS'if x.returncode==0 else 'FAIL',args,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(run,jobs))
