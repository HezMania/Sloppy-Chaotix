"""Immutable final spring affected-level and response proofs, two workers."""
import concurrent.futures,hashlib,json,os,subprocess,sys
from pathlib import Path
r=Path.cwd();rom=(r/(sys.argv[1]if len(sys.argv)>1 else'TEMPfolder/spring2-release7.32x')).resolve();before=hashlib.sha256(rom.read_bytes()).hexdigest()
env=dict(os.environ,ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
for key in('CTTZ_TEST_ROM','ISLAND_TEST_ROM','MM_TEST_ROM','AA_TEST_ROM','SSZ_TEST_ROM','SPRING_TEST_ROM'):env[key]=str(rom)
cases=[(f'test_{stage}_objects',region)for stage in('cttz','island','mm','aa','ssz')for region in('auto','pal')]+[('test_spring2_legacy_reactions',region)for region in('auto','pal')]
def run(case):
 tool,region=case;p=subprocess.run([sys.executable,f'tools/{tool}.py',region],env=env,capture_output=True,text=True)
 (r/f'TEMPfolder/spring2-final-{tool}-{region}.log').write_text(p.stdout+p.stderr)
 return dict(tool=tool,region=region,returncode=p.returncode)
out=[];print('PINNED',str(rom),before,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for result in pool.map(run,cases):out.append(result);print(result,flush=True)
assert hashlib.sha256(rom.read_bytes()).hexdigest()==before
report=dict(rom_path=str(rom),rom_sha256=before,cases=out,all_pass=all(not d['returncode']for d in out))
if report['all_pass']:
 reports=[];groups=responses=0
 for stage in('cttz','island','mm','aa','ssz'):
  for region in('auto','pal'):
   p=r/f'32x/generated/test-{stage}-objects-{region}.json';d=json.loads(p.read_text());assert d['rom_sha256']==before
   groups+=len(d['checks']);reports.append(dict(path=str(p.relative_to(r)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 for region in('auto','pal'):
  p=r/f'32x/generated/test-spring2-legacy-reactions-{region}.json';d=json.loads(p.read_text());assert d['rom_sha256']==before and d['full_object_and_gameplay_state_equal_to31_and_legacy_scan']
  responses+=d['native_cases'];reports.append(dict(path=str(p.relative_to(r)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 report.update(affected_level_interaction_groups=groups,exact_native_reaction_cases=responses,reports=reports)
 print('TOTAL_GROUPS',groups,'EXACT_RESPONSES',responses,flush=True)
(r/'32x/generated/test-spring2-final-affected-levels.json').write_text(json.dumps(report,indent=2)+'\n');sys.exit(not report['all_pass'])
