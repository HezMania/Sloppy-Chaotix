import os,sys,re,json,traceback
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'tools'));import test_ring_loss as t
s=Path('TEMPfolder/ssz-ring-check.lst').read_text()
def address(label):
 m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',s,re.M);assert m,label
 eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1] if eq else m[1],16)
t.address=address;blob=Path('TEMPfolder/ssz-ring-check.32x').read_bytes();Core=t.emulator.Core
class InstrumentedCore(Core):
 def __init__(self,*args,**kwargs):t.emulator.test_rom=lambda:blob;super().__init__(*args,**kwargs)
t.emulator.Core=InstrumentedCore
try:print(json.dumps(t.scenario(sys.argv[1] if len(sys.argv)>1 else 'auto',int(sys.argv[2]) if len(sys.argv)>2 else 1)),flush=True);os._exit(0)
except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
