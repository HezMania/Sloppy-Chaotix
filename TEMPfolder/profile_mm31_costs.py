import sys,os,struct,subprocess,concurrent.futures
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-unroll31.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-unroll31.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-unroll31-sh2.lst'))
import test_mm_32x as t
raw=t.ROM.read_bytes()
items=['MM_AnimateEarly','BuildCollisionCandidates','MM_Obj220','MM_Obj254','MM_Obj0E0','MM_Obj1DC','Mars_QueueLostRing','BuildSprites','PaletteCycle','RunPLC','SignpostArtLoad']
for label in items:
 b=bytearray(raw);struct.pack_into('>H',b,t.address(label),0x4e75);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);Path('TEMPfolder/mm31-probe-'+label+'.32x').write_bytes(b)
def run(label):
 env=os.environ.copy();env['MM_TEST_ROM']=str(r/('TEMPfolder/mm31-probe-'+label+'.32x'))
 p=subprocess.run([sys.executable,'tools/test_mm_32x.py','busy-auto','1','1','30','0'],env=env,capture_output=True,text=True);Path('TEMPfolder/mm31-probe-'+label+'.log').write_text(p.stdout+p.stderr)
 import re
 m=re.search(r"'gameplay_updates': (\d+)",p.stdout+p.stderr);print(label,m[1]if m else p.stdout[-500:],flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:list(p.map(run,items))
