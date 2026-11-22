import subprocess,os,sys,json,hashlib
from pathlib import Path
r=Path.cwd();env=os.environ.copy();env['WORLD_TEST_ROM']=str(r/'TEMPfolder/combi-seamless-muted.32x');env['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/combi-seamless-muted.lst')
slots=[0x83,0x84,0x85,0x86,0x89,0x8b,0x8d,0x94,0x95,0x96,0x97,0x9a];cases=[]
for slot in slots:
 p=subprocess.run([sys.executable,'tools/test_music_scratch.py',f'{slot:02X}'],env=env,capture_output=True,text=True)
 (r/f'32x/generated/music-scratch-{slot:02X}.log').write_text(p.stdout+p.stderr)
 cases.append(dict(slot=f'{slot:02X}',passed=p.returncode==0))
 print('PASS'if not p.returncode else'FAIL',f'{slot:02X}',flush=True)
 if p.returncode:print(p.stdout,p.stderr,flush=True)
(r/'32x/generated/music-scratch-matrix.json').write_text(json.dumps(dict(cases=cases,passed=all(x['passed']for x in cases),rom_sha256=hashlib.sha256(Path(env['WORLD_TEST_ROM']).read_bytes()).hexdigest()),indent=2)+'\n')
assert all(x['passed']for x in cases)
