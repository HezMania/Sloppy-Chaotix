import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
r=Path.cwd();rom=(r/(sys.argv[1]if len(sys.argv)>1 else'TEMPfolder/spring2-release4.32x')).resolve();before=hashlib.sha256(rom.read_bytes()).hexdigest()
env=dict(os.environ,ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
for key in('CTTZ_TEST_ROM','ISLAND_TEST_ROM','MM_TEST_ROM','AA_TEST_ROM'):env[key]=str(rom)
cases=[(stage,region)for stage in('cttz','island','mm','aa')for region in('auto','pal')]
def run(case):
 stage,region=case;p=subprocess.run([sys.executable,f'tools/test_{stage}_objects.py',region],env=env,capture_output=True,text=True)
 (r/f'TEMPfolder/spring2-affected-{stage}-{region}.log').write_text(p.stdout+p.stderr)
 return dict(stage=stage,region=region,returncode=p.returncode)
out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for result in pool.map(run,cases):out.append(result);print(result,flush=True)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==before
report=dict(rom_path=str(rom),rom_sha256=before,cases=out,all_pass=all(not d['returncode']for d in out));(r/'32x/generated/test-spring2-affected-levels.json').write_text(json.dumps(report,indent=2)+'\n');sys.exit(not report['all_pass'])
