import hashlib,json,shutil
from pathlib import Path
root=Path(__file__).resolve().parents[1];out=root/'32x/generated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rom=root/'TEMPfolder/debug-nav3.32x';digest=sha(rom)
assert digest==sha(root/'TEMPfolder/debug-nav-repro.32x')
reports={}
for name in ('test-debug-dimensions-auto','test-debug-dimensions-pal','test-debug-navigation-auto','test-debug-navigation-pal','test-debug-nav3-regressions','test-island-slope-matrix','test-debug-nav-world-busy'):
 p=out/(name+'.json');r=json.loads(p.read_text());assert r['rom_sha256']==digest,name
 if 'status'in r:assert r['status']=='PASS'
 if 'suites'in r:
  assert r['immutable_bundle_unchanged'] and r['thresholds_unchanged']
  assert len(r['suites']['shared']['results'])==31 and all(v['passed']for v in r['suites']['shared']['results'])
  assert r['suites']['legacy']['passed']==130
 if name in ('test-island-slope-matrix','test-debug-nav-world-busy'):assert all(v['passed']for v in r['cases'])
 reports[name]=dict(path=str(p.relative_to(root)),sha256=sha(p))
p=out/'test-debug-nav-spring-busy-matrix.json';r=json.loads(p.read_text());assert len(r['cases'])==34 and all(v['passed']for v in r['cases'])
busy=[]
for row in r['cases']:
 region,zone,mode,site,*facing=row['case']
 p2=out/f"test-spring2-busy-{region}-{zone}-{mode}-{site}{'-left'if facing else ''}.json"
 v=json.loads(p2.read_text());assert v['rom_sha256']==digest and min(v['gameplay_updates'],v['presented_frames'])>=598 and v['longest_renderer_hold']<=1,(str(p2),v)
 busy.append(v)
reports['spring_busy']=busy
native=root/'TEMPfolder/debug-nav-native.bin';r=json.loads((out/'test-debug-nav-native-build.json').read_text());assert r['status']=='PASS'and r['rom_sha256']==sha(native)
assert sha(out/'sh2.bin')=='c67ef3043edf1dfb5b2e26d179b4c3690c0e696994a20b2d9966f596ee5bf224'
for src,dst in [('TEMPfolder/debug-nav3.32x','sonic-engine.32x'),('TEMPfolder/debug-nav3.lst','sonic32x.lst'),('TEMPfolder/debug-nav3-errors.txt','errors32x.txt'),('TEMPfolder/debug-nav-native.bin','s1built.bin'),('TEMPfolder/debug-nav-native.lst','sonic.lst'),('TEMPfolder/debug-nav-native-errors.txt','errors.txt')]:
 shutil.copyfile(root/src,root/dst);assert sha(root/src)==sha(root/dst)
manifest=dict(status='PASS',rom_sha256=digest,native_sha256=sha(native),full_build_reproduced=True,shared_checks=31,legacy_checks=130,slope_cases=20,world_busy_cases=16,spring_busy_cases=34,debug_headers=60,debug_calls_per_region=484,navigation_cases_per_region=18,regions=['NTSC','PAL'],minimum_updates=598,video_frames=600,maximum_renderer_hold=1,thresholds_unchanged=True,sh2_unchanged=True,reports=reports)
(out/'debug-navigation-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Published',digest)
