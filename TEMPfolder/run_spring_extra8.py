import os,sys,subprocess,json,hashlib
from pathlib import Path
R=Path.cwd();p=R/'TEMPfolder/spring2-release8';h=hashlib.sha256(p.with_suffix('.32x').read_bytes()).hexdigest();env=dict(os.environ,ENGINE_TEST_ROM=str(p.with_suffix('.32x')),MM_TEST_ROM=str(p.with_suffix('.32x')),ENGINE_TEST_LISTING=str(p.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(p.parent/(p.name+'-sh2.lst')));rows=[]
for script,args in [('test_spring_pose_pixels.py',['compare']),('test_ttz_texture_restore.py',[]),('test_fx_unmasked_source_pixels.py',[])]:
 for region in('auto','pal'):
  log=R/f'TEMPfolder/spring2-release8-{script[:-3]}-{region}.log'
  with log.open('w')as out:v=subprocess.run([sys.executable,str(R/'tools'/script),*args,region],env=env,stdout=out,stderr=subprocess.STDOUT)
  rows.append(dict(script=script,region=region,returncode=v.returncode,log=str(log)));print(script,region,v.returncode,flush=True)
  (R/'32x/generated/spring2-release8-extra-pixels.json').write_text(json.dumps(dict(passed=all(x['returncode']==0 for x in rows),rom_sha256=h,checks=rows),indent=2))
  if v.returncode:sys.exit(1)
