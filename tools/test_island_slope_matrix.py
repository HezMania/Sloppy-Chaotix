"""Strict NTSC/PAL moving-curve coverage for allfive stages andbothleaders."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def main():
 path=Path(os.environ['ISLAND_TEST_ROM']);sha=hashlib.sha256(path.read_bytes()).hexdigest();jobs=[(r,a,m)for r in('auto','pal')for a in range(1,6)for m in(1,3)]
 def run(job):
  p=subprocess.run([sys.executable,str(ROOT/'tools/test_island_slopes.py'),*map(str,job)],cwd=ROOT,capture_output=True,text=True)
  log=OUT/('island-slopes-'+'-'.join(map(str,job))+'.log');log.write_text(p.stdout+p.stderr)
  lines=[v[7:]for v in p.stdout.splitlines()if v.startswith('REPORT ')]
  print('PASS'if not p.returncode else'FAIL',job,flush=True)
  return dict(case=job,passed=p.returncode==0 and bool(lines),result=json.loads(lines[-1])if lines else None,log=str(log.relative_to(ROOT)))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:cases=list(pool.map(run,jobs))
 assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
 (OUT/'test-island-slope-matrix.json').write_text(json.dumps(dict(rom_sha256=sha,minimum_updates=598,video_frames=600,maximum_renderer_hold=1,cases=cases),indent=2)+'\n')
 assert all(v['passed']for v in cases)
if __name__=='__main__':main()
