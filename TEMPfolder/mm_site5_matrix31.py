import os,sys,subprocess,concurrent.futures
from pathlib import Path
root=Path.cwd();os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/mm-unroll31.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-unroll31.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-unroll31-sh2.lst'))
cases=[(m,t,'auto')for m in(1,3)for t in(0,2,4,6)]+[(m,2,'pal')for m in(1,3)]
def run(c):
 m,t,r=c;p=root/f'TEMPfolder/mm31-site5-low-{m}-{t}-{r}.log'
 with p.open('w')as f:q=subprocess.run([sys.executable,'TEMPfolder/mm_test_site5_low.py',str(m),str(t),r],stdout=f,stderr=subprocess.STDOUT)
 return(c,q.returncode)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for c,code in ex.map(run,cases):print(c,code,flush=True)
