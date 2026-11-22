import concurrent.futures,subprocess,os,json
from pathlib import Path
env=os.environ.copy();env.update(AA_TEST_ROM='TEMPfolder/aa-engine13.32x',ENGINE_TEST_LISTING='TEMPfolder/aa-engine13.lst',ENGINE_TEST_SH2_LISTING='TEMPfolder/aa-engine13-sh2.lst')
def run(case):
 act,mode=case;p=subprocess.run(['python','tools/test_aa_32x.py','busy-auto',str(act),str(mode),'fade'],capture_output=True,text=True,env=env);Path(f'TEMPfolder/aa13-busy-{act}-{mode}.log').write_text(p.stdout+p.stderr);r=json.loads(Path(f'32x/generated/test-aa-busy-auto-level{act}-mode{mode}-fade.json').read_text());print(act,mode,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True);return r
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:r=list(pool.map(run,[(a,m) for a in range(1,6) for m in(1,3)]))
Path('32x/generated/test-aa-stage13-timing.json').write_text(json.dumps(r,indent=2))
