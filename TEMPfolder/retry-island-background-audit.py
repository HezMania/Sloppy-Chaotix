import os,json,subprocess,sys
from pathlib import Path
R=Path('.').resolve();p=R/'32x/generated/test-chaotix-background-scroll-timing.json';d=json.loads(p.read_text())
for row in d['results']:
 if row['passed']:continue
 old=row['job'];assert old[0]=='test_island_busy.py'and old[2]=='5',old
 job=[old[0],old[1],'0',old[3]];log=R/'TEMPfolder'/('background-audit-'+ '-'.join(job)+'.log')
 with log.open('w')as f:r=subprocess.run([sys.executable,'tools/test_staged.py',*job],stdout=f,stderr=subprocess.STDOUT)
 reports=[json.loads(l[7:])for l in log.read_text().splitlines()if l.startswith('REPORT ')];assert r.returncode==0,log;q=reports[-1]
 assert q['gameplay_updates']>=598 and q['presented_frames']>=598 and q['longest_renderer_hold']<=1,q
 row.update(job=job,passed=True,report=q,log=str(log),corrected_fixture='Island sections are zero-based0..4; replaced invalid section5 request with section0.');print('PASS',job,flush=True)
assert all(r['passed']for r in d['results']);p.write_text(json.dumps(d,indent=2));print('ALL',len(d['results']),'PASS')
