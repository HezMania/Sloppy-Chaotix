import sys,os,struct,json
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'tools'))
os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/water-compositor13.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/water-compositor13.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/water-compositor13-sh2.lst'))
from test_mm_32x import core,long,address,pixels,rgb,blank
c=core('auto',1,1,2);c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742)
for a in range(0xd940,0xf500,74):blank(c,a)
code=struct.pack('>HIHI',0x4eb9,address('Sonic_Water'),0x4ef9,address('DisplaySprite'))
for i,v in enumerate(code):c.byte(0xf5c0+i,v)
for a,x,f in ((0xd000,2010,1),(0xd4a0,2074,1)):
 long(c,a,0xfffff5c0);c.word(a+16,x);c.word(a+20,1830);c.byte(a+0x22,f);c.byte(a+0x2a,2)
long(c,0xd4ea,address('DisplaySprite'))
c.word(0xd4fa,2074);c.word(0xd4fe,1830)
def advance():
 for _ in range(12):c.word(0xfe04,100);c.run(1)
def capture(name):
 advance();c.save_frame(str(root/('TEMPfolder/water-pixels-'+name+'.png')));return pixels(c)
c.word(0xf646,4000);dry=capture('dry')
c.byte(0xd022,0);c.byte(0xd4c2,0);hidden=capture('hidden')
c.byte(0xd022,1);c.byte(0xd4c2,1);c.word(0xf646,1838);wet=capture('split')
checks=above=below=0;bad=[]
for cy in range(40,132):
 for cx in range(120,266):
  if dry[cy][cx]==hidden[cy][cx]:continue
  v=dry[cy][cx];p=((v>>11)&31)|(((v>>6)&31)<<5)|((v&31)<<10)
  expected=v if cy<96 else rgb(p-((p>>2)&0x1ce7))
  if wet[cy][cx]!=expected:bad.append((cx,cy,hex(v),hex(wet[cy][cx]),hex(expected)))
  checks+=1;above+=cy<96;below+=cy>=96
print('PIXELS',checks,above,below,'bad',len(bad),bad[:12],flush=True)
