import sys,os,json,struct,re
sys.path.insert(0,'tools')
from test_knuckles import boot
from test_ring_loss import RenderState
c,_=boot();state=RenderState(c);state.sample();raw=state.buffer.raw;at=12
while at+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,at);at+=5
 if k==38:
  p=struct.unpack_from('<256H',raw,at);b=json.load(open('32x/generated/knuckles-bank.json'));print([(i,hex(p[j]),hex(b['rgb555'][i]))for i,j in enumerate(b['palette_indices'])])
 at+=n
