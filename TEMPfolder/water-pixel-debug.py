import sys,os,struct,json
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'tools'))
os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/water-compositor13.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/water-compositor13.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/water-compositor13-sh2.lst'))
from test_mm_32x import core,long,address,pixels,rgb,blank
from test_mm_water import chunks
from test_ring_loss import RenderState
import re
shader=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',shader,re.M)[1],16)&0x3ffff for n in ('Command','TailsCommands','BGTexture','WaterActive')}
c=core('auto',1,1,2);c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742)
for a in range(0xd940,0xf500,74):blank(c,a)
code=struct.pack('>HIHI',0x4eb9,address('Sonic_Water'),0x4ef9,address('DisplaySprite'))
for i,v in enumerate(code):c.byte(0xf5c0+i,v)
for a,x,f in ((0xd000,2010,1),(0xd4a0,2074,0x56)):
 long(c,a,0xfffff5c0);c.word(a+16,x);c.word(a+20,1830);c.byte(a+0x22,f);c.byte(a+0x2a,2)
def advance():
 for _ in range(12):c.word(0xfe04,100);c.run(1)
def capture(name):
 advance()
 state=RenderState(c);cs=chunks(state);rr=cs[36];ram=bytearray(len(rr));ram[::2]=rr[1::2];ram[1::2]=rr[::2]
 print(name,state.sample()[0],[(k,ram[v:v+16].hex())for k,v in labels.items()],[(hex(a),c.byte(a+0x22),c.byte(a+0x2a),c.word(a+0x14))for a in (0xd000,0xd4a0)],flush=True)
 c.save_frame(str(root/('TEMPfolder/water-pixels-'+name+'.png')));return pixels(c)
c.word(0xf646,4000);dry=capture('dry')
c.byte(0xd022,0);c.byte(0xd4c2,0);hidden=capture('hidden')
c.byte(0xd022,1);c.byte(0xd4c2,0x56);c.word(0xf646,1838);wet=capture('split')
checks=above=below=0;bad=[]
for cy in range(40,132):
 for cx in range(120,266):
  if dry[cy][cx]==hidden[cy][cx]:continue
  v=dry[cy][cx];p=((v>>11)&31)|(((v>>6)&31)<<5)|((v&31)<<10)
  expected=v if cy<96 else rgb(p-((p>>2)&0x1ce7))
  if wet[cy][cx]!=expected:bad.append((cx,cy,hex(v),hex(wet[cy][cx]),hex(expected)))
  checks+=1;above+=cy<96;below+=cy>=96
print('PIXELS',checks,above,below,'bad',len(bad),bad[:12],flush=True)
