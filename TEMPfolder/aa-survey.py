import sys,os,json
sys.path.insert(0,'tools')
from test_aa_32x import *
c=core('auto',1,int(sys.argv[1]));act=int(sys.argv[1]);sites=((514,3276),(960,1592),(748,636),(232,832),(984,1256));cx,cy=sites[act]
c.byte(0xf744,0);c.word(0xf700,cx);c.word(0xf704,cy)
for p in(0xd000,0xd4a0):
 c.word(p+16,cx+160);c.word(p+20,cy+80);c.word(p+24,0);c.word(p+26,0);c.word(p+28,0);c.word(p+52,120);c.byte(p+42,2)
for n in range(6):
 c.run(30);print(n,[c.word(a) for a in(0xd010,0xd014,0xf700,0xf704)],c.byte(0xd005),flush=True)
os._exit(0)
