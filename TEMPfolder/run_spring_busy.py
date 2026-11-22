import os,sys,hashlib,json,subprocess
from pathlib import Path
R=Path.cwd();prefix=Path(sys.argv[1]);rom=prefix.with_suffix('.32x');h=hashlib.sha256(rom.read_bytes()).hexdigest();env=dict(os.environ,ENGINE_TEST_ROM=str(rom.resolve()),ENGINE_TEST_LISTING=str(prefix.with_suffix('.lst').resolve()),ENGINE_TEST_SH2_LISTING=str((prefix.parent/(prefix.name+'-sh2.lst')).resolve()));rows=[]
jobs=[('auto',zone,mode,site,0)for zone in range(8)for mode in (1,3)for site in ('resident','launch')]+[('auto',0,mode,'launch',1)for mode in(1,3)]
for region,zone,mode,site,facing in jobs:
 env['SPRING_TEST_FACING']=str(facing)
 log=R/f'TEMPfolder/{prefix.name}-busy-{region}-{zone}-{mode}-{site}-{facing}.log'
 with log.open('w')as out:res=subprocess.run([sys.executable,str(R/'tools/test_spring2_busy.py'),region,str(zone),str(mode),site],env=env,stdout=out,stderr=subprocess.STDOUT)
 report=R/f"32x/generated/test-spring2-busy-{region}-{zone}-{mode}-{site}{'-left' if facing else ''}.json";d=json.loads(report.read_text());assert d['rom_sha256']==h
 rows.append(dict(region=region,zone=zone,mode=mode,site=site,facing=facing,returncode=res.returncode,report=str(report.relative_to(R)),report_sha256=hashlib.sha256(report.read_bytes()).hexdigest(),log=str(log)));print(region,zone,mode,site,res.returncode,d['gameplay_updates'],d['presented_frames'],d['longest_renderer_hold'],d['submitted_both_visible'],d['decoded_both_visible'],flush=True)
 (R/f'32x/generated/{prefix.name}-busy-matrix.json').write_text(json.dumps(dict(passed=all(x['returncode']==0 for x in rows),rom_sha256=h,cases=rows),indent=2)+'\n')
print('BUSY DONE',len(rows),sum(x['returncode']==0 for x in rows),h,flush=True)
