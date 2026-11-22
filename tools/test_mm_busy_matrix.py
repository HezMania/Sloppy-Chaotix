"""Strict native and presentation matrix for an immutable MM cartridge."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def main():
 rom=Path(os.environ['MM_TEST_ROM']);digest=hashlib.sha256(rom.read_bytes()).hexdigest()
 jobs=[(r,a,m,t) for r,ts in [('auto',(0,2,4,6)),('pal',(2,))] for a in range(1,6) for m in (1,3) for t in ts]
 def run(j):
  r,a,m,t=j;log=OUT/f'mm-final-busy-{r}-{a}-{m}-{t}.log'
  p=subprocess.run([sys.executable,str(ROOT/'tools/test_mm_32x.py'),'busy-'+r,str(a),str(m),'30',str(t)],cwd=ROOT,capture_output=True,text=True)
  log.write_text(p.stdout+p.stderr);lines=[x[7:] for x in p.stdout.splitlines() if x.startswith('REPORT ')]
  result=json.loads(lines[-1]) if lines else None
  print(('PASS' if p.returncode==0 else 'FAIL'),j,flush=True)
  return dict(case=j,passed=p.returncode==0,result=result,log=str(log.relative_to(ROOT)))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p:results=list(p.map(run,jobs))
 assert digest==hashlib.sha256(rom.read_bytes()).hexdigest()
 report=dict(rom_sha256=digest,minimum_updates=598,video_frames=600,maximum_renderer_hold=1,cases=results)
 (OUT/'test-mm-final-busy-matrix.json').write_text(json.dumps(report,indent=2)+'\n')
 assert all(r['passed'] for r in results),'See individual busy logs'
if __name__=='__main__':main()
