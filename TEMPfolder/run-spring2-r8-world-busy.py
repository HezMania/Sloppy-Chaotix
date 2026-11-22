import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
root=Path.cwd();rom=root/'TEMPfolder/spring2-release8.32x';digest=hashlib.sha256(rom.read_bytes()).hexdigest()
os.environ.update(WORLD_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(root/'TEMPfolder/spring2-release8.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/spring2-release8-sh2.lst'))
jobs=[('auto',t,m,s)for t in(0,2,4,6)for m in(1,3)for s in('cabinet','roulette')]
def run(j):
 log=root/('TEMPfolder/spring2-r8-world-'+'-'.join(map(str,j))+'.log')
 with log.open('w')as f:p=subprocess.run([sys.executable,'tools/test_world_busy.py',*map(str,j)],stdout=f,stderr=subprocess.STDOUT)
 result=root/('32x/generated/test-world-busy-'+'-'.join(map(str,j))+'.json');r=json.loads(result.read_text()) if result.exists() else None
 assert r is None or r['rom_sha256']==digest
 print('PASS'if not p.returncode else'FAIL',j,flush=True);return dict(case=j,passed=not p.returncode,result=r,log=str(log.relative_to(root)))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
assert hashlib.sha256(rom.read_bytes()).hexdigest()==digest
(root/'32x/generated/test-spring2-r8-world-busy.json').write_text(json.dumps(dict(rom_sha256=digest,cases=rows),indent=2)+'\n');assert all(v['passed']for v in rows)

