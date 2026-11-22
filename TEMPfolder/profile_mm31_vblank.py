from pathlib import Path
import os,sys,json,ctypes as C,struct,re,bisect
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-unroll31.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-unroll31.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-unroll31-sh2.lst'))
import test_mm_32x as t
from test_ring_loss import RenderState
labels=[]
for l in t.LIST.read_text().splitlines():
 m=re.match(r'^([0-9A-F]{8})[^;]*?\b([A-Za-z_]\w*):',l)
 if m and not re.search(r'\bequ\b',l,re.I):labels.append((int(m[1],16),m[2]))
labels.sort();old=t.core;rows=[]
def core(*a,**kw):
 c=old(*a,**kw);run=c.run;ring=t.address('RingLoss');state=RenderState(c)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def wrapped(n):
  run(n)
  if n!=1 or len(rows)>=80:return
  if sum((c.word(x)<<16|c.word(x+2))==ring for x in range(0xd940,0xf500,74))<20:return
  assert c.dll.retro_serialize(buf,size);pc=struct.unpack_from('<I',buf.raw,81)[0];label=max((a for a in labels if a[0]<=pc),default=(0,'NONE'))
  rows.append(dict(frame=len(rows),native=c.word(0xfe04),vblank=c.byte(0xfe0f),routine=c.byte(0xf62a),present=state.sample()[0],pc=hex(pc),label=label[1],offset=pc-label[0]))
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
print(json.dumps(rows[:40],indent=2));Path('TEMPfolder/mm31-vblank-profile.json').write_text(json.dumps(rows,indent=2));os._exit(0)
