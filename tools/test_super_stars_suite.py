"""Run the selected music/stars/main-menu regression groups on one ROM hash."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'TEMPfolder'

def main(section):
 jobs=[]
 def add(script,*args,env=None):jobs.append((script,args,env or {}))
 if section=='resources':
  add('test_super_resources.py')
 elif section=='visuals':
  for c in range(7):add('test_super_sonic.py',0,c,512,2)
  for leader in range(1,7):add('test_super_sonic.py',leader,7,512,2)
  for c in range(1,7):
   for time in (0,2,4,6):add('test_super_sonic.py',0,c,1281,time)
  for c in (1,2):add('test_super_poses.py',c)
  for stage in (512,1281):add('test_super_motion_sync.py',stage)
 elif section=='gameplay':add('test_super_gameplay.py')
 elif section=='menu':
  for encounter in range(1,8):
   for mode in (0,1):
    add('test_boss_level_select.py',encounter,mode,env={'BOSS_MENU_EXPECT_OWNED':str(int(encounter!=1)),'BOSS_MENU_HOLD_A':str(mode),'BOSS_MENU_EXIT_HUB':str(mode)})
 elif section=='timing':
  for stage in (512,768,1024,1281,1536,1792,2048):
   for time in (2,6):add('test_super_ntsc.py',stage,time,'busy')
  for args in ((1536,2,'slope'),(512,2,'transform'),(2048,6,'transform')):add('test_super_ntsc.py',*args)
  for choice in range(2,7):
   for stage in (512,2048):add('test_super_ntsc.py',stage,6,'busy',choice)
  add('test_super_ntsc.py',1536,2,'slope',2)
  add('test_super_ntsc.py',1536,2,'baseline-slope',1)
  for choice in (1,2):add('test_super_ntsc.py',1536,2,'stars-slope',choice)
  for choice in (1,2):add('test_super_ntsc.py',1536,2,'stars-only-slope',choice)
 else:raise ValueError(section)
 results=[]
 sha=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest()
 for number,(script,args,extra) in enumerate(jobs):
  env={**os.environ,**extra}
  p=subprocess.run([sys.executable,str(ROOT/'tools'/script),*map(str,args)],cwd=ROOT,env=env,capture_output=True,text=True)
  log=OUT/f'super-stars-{section}-{number}.txt';log.write_text(p.stdout+p.stderr)
  row=dict(script=script,args=args,passed=p.returncode==0,log=str(log.relative_to(ROOT)))
  results.append(row);print('PASS'if row['passed']else'FAIL',script,*args,flush=True)
  (OUT/f'super-stars-suite-{section}.json').write_text(json.dumps(dict(rom_sha256=sha,section=section,passed=all(r['passed']for r in results),cases=results),indent=2))
 return all(r['passed']for r in results)
if __name__=='__main__':sys.exit(0 if main(sys.argv[1])else 1)
