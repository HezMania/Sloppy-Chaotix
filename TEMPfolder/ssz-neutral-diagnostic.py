import sys,os,json
sys.path.insert(0,'tools')
from test_ssz_32x import core,RenderState,OUT
c=core('auto');s=RenderState(c)
rows=[]
for act in range(5):
 c.word(0xff84,1);c.word(0xff90,0);c.word(0xfe10,0x300+act);c.word(0xfe02,1);c.run(600)
 first=previous=s.sample()[0];start=c.word(0xfe04);hold=longest=0;stalls=[]
 for f in range(600):
  c.run(1);n,models=s.sample();hold=hold+1 if n==previous else 0;longest=max(longest,hold);previous=n
  if hold>1:stalls.append((f,models))
 row=dict(act=act+1,updates=(c.word(0xfe04)-start)&65535,presented=previous-first,longest=longest,stalls=stalls[:5]);rows.append(row);print(row,flush=True)
(OUT/'ssz-neutral-diagnostic.json').write_text(json.dumps(rows,indent=2));os._exit(0)
