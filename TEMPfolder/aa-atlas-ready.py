import sys,os
sys.path.insert(0,'tools');import test_aa_32x as t
c=t.core('auto',1);print('Atlas',c.byte(0xff9f),flush=True);os._exit(0)
