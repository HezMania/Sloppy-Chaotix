import sys,os,json
sys.path.insert(0,'tools');import test_aa_32x as t
c=t.core('auto');print('WIDTHS',[c.word(0x8000+i) for i in range(0,8,2)],flush=True);print('BGPTRS',[hex(c.word(0x800a+i*4)) for i in range(32)],flush=True);os._exit(0)
