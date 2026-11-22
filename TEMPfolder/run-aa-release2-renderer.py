import os,sys,subprocess,concurrent.futures,json,hashlib,time
from pathlib import Path
root=Path.cwd();prefix=root/'TEMPfolder/aa-release2';rom=prefix.with_suffix('.32x');digest=hashlib.sha256(rom.read_bytes()).hexdigest()
os.environ.update(AA_TEST_ROM=str(rom),SSZ_TEST_ROM=str(rom),ENGINE_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(prefix.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/aa-release2-sh2.lst'))
jobs=[]
for act in range(1,6):
 for mode in(1,3):
  for phase in(0,2,4,6):jobs.append(('test_aa_32x.py',['busy-auto',str(act),str(mode),'fade','30',str(phase)]))
  jobs.append(('test_aa_32x.py',['busy-pal',str(act),str(mode),'fade','30','2']))
for region in('auto','pal'):
 jobs.extend([('test_aa_32x.py',[region]),('test_32x_clipped.py',[region]),('test_ssz_32x.py',[region])])
 for mode in(0,2):jobs.append(('test_aa_32x.py',['effects-'+region,str(mode)]))
 for mode in(1,3):
  jobs.extend([('test_aa_32x.py',['children-'+region,str(mode)]),('test_ssz_32x.py',['children-'+region,str(mode)])])
  for act in range(1,6):
   for typ in('perf-','placed-','placed-live-'):
    args=[typ+region,str(act),str(mode)]+(['2'] if typ=='perf-' else [])
    jobs.append(('test_ssz_32x.py',args))
jobs.extend([('../TEMPfolder/test-aa-full-bg-rv.py',[]),('../TEMPfolder/test-packed-rows.py',[])])
assert len(jobs)==130,len(jobs)
folder=root/'32x/generated/aa-release2-renderer-logs';folder.mkdir(exist_ok=True)
def run(job):
 name,args=job;tag=name.replace('../TEMPfolder/','').replace('.py','')+'-'+ '-'.join(args);path=folder/(tag+'.log');start=time.time()
 with path.open('w') as log:r=subprocess.run([sys.executable,str(root/'tools'/name),*args],cwd=root,stdout=log,stderr=subprocess.STDOUT)
 d=dict(test=name,args=args,passed=r.returncode==0,log=str(path.relative_to(root)),seconds=round(time.time()-start,2))
 print(('PASS' if d['passed'] else 'FAIL'),tag,flush=True);return d
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
out=dict(rom=str(rom.relative_to(root)),rom_sha256=digest,cases=len(results),passed=sum(r['passed'] for r in results),results=results)
(root/'32x/generated/test-aa-release2-renderer-attestation.json').write_text(json.dumps(out,indent=2)+'\n');print('ATTESTATION',out['passed'],out['cases'],digest,flush=True)
