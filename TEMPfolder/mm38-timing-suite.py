import subprocess,os,sys,json,hashlib,time
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/mm-protected38.32x';os.environ.update(ENGINE_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'))
jobs=[('test_32x.py',[x])for x in('ntsc','pal','ntsc-shield','pal-shield')]+[('test_32x_bbz_art.py',[f'perf{n if n>1 else ""}-auto'])for n in range(1,6)]+[('test_32x_bbz_art.py',['perf5-pal'])]+[('test_mm_32x.py',['busy-pal',str(a),str(m),'30','2'])for a in(3,4,5)for m in(1,3)]
rows=[]
for name,args in jobs:
 log=r/'32x/generated'/f'mm38-{name[:-3]}-{"-".join(args)}.log'
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_staged.py',name,*args],stdout=f,stderr=subprocess.STDOUT)
 row=dict(test=name,args=args,passed=p.returncode==0,log=str(log));rows.append(row);print(row,flush=True)
 (r/'32x/generated/test-mm38-timing-attestation.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2)+'\n')
os.environ['HUD_REFERENCE_ROM']=str(r/'TEMPfolder/mm38-hud-original.32x')
for label,path in [('actual38',rom),('guard0',r/'TEMPfolder/mm38-hud-guard0.32x')]:
 os.environ['ENGINE_TEST_ROM']=str(path);p=subprocess.run([sys.executable,'tools/test_hud_reuse.py'],capture_output=True,text=True);log=r/'32x/generated'/f'mm38-hud-{label}.log';log.write_text(p.stdout+p.stderr);row=dict(test='test_hud_reuse.py',case=label,passed=p.returncode==0,log=str(log));rows.append(row);print(row,flush=True)
 (r/'32x/generated/test-mm38-timing-attestation.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),results=rows),indent=2)+'\n')
assert all(x['passed']for x in rows)
