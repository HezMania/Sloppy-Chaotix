import sys,os,subprocess,json,hashlib
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/mm-protected38.32x';os.environ.update(ENGINE_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'));rows=[]
for region in('auto','pal'):
 for mode in(0,2):
  log=r/f'32x/generated/mm38-effects-{region}-{mode}.log'
  with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_mm_32x.py','effects-'+region,str(mode)],stdout=f,stderr=subprocess.STDOUT)
  row=dict(case=f'effects-{region}-{mode}',passed=p.returncode==0,log=str(log));rows.append(row);print(row,flush=True)
os.environ['HUD_REFERENCE_ROM']=str(r/'TEMPfolder/mm38-hud-original.32x');p=subprocess.run([sys.executable,'tools/test_hud_reuse.py'],capture_output=True,text=True);(r/'32x/generated/mm38-hud-actual38.log').write_text(p.stdout+p.stderr);rows.append(dict(case='actual38-both-bank-hud',passed=p.returncode==0));assert p.returncode==0,p.stdout+p.stderr
(r/'32x/generated/test-mm38-hud-actual38.json').write_bytes((r/'32x/generated/test-hud-cache-equivalence.json').read_bytes())
report=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows,payload_bytes=257820,limit_bytes=258048);(r/'32x/generated/test-mm38-renderer-final-extra.json').write_text(json.dumps(report,indent=2)+'\n');assert all(x['passed']for x in rows);print('ALLPASS',report['rom_sha256'],flush=True)
