"""Run unchanged shared31/legacy130 checks against one immutable MM bundle."""
import argparse,concurrent.futures,hashlib,json,os,re,shutil,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--rom',required=True,type=Path);parser.add_argument('--listing',required=True,type=Path);parser.add_argument('--sh2-listing',required=True,type=Path);parser.add_argument('--label',required=True);parser.add_argument('--suite',choices=('shared','legacy','all'),default='all');args=parser.parse_args()
 assert re.fullmatch('[a-z0-9-]+',args.label)
 rom,listing,sh2=[p.resolve()for p in(args.rom,args.listing,args.sh2_listing)];before={str(p):digest(p)for p in(rom,listing,sh2)}
 env=os.environ.copy();env.update({k:str(rom)for k in('ENGINE_TEST_ROM','MM_TEST_ROM','AA_TEST_ROM','SSZ_TEST_ROM')});env.update(ENGINE_TEST_LISTING=str(listing),ENGINE_TEST_SH2_LISTING=str(sh2))
 folder=OUT/(args.label+'-regression-logs');folder.mkdir(exist_ok=True)
 report=dict(rom=str(rom),rom_sha256=digest(rom),listing=str(listing),listing_sha256=digest(listing),sh2_listing=str(sh2),sh2_listing_sha256=digest(sh2),thresholds_unchanged=True,suites={})
 target=OUT/('test-'+args.label+'-regressions.json')
 def save():target.write_text(json.dumps(report,indent=2)+'\n')
 if args.suite in('shared','all'):
  log=folder/'shared-runner.log'
  with log.open('w')as f:ret=subprocess.run([sys.executable,'tools/test_mm_regressions.py'],cwd=ROOT,env=env,stdout=f,stderr=subprocess.STDOUT)
  raw=json.loads((OUT/'test-mm-shared-regressions.json').read_text());assert raw['rom_sha256']==report['rom_sha256'];assert len(raw['results'])==31
  for index,row in enumerate(raw['results']):
   src=ROOT/row['log'];dest=folder/('shared-'+str(index)+'-'+src.name);shutil.copyfile(src,dest);row['log']=str(dest.relative_to(ROOT))
  report['suites']['shared']=raw;save();assert ret.returncode==0 and all(v['passed']for v in raw['results'])
 if args.suite in('legacy','all'):
  jobs=json.loads((OUT/'test-aa-release2-renderer-attestation.json').read_text())['results'];assert len(jobs)==130
  def run(pair):
   index,job=pair;path=folder/('legacy-'+str(index)+'-'+Path(job['test']).stem+'-'+'-'.join(job['args'])+'.log');start=time.time()
   command=([sys.executable,str((ROOT/'tools'/job['test']).resolve()),*job['args']]if job['test'].startswith('../TEMPfolder/')else[sys.executable,'tools/test_staged.py',job['test'],*job['args']])
   with path.open('w')as f:p=subprocess.run(command,cwd=ROOT,env=env,stdout=f,stderr=subprocess.STDOUT)
   print('PASS'if p.returncode==0 else'FAIL',job['test'],job['args'],flush=True)
   return dict(test=job['test'],args=job['args'],passed=p.returncode==0,log=str(path.relative_to(ROOT)),seconds=round(time.time()-start,2))
  with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,enumerate(jobs)))
  report['suites']['legacy']=dict(cases=130,passed=sum(v['passed']for v in rows),results=rows);save();assert all(v['passed']for v in rows)
 assert all(digest(Path(path))==value for path,value in before.items()),'Immutable bundle changed during checks'
 report['immutable_bundle_unchanged']=True;save();print('PASS',args.label,args.suite,report['rom_sha256'],flush=True)
if __name__=='__main__':main()
