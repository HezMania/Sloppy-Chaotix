import sys,os,re,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
old=t.pixels;n=0
labels={x:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+x+':',Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text(),re.M)[1],16)&0x3ffff for x in('PackedFrame','Command','TailsCommands','DrawTarget')}
def pix(c):
 global n;n+=1;s=t.RenderState(c);s.sample();raw=s.buffer.raw;p=12
 while p+5<len(raw):
  k,l=struct.unpack_from('<BI',raw,p);p+=5
  if k==36:
   d=raw[p:p+l]
   def read(x):a=labels[x];return bytes(d[i^1]for i in range(a,a+16)).hex()
   print('SNAP',n,'P',[c.byte(0xd000+x)for x in(4,5,0x22,0x26,0x28,0x2a,0x2e)],'XY',c.word(0xd010),c.word(0xd014),'cam',c.word(0xf700),c.word(0xf704),'mode',c.word(0xff84),'F586',c.word(0xf586),'native',c.word(0xfe04),'pause',c.word(0xf63a),'debug',c.word(0xfe08),'GM',c.byte(0xf600),'present',s.sample()[0],'cpuPC',hex(struct.unpack_from('<I',raw,17+64)[0]),{x:read(x)for x in labels},flush=True);break
  p+=l
 return old(c)
t.pixels=pix
try:t.effects('pal',2)
except BaseException:
 import traceback;traceback.print_exc()
sys.stdout.flush();os._exit(0)


