import sys,struct,os
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
b=bytearray(t.ROM.read_bytes());struct.pack_into('>H',b,t.address('Mars_WaitQueued'),0x4e75);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535)
p=Path('TEMPfolder/aa-nowait-candidate.32x');p.write_bytes(b);t.ROM=p
for act in(0,4):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
