import os,sys,traceback
sys.path.insert(0,'tools');import test_mm_32x as t
old=t.core
def core(*a,**k):
 c=old(*a,**k);run=c.run;count=0
 def timed(n):
  nonlocal count
  if n==1:
   count+=1
   if count==31:c.byte(0xf5bf,1)
  return run(n)
 c.run=timed;return c
t.core=core
try:print(t.busy('auto',0,1,False,30,2))
except BaseException:traceback.print_exc()
os._exit(0)
