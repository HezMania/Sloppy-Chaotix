import subprocess,os,sys,json,hashlib,time
from pathlib import Path
r=Path.cwd();prefix=r/'TEMPfolder/mm-protected38';rom=prefix.with_suffix('.32x');os.environ.update(ENGINE_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(prefix.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'))
jobs=[(n,region)for n in('test_mm_32x.py','test_32x_clipped.py','test_32x_sonic.py','test_32x_objects.py','test_32x_explosions.py','test_32x_hud.py','test_spindash_curves.py')for region in('auto','pal')]+[('test_mm_title_restore.py',None)]
rows=[]
for name,arg in jobs:
 log=r/'32x/generated'/f'mm38-{name[:-3]}-{arg or "all"}.log';start=time.time()
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_staged.py',name,*([arg]if arg else[])],stdout=f,stderr=subprocess.STDOUT)
 row=dict(test=name,case=arg,passed=p.returncode==0,seconds=round(time.time()-start,2),log=str(log));rows.append(row);print(row,flush=True)
 (r/'32x/generated/test-mm38-renderer-attestation.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2)+'\n')
assert all(x['passed']for x in rows)
