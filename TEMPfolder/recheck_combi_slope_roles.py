import json,subprocess,os,sys
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env['ENGINE_TEST_ROM']=str(r/'sonic-engine.32x');env['ENGINE_TEST_LISTING']=str(r/'sonic32x.lst')
for c,k in [(i,'solo')for i in range(1,7)]+[(i,'pair')for i in range(1,4)]:
 f=r/f'32x/generated/test-combi-ntsc-0-{c}-{k}-0.json';d=json.loads(f.read_text())
 if all('leader_render_tag'in p for p in d['phases']if 'slopes'in p['name']):continue
 p=subprocess.run([sys.executable,'tools/test_combi_ntsc.py',str(c),'0','0',k],env=env,capture_output=True,text=True)
 (r/f'32x/generated/combi-ntsc-{c}-0-0-{k}.log').write_text(p.stdout+p.stderr)
 print('PASS strengthened slope roles'if not p.returncode else'FAIL',c,k,flush=True)
 if p.returncode:print(p.stdout,p.stderr);raise SystemExit(1)
