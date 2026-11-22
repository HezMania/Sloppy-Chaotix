from pathlib import Path
import os,sys,subprocess,json,hashlib
r=Path.cwd();stem=r/'TEMPfolder/mm-combined19';os.environ.update(MM_TEST_ROM=str(stem.with_suffix('.32x')),ENGINE_TEST_LISTING=str(stem.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-combined19-sh2.lst'))
rows=[]
for region,time,mode in [('auto',t,m)for t in(0,2,4,6)for m in(1,3)]+[('pal',2,m)for m in(1,3)]:
 log=r/f'TEMPfolder/mm19-act2-{region}-time{time}-mode{mode}.log'
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_mm_32x.py','busy-'+region,'2',str(mode),'30',str(time)],stdout=f,stderr=subprocess.STDOUT)
 row=dict(region=region,time=time,mode=mode,passed=p.returncode==0,log=str(log));rows.append(row);print(row,flush=True)
report=dict(rom_sha256=hashlib.sha256(stem.with_suffix('.32x').read_bytes()).hexdigest(),results=rows);(r/'32x/generated/test-mm19-act2-busy.json').write_text(json.dumps(report,indent=2)+'\n');assert all(x['passed']for x in rows)
