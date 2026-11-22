import concurrent.futures,subprocess,sys,os,json
from pathlib import Path
root=Path.cwd();env=os.environ.copy();env.update(MM_TEST_ROM=str(root/'TEMPfolder/mm-metacache12.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-metacache12.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-metacache12-sh2.lst'))
def run(kind):
 p=subprocess.run([sys.executable,'tools/profile_mm_native.py',kind,'2'],env=env,capture_output=True,text=True);(root/f'TEMPfolder/mm12-act2-{kind}.log').write_text(p.stdout+p.stderr);line=next((s for s in p.stdout.splitlines() if s.startswith('PROFILE ')),None)
 if line:
  r=json.loads(line[8:])['result'];print(kind,{k:r.get(k) for k in ('gameplay_updates','presented_frames','first64_updates','longest_renderer_hold')},flush=True)
 else:print(kind,'FAIL',p.stderr[-100:],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as p:list(p.map(run,['base','animation','react','candidates','ringfloor','hulls','flyers']))
