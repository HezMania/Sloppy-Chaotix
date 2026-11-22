import concurrent.futures,subprocess,sys,os,json
from pathlib import Path
root=Path('.')
env=os.environ.copy();env.update(MM_TEST_ROM=str((root/'TEMPfolder/mm-integrated6.32x').resolve()),ENGINE_TEST_LISTING=str((root/'TEMPfolder/mm-integrated6.lst').resolve()),ENGINE_TEST_SH2_LISTING=str((root/'TEMPfolder/mm-integrated6-sh2.lst').resolve()))
def run(kind):
 p=subprocess.run([sys.executable,'tools/profile_mm_native.py',kind,'1'],env=env,capture_output=True,text=True)
 (root/f'TEMPfolder/mm-profile-{kind}.log').write_text(p.stdout+p.stderr)
 line=next((s for s in p.stdout.splitlines() if s.startswith('PROFILE ')),None)
 if line:
  r=json.loads(line[8:])['result'];print(kind,{k:r.get(k) for k in ('gameplay_updates','first64_updates','longest_renderer_hold','original_frames','original_render_frames','peak_rings')},flush=True)
 else:print(kind,'FAIL',p.returncode,p.stderr[-300:],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,['base','animation','react','candidates','ringfloor','ringfg','hulls','flyers','onlyrings']))
