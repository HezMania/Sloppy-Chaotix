import os,sys,subprocess,concurrent.futures,hashlib,json
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-protected38.32x'),ENGINE_TEST_ROM=str(r/'TEMPfolder/mm-protected38.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'),MM_SCAN_DIRECT_NEW='1',MM_SCAN_OUTPUT='TEMPfolder/mm-scan-normalized-new38.json')
jobs=['test_mm_runtime_chunks','test_mm_dual_sensors','test_mm_dual_collision','test_mm_ring_floor','test_mm_react_onlyrings','test_mm_native_queue','test_mm_empty_sat','test_mm_row_stream','test_mm_column_stream','test_mm_animation_math','test_mm_placement_scan']
def run(n):
 p=subprocess.run([sys.executable,'tools/'+n+'.py'],env=env,capture_output=True,text=True);log=r/('TEMPfolder/mm38-native-'+n+'.log');log.write_text(p.stdout+p.stderr);print(n,p.returncode,flush=True);return dict(test=n,passed=p.returncode==0,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:out=list(p.map(run,jobs))
(r/'32x/generated/test-mm38-native-attestation.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(Path(env['MM_TEST_ROM']).read_bytes()).hexdigest(),results=out),indent=2));assert all(x['passed']for x in out)
