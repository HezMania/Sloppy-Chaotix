import os,sys,json,subprocess,hashlib
from pathlib import Path
r=Path(__file__).resolve().parents[1];os.chdir(r);out=[]
for act,index in [(0,0),(1,0),(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)]:
 for mode in (0,1,3):
  p=subprocess.run([sys.executable,'tools/test_mm_ship_alignment.py',str(act),str(mode),str(index)],capture_output=True,text=True)
  (r/f'TEMPfolder/mm-ship-trip-{act}-{index}-{mode}.txt').write_text(p.stdout+p.stderr)
  print('PASS'if not p.returncode else'FAIL',act,index,mode,flush=True)
  if p.returncode:print(p.stdout,p.stderr,flush=True);raise SystemExit(1)
  row=json.loads(next(line for line in p.stdout.splitlines()if line.startswith('{')));out.append(row)
proof=dict(passed=True,cases=out,case_count=len(out),rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),timing_not_selected=True)
(r/'32x/generated/mm-ship-alignment-matrix.json').write_text(json.dumps(proof,indent=2)+'\n')
