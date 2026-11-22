import os,sys,subprocess,concurrent.futures
from pathlib import Path
root=Path.cwd();os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/mm-queue14.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-queue14.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-queue14-sh2.lst'));os.environ.pop('MM_GROUNDED_TRACE',None)
cases=[(a,m,t,'auto')for a in(3,4,5)for m in(1,3)for t in(0,2,4,6)]+[(a,m,2,'pal')for a in(3,4,5)for m in(1,3)]
def run(c):
 a,m,t,r=c;p=root/f'TEMPfolder/mm-grounded-corrected-{r}-{a}-{m}-{t}.log'
 with p.open('w')as f:q=subprocess.run([sys.executable,'tools/test_mm_grounded_busy.py',str(a),str(m),str(t),r],stdout=f,stderr=subprocess.STDOUT)
 return(c,q.returncode)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for c,code in ex.map(run,cases):print(c,code,flush=True)
