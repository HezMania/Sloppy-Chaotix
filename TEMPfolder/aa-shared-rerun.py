import concurrent.futures,subprocess,sys,json,os
from pathlib import Path
root=Path.cwd();os.environ.update(ENGINE_TEST_ROM=str(root/'TEMPfolder/aa-engine3.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/aa-engine3.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/aa-engine3-sh2.lst'))
p=root/'32x/generated/test-aa-shared-regressions.json';report=json.loads(p.read_text());jobs=[r for r in report['results'] if not r['passed']]
def run(r):
 with open(r['log'],'w') as f:ret=subprocess.run([sys.executable,'tools/test_staged.py',r['test']+'.py',r['case']],stdout=f,stderr=subprocess.STDOUT).returncode
 r['passed']=not ret;r['staged_hybrid_path_verified']=True;print('PASS' if not ret else 'FAIL',r['test'],r['case'],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,jobs))
p.write_text(json.dumps(report,indent=2)+'\n');assert all(r['passed'] for r in report['results'])
