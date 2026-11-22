import os,sys,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();p=r/'TEMPfolder/mm-integrated6';os.environ.update(AA_TEST_ROM=str(p.with_suffix('.32x')),SSZ_TEST_ROM=str(p.with_suffix('.32x')),MM_TEST_ROM=str(p.with_suffix('.32x')),ENGINE_TEST_LISTING=str(p.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-integrated6-sh2.lst'))
jobs=[(name,region)for region in('auto','pal')for name in('test_aa_32x','test_ssz_32x','test_32x_clipped')]
def run(job):
 name,region=job
 with (r/f'TEMPfolder/mm-integrated6-legacy-{name}-{region}.log').open('w')as f:x=subprocess.run([sys.executable,'tools/'+name+'.py',region],stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if x.returncode==0else'FAIL',job,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(run,jobs))
