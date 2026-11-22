import sys,os
sys.path.insert(0,'tools');import test_mm_32x as t
s=open('tools/test_mm_32x.py').read();a=s.index('def core(');b=s.index('\ndef scenario(',a);text=s[a:b].replace('c.word(0xff8e,time);c.word(0xfe10,0x500+act)','c.byte(0xf76c,0);c.word(0xff8e,time);c.word(0xfe10,0x500+act)');exec(text,t.__dict__)
try:print('RESULT',t.effects('pal',2))
except BaseException:
 import traceback;traceback.print_exc()
sys.stdout.flush();os._exit(0)
