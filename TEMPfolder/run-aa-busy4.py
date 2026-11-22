import os,subprocess,concurrent.futures,json,sys
from pathlib import Path
root=Path.cwd();os.environ['AA_TEST_ROM']=str(root/'TEMPfolder/aa-engine4.32x');os.environ['ENGINE_TEST_LISTING']=str(root/'TEMPfolder/aa-engine4.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(root/'TEMPfolder/aa-engine4-sh2.lst')
cases=[(region,act,mode,warm) for region in('auto','pal') for act in range(1,6) for mode in(1,3) for warm in(30,180)]
def run(case):
 region,act,mode,warm=case;r=subprocess.run([sys.executable,'tools/test_aa_32x.py','busy-'+region,str(act),str(mode),'fade',str(warm)],capture_output=True,text=True)
 (root/'TEMPfolder'/f'aa4-busy-{region}-{act}-{mode}-{warm}.log').write_text(r.stdout+r.stderr)
 p=root/'32x/generated'/f'test-aa-busy-{region}-level{act}-mode{mode}-fade'+Path('') if False else root/'32x/generated'/f'test-aa-busy-{region}-level{act}-mode{mode}-fade{"-warm"+str(warm) if warm!=30 else ""}.json'
 d=json.loads(p.read_text());d['test_exit_code']=r.returncode
 print(case,d['gameplay_updates'],d['presented_frames'],d['longest_renderer_hold'],d['first64_updates'],'EXIT',r.returncode,flush=True);return d
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(run,cases))
(root/'32x/generated/test-aa-stage4-busy.json').write_text(json.dumps(results,indent=2)+'\n')
