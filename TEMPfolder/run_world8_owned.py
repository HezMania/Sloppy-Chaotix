"""Final World owned proofs; exactly one immutable bundle and two workers."""
import concurrent.futures, hashlib, os, subprocess, sys
from pathlib import Path

r=Path.cwd()
rom=r/'TEMPfolder/world-release8.32x'
before=hashlib.sha256(rom.read_bytes()).hexdigest()
env=dict(os.environ,WORLD_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
cases=[]
for region in ('auto','pal'):
    for mode in range(4):
        cases.append(('objects',region,mode,2))
        cases.append(('backtracking',region,mode))
    for time in (0,4,6):
        for mode in (1,3):cases.append(('objects',region,mode,time))
    for mask in (27,23):
        for mode in (1,3):cases.append(('objects',region,mode,4,'mask',mask))
    for kind in ('native_contracts','protected_ring_candidates','md_queue'):cases.append((kind,region))
    for time in (0,2,4,6):
        for mode in (1,3):
            for site in ('cabinet','roulette'):cases.append(('busy',region,time,mode,site))

def run(case):
    args=list(case[1:]);local=dict(env)
    if 'mask' in args:
        at=args.index('mask');local['WORLD_COMPLETED_MASK']=str(args[at+1]);args=args[:at]
    cmd=[sys.executable,'tools/test_world_'+case[0]+'.py',*map(str,args)]
    p=subprocess.run(cmd,capture_output=True,text=True,env=local)
    name='-'.join(map(str,case));(r/f'TEMPfolder/world8-{name}.log').write_text(p.stdout+p.stderr)
    return name,p.returncode

print('IMMUTABLE',str(rom),before,'CASES',len(cases),flush=True)
failed=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    for name,code in pool.map(run,cases):
        print(name,'PASS' if code==0 else 'FAIL',flush=True)
        if code:failed.append(name)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==before
print('COMPLETE',len(cases),'FAILURES',failed,flush=True)
sys.exit(bool(failed))
