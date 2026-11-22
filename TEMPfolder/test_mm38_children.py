import os,sys,subprocess,concurrent.futures,json,hashlib
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-protected38.32x'),ENGINE_TEST_ROM=str(r/'TEMPfolder/mm-protected38.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-protected38.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-protected38-sh2.lst'))
jobs=[(kind+'-'+region,str(mode))for kind in('children','blast')for region in('auto','pal')for mode in(1,3)]+[('effects-'+region,str(mode))for region in('auto','pal')for mode in(0,2)]
def run(args):
 p=subprocess.run([sys.executable,'tools/test_mm_32x.py',*args],env=env,capture_output=True,text=True);log=r/('TEMPfolder/mm38-'+ '-'.join(args)+'.log');log.write_text(p.stdout+p.stderr);print(args,p.returncode,flush=True);return dict(args=args,passed=p.returncode==0,log=str(log))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:out=list(p.map(run,jobs))
(r/'32x/generated/test-mm38-busy-children.json').write_text(json.dumps(dict(rom_sha256=hashlib.sha256(Path(env['MM_TEST_ROM']).read_bytes()).hexdigest(),results=out),indent=2));assert all(x['passed']for x in out)
