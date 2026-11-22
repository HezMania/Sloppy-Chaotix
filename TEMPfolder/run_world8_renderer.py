import os,subprocess,sys,json,hashlib
from pathlib import Path
r=Path.cwd();env=dict(os.environ,WORLD_TEST_ROM=str(r/'TEMPfolder/world-release8.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/world-release8.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/world-release8-sh2.lst'))
jobs=[('test_world_32x.py','auto'),('test_world_32x.py','pal')]
for region in ('auto','pal'):
 for name in ('transitions','overlays'):jobs.append((f'test_world_{name}.py',region))
 for name in ('palette_native','body_palette_native','thumbnail_native','panel_native','direct_alpha'):jobs.append((f'test_world_{name}.py',region))
jobs.extend((n,'auto')for n in ('test_world_palette_program.py','test_world_thumbnail_source.py'))
records=[]
for script,region in jobs:
 env['WORLD_UNIT_REGION']=region;log=r/f'TEMPfolder/world8-{script[:-3]}-{region}.log'
 with log.open('w')as out:res=subprocess.run([sys.executable,str(r/'tools'/script),region],env=env,stdout=out,stderr=subprocess.STDOUT)
 records.append(dict(script=script,region=region,returncode=res.returncode,log=str(log)));print(script,region,res.returncode,flush=True)
 (r/'TEMPfolder/world8-renderer-runner.json').write_text(json.dumps(records,indent=2))
 if res.returncode:sys.exit(1)
