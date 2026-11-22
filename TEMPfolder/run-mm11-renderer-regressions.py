import os,sys,subprocess,json,hashlib,concurrent.futures
from pathlib import Path
r=Path.cwd();stem=r/'TEMPfolder/mm-ringcache11'
os.environ.update(ENGINE_TEST_ROM=str(stem.with_suffix('.32x')),ENGINE_TEST_LISTING=str(stem.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-ringcache11-sh2.lst'))
jobs=[(n,[region])for n in('test_32x_sonic','test_32x_objects','test_32x_explosions','test_32x_hud','test_spindash_curves')for region in('auto','pal')]
jobs += [('test_32x',[case])for case in('ntsc','pal','ntsc-shield','pal-shield')]
jobs += [('test_ring_loss',[region,str(mode)])for region in('auto','pal')for mode in(1,3)]
def run(job):
 name,args=job;log=r/('TEMPfolder/mm11-regression-'+name+'-'+'-'.join(args)+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_staged.py',name+'.py',*args],stdout=f,stderr=subprocess.STDOUT)
 result=dict(test=name,args=args,passed=p.returncode==0,log=str(log));print(result,flush=True);return result
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
report=dict(rom_sha256=hashlib.sha256(stem.with_suffix('.32x').read_bytes()).hexdigest(),results=rows)
(r/'32x/generated/test-mm11-shared-renderer-regressions.json').write_text(json.dumps(report,indent=2)+'\n');assert all(x['passed']for x in rows)
