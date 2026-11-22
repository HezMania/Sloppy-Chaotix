import concurrent.futures,subprocess,json,sys
from pathlib import Path
cases=[['auto'],['pal']]+[['children-'+r,str(m)] for r in ('auto','pal') for m in (1,3)]+[[kind+'-'+r,str(a),str(m)]+(['2'] if kind=='perf' else []) for kind in ('placed','placed-live','perf') for r in ('auto','pal') for a in range(1,6) for m in (1,3)]
def run(args):
 p=subprocess.run([sys.executable,'tools/test_ssz_32x.py',*args],capture_output=True,text=True)
 report=next((json.loads(x[7:]) for x in p.stdout.splitlines() if x.startswith('REPORT ')),None)
 row=dict(case=args,passed=p.returncode==0,report=report)
 if p.returncode:row['error']=(p.stdout+p.stderr)[-2500:]
 print(json.dumps(dict(case=args,passed=row['passed'],metrics={k:report[k] for k in ('gameplay_updates','presented_frames','longest_renderer_hold') if report and k in report})),flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(run,cases))
Path('32x/generated/test-ssz-renderer-final.json').write_text(json.dumps(rows,indent=2)+'\n')
print('TOTAL',len(rows),'PASS',sum(r['passed'] for r in rows),flush=True)
sys.exit(not all(r['passed'] for r in rows))
