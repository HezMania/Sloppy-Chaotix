import os,sys,json,hashlib,subprocess
from pathlib import Path
R=Path.cwd();prefix=Path(sys.argv[1]);rom=prefix.with_suffix('.32x');listing=prefix.with_suffix('.lst');sh2=prefix.parent/(prefix.name+'-sh2.lst');h=hashlib.sha256(rom.read_bytes()).hexdigest()
audit=json.loads((R/'exports/Spring Rendering/render-audit.json').read_text());assets=[]
for f in audit['baseline_files']:
 actual=hashlib.sha256((R/f['path']).read_bytes()).hexdigest();assert actual==f['sha256'],('Renderasset changed',f['path']);assets.append(dict(path=f['path'],sha256=actual))
env=dict(os.environ,ENGINE_TEST_ROM=str(rom.resolve()),ENGINE_TEST_LISTING=str(listing.resolve()),ENGINE_TEST_SH2_LISTING=str(sh2.resolve()))
for key in ('SSZ','AA','MM','CTTZ','ISLAND'):env[key+'_TEST_ROM']=str(rom.resolve())
rows=[]
for pre in ('ssz','aa','mm','cttz','island'):
 for region in ('auto','pal'):
  script=f'test_{pre}_32x.py';log=R/f'TEMPfolder/{prefix.name}-{pre}-pixels-{region}.log'
  with log.open('w')as out:r=subprocess.run([sys.executable,str(R/'tools'/script),region],env=env,stdout=out,stderr=subprocess.STDOUT)
  row=dict(test=script,region=region,returncode=r.returncode,log=str(log));rows.append(row);print(script,region,r.returncode,flush=True)
  result=dict(passed=all(v['returncode']==0 for v in rows),rom_sha256=h,rom_path=str(rom),render_assets_identical=assets,checks=rows)
  (R/f'32x/generated/{prefix.name}-spring-renderer.json').write_text(json.dumps(result,indent=2)+'\n')
  if r.returncode:sys.exit(1)
print('SPRING RENDERER PASS',h,flush=True)
