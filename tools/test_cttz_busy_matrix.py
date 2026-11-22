"""All20 NTSC stage/time combinations, both leaders, plus PAL day coverage."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def main():
 rom=Path(os.environ['CTTZ_TEST_ROM']);digest=hashlib.sha256(rom.read_bytes()).hexdigest()
 jobs=[(r,a,m,t)for r,ts in [('auto',(0,2,4,6)),('pal',(2,))]for a in range(1,6)for m in(1,3)for t in ts]
 def run(job):
  r,a,m,t=job;log=OUT/f'cttz-busy-{r}-{a}-{m}-{t}.log'
  p=subprocess.run([sys.executable,str(ROOT/'tools/test_cttz_busy.py'),r,str(a),str(m),str(t)],cwd=ROOT,capture_output=True,text=True)
  log.write_text(p.stdout+p.stderr);lines=[v[7:]for v in p.stdout.splitlines()if v.startswith('REPORT ')]
  result=json.loads(lines[-1])if lines else None
  print('PASS'if p.returncode==0 else'FAIL',job,flush=True)
  return dict(case=job,passed=p.returncode==0,result=result,log=str(log.relative_to(ROOT)))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(run,jobs))
 assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
 report=dict(rom_sha256=digest,minimum_updates=598,video_frames=600,maximum_renderer_hold=1,cases=results)
 (OUT/'test-cttz-busy-matrix.json').write_text(json.dumps(report,indent=2)+'\n')
 assert all(v['passed']for v in results),'See busy logs'
if __name__=='__main__':main()
