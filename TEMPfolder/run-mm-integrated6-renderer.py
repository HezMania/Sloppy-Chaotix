import os,sys,subprocess,concurrent.futures,json,hashlib,time
from pathlib import Path
r=Path.cwd();p=r/'TEMPfolder/mm-integrated6';rom=p.with_suffix('.32x');sha=hashlib.sha256(rom.read_bytes()).hexdigest()
os.environ.update(MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(p.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-integrated6-sh2.lst'))
priority=[['busy-auto',str(a),str(m),'30','2']for a in(1,5)for m in(1,3)]
jobs=[('test_mm_32x.py',a)for a in priority]+[('test_mm_32x.py',[region])for region in('auto','pal')]
for a in range(1,6):
 for m in(1,3):
  for t in(0,2,4,6):
   args=['busy-auto',str(a),str(m),'30',str(t)]
   if args not in priority:jobs.append(('test_mm_32x.py',args))
  jobs.append(('test_mm_32x.py',['busy-pal',str(a),str(m),'30','2']))
for region in('auto','pal'):
 for mode in(0,2):jobs.append(('test_mm_32x.py',['effects-'+region,str(mode)]))
 for mode in(1,3):
  for k in('children-','blast-'):jobs.append(('test_mm_32x.py',[k+region,str(mode)]))
jobs +=[('test_mm_backdrop_source.py',[]),('build_mm_archive_packing.py',['--verify-rom',str(rom)])]
assert len(jobs)==66,len(jobs)
folder=r/'32x/generated/mm-integrated6-renderer-logs';folder.mkdir(exist_ok=True)
def run(job):
 name,args=job;tag=name.replace('.py','')+'-'+ '-'.join(args).replace(str(rom),'ROM');path=folder/(tag+'.log');start=time.time()
 with path.open('w')as f:x=subprocess.run([sys.executable,'tools/'+name,*args],stdout=f,stderr=subprocess.STDOUT)
 d=dict(test=name,args=args,passed=x.returncode==0,log=str(path.relative_to(r)),seconds=round(time.time()-start,2));print('PASS'if d['passed']else'FAIL',name,args,flush=True);return d
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==sha
report=dict(rom=str(rom.relative_to(r)),sha256=sha,cases=len(results),passed=sum(x['passed']for x in results),results=results)
(r/'32x/generated/test-mm-integrated6-renderer-attestation.json').write_text(json.dumps(report,indent=2)+'\n');print('ATTESTATION',report['passed'],report['cases'],sha,flush=True)
