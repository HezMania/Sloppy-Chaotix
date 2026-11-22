import os,sys,json,subprocess,concurrent.futures,hashlib
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/water-compositor27.32x';env=os.environ.copy();env.update(ENGINE_TEST_ROM=str(rom),MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(rom.with_suffix('.lst')),ENGINE_TEST_SH2_LISTING=str(rom.with_name(rom.stem+'-sh2.lst')))
p=r/'32x/generated/test-water27-suite.json';d=json.loads(p.read_text())
rows=[v for v in d['results']if v['job'][0]=='test_water_object_pixels.py']
def run(row):
 with open(row['log'],'w')as out:ret=subprocess.run([sys.executable,'tools/'+row['job'][0],*row['job'][1:]],env=env,stdout=out,stderr=subprocess.STDOUT)
 row['passed']=ret.returncode==0;row['source_oracle_sha256']=hashlib.sha256((r/'tools/test_water_object_pixels.py').read_bytes()).hexdigest();print('PASS'if row['passed']else'FAIL',row['job'],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(run,rows))
p.write_text(json.dumps(d,indent=2));assert all(v['passed']for v in d['results'])
print('ALL',len(d['results']),'PASS')
