import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
root=Path.cwd();rom=root/'TEMPfolder/mm-release40.32x';sha='7fe129de108c2b27f79038da6905c14073ad207e4c0dddfb336a3b9b2725b893';assert hashlib.sha256(rom.read_bytes()).hexdigest()==sha
os.environ.update(MM_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-release40.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-release40-sh2.lst'))
cases=[('test_mm_protected_ring_candidates',r,z)for z in(4,5)for r in('auto','pal')]+[('test_aa_react_onlyrings',None,4),('test_mm_react_onlyrings',None,5)]
def run(case):
 s,r,z=case;env=os.environ.copy();env['PROTECTED_TEST_ZONE']=str(z);p=root/f'TEMPfolder/mm40-{s}-zone{z}-{r or "all"}.log'
 with p.open('w')as f:q=subprocess.run([sys.executable,'tools/'+s+'.py']+([r]if r else[]),env=env,stdout=f,stderr=subprocess.STDOUT)
 return dict(test=s,region=r,zone=z,exit_code=q.returncode,log=str(p))
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for row in ex.map(run,cases):rows.append(row);print(row,flush=True)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==sha
report=dict(rom_path=str(rom),rom_sha256=sha,tests=rows,all_pass=all(x['exit_code']==0 for x in rows));(root/'32x/generated/test-protected-ring-final40.json').write_text(json.dumps(report,indent=2)+'\n');print('ALL_PASS',report['all_pass'],flush=True)
