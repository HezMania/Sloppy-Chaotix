import sys,os
sys.path.insert(0,'tools');import test_mm_32x as t
old=t.RenderState
class R(old):
 def __init__(self,c):super().__init__(c);self.c=c;self.n=0
 def sample(self):
  if self.n<12:print(self.n,[(self.c.word(a+16),self.c.word(a+20),self.c.byte(a+30)) for a in (0xd000,0xd4a0)],flush=True)
  self.n+=1;return super().sample()
t.RenderState=R
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
os._exit(0)
