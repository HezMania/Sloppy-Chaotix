from pathlib import Path
import os,sys,json,hashlib,subprocess,concurrent.futures,time
r=Path.cwd();rom=r/'TEMPfolder/mm-protected38.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),AA_TEST_ROM=str(rom),SSZ_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'))
jobs=json.loads((r/'32x/generated/test-aa-release2-renderer-attestation.json').read_text())['results'];outdir=r/'32x/generated/mm38-legacy-logs';outdir.mkdir(exist_ok=True)
def run(j):
 log=outdir/(Path(j['test']).stem+'-'+'-'.join(j['args'])+'.log');start=time.time()
 previous=(r/'TEMPfolder/mm38-legacy-attestation.log').read_text()
 if ('PASS '+j['test']+' '+str(j['args']))in previous and log.exists():
  return dict(test=j['test'],args=j['args'],passed=True,log=str(log),cached_completed_run=True)
 command=([sys.executable,str((r/'tools'/j['test']).resolve()),*j['args']] if j['test'].startswith('../TEMPfolder/')else[sys.executable,'tools/test_staged.py',j['test'],*j['args']])
 with log.open('w')as f:p=subprocess.run(command,env=env,stdout=f,stderr=subprocess.STDOUT)
 print('PASS'if p.returncode==0 else'FAIL',j['test'],j['args'],flush=True);return dict(test=j['test'],args=j['args'],passed=p.returncode==0,log=str(log),seconds=round(time.time()-start,2))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:rows=list(p.map(run,jobs))
(r/'32x/generated/test-mm38-legacy-renderer-attestation.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),cases=len(rows),passed=sum(j['passed']for j in rows),results=rows),indent=2));assert all(j['passed']for j in rows)
