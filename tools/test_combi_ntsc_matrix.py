"""Selected NTSC-only catcher timing matrix; each case uses an isolated emulator."""
import subprocess,os,json,sys,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def main():
 env=os.environ.copy();env.setdefault('ENGINE_TEST_ROM',str(ROOT/'sonic-engine.32x'));env.setdefault('ENGINE_TEST_LISTING',str(ROOT/'sonic32x.lst'))
 sha=hashlib.sha256(Path(env['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
 jobs=[(c,0,0,k)for k in('solo','pair')for c in range(1,7)]
 jobs += [(2,t,0,'pair')for t in(2,4,6)]
 jobs += [(c,0,l,'pair')for l,c in((1,2),(1,7),(2,1),(2,7),(3,1),(4,2),(5,1),(6,2))]
 jobs += [(2 if l!=2 else 1,0,l,'swap')for l in range(1,7)]
 cases=[]
 for job in jobs:
  p=subprocess.run([sys.executable,str(ROOT/'tools/test_combi_ntsc.py'),*map(str,job)],cwd=ROOT,env=env,capture_output=True,text=True)
  log=OUT/('combi-ntsc-'+'-'.join(map(str,job))+'.log');log.write_text(p.stdout+p.stderr)
  c,t,l,k=job;f=OUT/f'test-combi-ntsc-{l}-{c}-{k}-{t}.json'
  data=json.loads(f.read_text())if f.exists()else None
  cases.append(dict(case=job,passed=p.returncode==0,result=data,log=str(log.relative_to(ROOT))))
  print('PASS'if not p.returncode else'FAIL',job,flush=True)
  if p.returncode:print(p.stdout,p.stderr,flush=True)
 assert hashlib.sha256(Path(env['ENGINE_TEST_ROM']).read_bytes()).hexdigest()==sha
 report=dict(rom_sha256=sha,emulator='PicoDrive libretro NTSC',selected_tests='Combi Catcher NTSC timings including follower replacement',thresholds=dict(video_frames=600,minimum_gameplay_updates=598,minimum_presented_frames=598,maximum_consecutive_holds=1),loading_excluded=True,game_rom_changed=False,cases=cases,passed=all(c['passed']for c in cases))
 (OUT/'combi-ntsc-verification.json').write_text(json.dumps(report,indent=2)+'\n')
 assert report['passed']
if __name__=='__main__':main()
