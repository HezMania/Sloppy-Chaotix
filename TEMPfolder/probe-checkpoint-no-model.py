import os,sys,re,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_checkpoint_32x as q
base=q.t.ROM;raw=bytearray(base.read_bytes());listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();a=int(re.search(r'^([0-9A-F]+)[^\n]*\bMars_CheckpointModel:',listing,re.M)[1],16);raw[a:a+4]=bytes.fromhex('74004e75')
struct.pack_into('>H',raw,0x18e,sum(struct.unpack('>'+str((len(raw)-512)//2)+'H',raw[512:]))&65535)
class R:
 def read_bytes(self):return bytes(raw)
q.t.ROM=R()
try:q.busy('auto',3,1,0,False)
except AssertionError as e:
 import traceback;traceback.print_exc()
sys.stdout.flush();os._exit(0)
