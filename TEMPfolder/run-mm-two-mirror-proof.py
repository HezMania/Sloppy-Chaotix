from pathlib import Path
import os,sys,subprocess,json,hashlib
r=Path.cwd();rom=r/'TEMPfolder/mm26-two-mirror.32x';os.environ.update(MM_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),SSZ_TEST_ROM=str(rom),ENGINE_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integration26.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-two-mirror-sh2.lst'))
jobs=[(name,region)for name in('test_32x_clipped','test_mm_32x','test_32x_objects','test_32x_explosions','test_32x_sonic')for region in('auto','pal')];rows=[]
for name,region in jobs:
 log=r/f'TEMPfolder/mm-two-mirror-{name}-{region}.log'
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_staged.py',name+'.py',region],stdout=f,stderr=subprocess.STDOUT)
 row=dict(test=name,region=region,passed=p.returncode==0,log=str(log));rows.append(row);print(row,flush=True)
report=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows);(r/'32x/generated/test-mm-two-mirror-proof.json').write_text(json.dumps(report,indent=2)+'\n');assert all(x['passed']for x in rows)
