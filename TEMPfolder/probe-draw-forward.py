import sys,struct,hashlib
from pathlib import Path
sys.path.insert(0,str(Path('tools').resolve()))
import test_boss_encounter_entry as e
from test_egg_barrier import state_chunks
saved=[];real=e.RenderState
def wrap(c):
 s=real(c);saved.append(s);return s
e.RenderState=wrap
try:e.scenario(2,1,120)
except AssertionError:
 s=saved[0];c=s.core
 for n in range(12):
  c.run(1);d=state_chunks(c)
  raw=d[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];print('HASH',hashlib.sha256(ram[0x2d9b4:0x2dcb4]).hexdigest()[:12],hashlib.sha256(ram[0x3d5d8:0x3da18]).hexdigest()[:12],hex(struct.unpack_from('>I',ram,0x2e900)[0]),flush=True);print('FORWARD',n,s.sample()[0],[(k,hex(struct.unpack_from('<I',d[k],64)[0]),*[hex(struct.unpack_from('<I',d[k],r*4)[0])for r in(2,7,8,11,15)])for k in(26,29)],flush=True)
import os;sys.stdout.flush();os._exit(0)

