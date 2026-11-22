"""Run all fixed-water-plane busy cases against one immutable candidate."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);before=hashlib.sha256(rom.read_bytes()).hexdigest()
 jobs=[('native',r) for r in ('auto','pal')]+[(r,str(t),str(m),str(y))
  for r in ('auto','pal') for t in (0,2,4,6) for m in (1,3) for y in (1,96,223,0)]
 jobs += [(r,str(t),str(m),'96',str(f))for r in ('auto','pal')for t in (0,2,4,6)for m in (1,3)for f in (1,2)]
 def run(args):
  p=subprocess.run([sys.executable,str(ROOT/'tools/test_mm_water.py'),*args],cwd=ROOT,capture_output=True,text=True)
  log=ROOT/('32x/generated/mm-water-'+'-'.join(args)+'.log');log.write_text(p.stdout+p.stderr)
  report=[json.loads(s[7:]) for s in p.stdout.splitlines() if s.startswith('REPORT ')]
  passed=p.returncode==0 and bool(report) and report[-1]['rom_sha256']==before
  print('PASS' if passed else 'FAIL',args,flush=True)
  return dict(case=args,passed=passed,result=report[-1] if report else None,log=str(log.relative_to(ROOT)))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(run,jobs))
 assert hashlib.sha256(rom.read_bytes()).hexdigest()==before
 (ROOT/'32x/generated/test-mm-water-matrix.json').write_text(json.dumps(dict(rom=str(rom),rom_sha256=before,
  minimum_updates=598,minimum_presented=598,maximum_renderer_hold=1,video_frames=600,cases=rows),indent=2)+'\n')
 assert all(v['passed'] for v in rows)
if __name__=='__main__':main()
