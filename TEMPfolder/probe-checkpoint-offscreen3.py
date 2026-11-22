import os,sys,inspect
sys.path.insert(0,'tools');import test_checkpoint_32x as q
src=inspect.getsource(q.busy).replace('c.word(p+16,c.word(0xf700)+224)','c.word(p+16,c.word(0xf700)-256)');exec(src,q.__dict__)
try:q.busy('auto',3,1,0,False)
except AssertionError as e:print('OFFSCREEN',e)
sys.stdout.flush();os._exit(0)
