import sys,os
sys.path.insert(0,'tools');import test_mm_32x as t
Orig=t.em.Core
class Core(Orig):
 def __init__(self,*a,**kw):super().__init__(*a,**kw);self.tick=0;self.old=None
 def run(self,n):
  for _ in range(n):
   super().run(1);self.tick+=1;v=self.word(0xf77a)
   if v!=self.old:
    print('COUNT',self.tick,hex(v),'zone',hex(self.word(0xfe10)),'native',self.word(0xfe04),'P',self.word(0xd010),self.word(0xd014),flush=True);self.old=v
t.em.Core=Core
try:t.effects('pal',2)
except BaseException:
 import traceback;traceback.print_exc()
sys.stdout.flush();os._exit(0)
