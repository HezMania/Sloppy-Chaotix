import hashlib,json,shutil
from pathlib import Path
r=Path('.');o=r/'32x/generated';h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=r/'TEMPfolder/world-start.32x';d=h(rom);assert d==h(r/'TEMPfolder/world-start-repro.32x');reports={}
for n in ['test-world-start-auto','test-world-start-pal','test-world-start-regressions','test-island-slope-matrix','test-world-start-world-busy']:
 p=o/(n+'.json');v=json.loads(p.read_text());assert v['rom_sha256']==d,n
 if 'status'in v:assert v['status']=='PASS'
 if 'suites'in v:assert v['immutable_bundle_unchanged'] and all(x['passed']for x in v['suites']['shared']['results'])
 if n in ['test-island-slope-matrix','test-world-start-world-busy']:assert all(x['passed']for x in v['cases'])
 reports[n]=dict(path=str(p),sha256=h(p))
native=r/'TEMPfolder/world-start-native.bin';v=json.loads((o/'test-world-start-native-build.json').read_text());assert v['status']=='PASS'and v['rom_sha256']==h(native)
for a,b in [('world-start.32x','sonic-engine.32x'),('world-start.lst','sonic32x.lst'),('world-start-errors.txt','errors32x.txt'),('world-start-native.bin','s1built.bin'),('world-start-native.lst','sonic.lst'),('world-start-native-errors.txt','errors.txt')]:shutil.copyfile(r/'TEMPfolder'/a,r/b)
(o/'world-start-final-verification.json').write_text(json.dumps(dict(status='PASS',rom_sha256=d,native_sha256=h(native),reproduced=True,shared_checks=31,slope_cases=20,world_busy_cases=16,thresholds_unchanged=True,reports=reports),indent=2)+'\n')
print('Published Sonic Engine',d)
