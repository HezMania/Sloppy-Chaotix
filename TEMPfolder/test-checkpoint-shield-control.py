import sys,inspect,os
sys.path.insert(0,'tools');import test_checkpoint_32x as q
src=inspect.getsource(q.busy).replace('c.word(p+16,c.word(0xf700)+224)','c.word(p+16,c.word(0xf700)-256)');exec(src,q.__dict__)
try:q.busy('auto',1,1,0,True)
except AssertionError as e:print('CONTROL',e)
sys.stdout.flush();os._exit(0)
