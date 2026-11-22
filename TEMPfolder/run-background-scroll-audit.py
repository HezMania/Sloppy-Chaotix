import os,sys,subprocess,concurrent.futures,json
from pathlib import Path
R=Path('.').resolve();jobs=[['test_chaotix_background_entry.py',z,'scroll']for z in('bbz','ssz','mm','cttz','isl','world')]
def run(job):
 p=R/'TEMPfolder'/('bg-audit-scroll-'+job[1]+'.log')
 with p.open('w')as f:r=subprocess.run([sys.executable,'tools/'+job[0],*job[1:]],stdout=f,stderr=subprocess.STDOUT)
 print(job[1],r.returncode,flush=True);return dict(job=job,passed=r.returncode==0,log=str(p))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:r=list(p.map(run,jobs))
(R/'32x/generated/background-audit-scroll-jobs.json').write_text(json.dumps(r,indent=2))
