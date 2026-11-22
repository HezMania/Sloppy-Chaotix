import os,sys,traceback
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/spring2-release6.32x';os.environ['MM_TEST_ROM']=str(rom);os.environ['ENGINE_TEST_LISTING']=str(rom.with_suffix('.lst'));sys.path.insert(0,str(r/'tools'))
import test_mm_objects as t
try:t.scenario('pal')
except BaseException as e:
 tb=e.__traceback__
 while tb and 'c'not in tb.tb_frame.f_locals:tb=tb.tb_next
 c=tb.tb_frame.f_locals['c'];print('FAIL',repr(e),flush=True)
 print({hex(a):c.word(a)for a in(0xfe10,0xfe02,0xf600,0xf76c,0xf76e,0xf770,0xf774,0xd010,0xd014)},flush=True)
 counts={}
 for a in range(0xd940,0xf500,74):
  code=c.word(a)<<16|c.word(a+2)
  if code:counts[hex(code)]=counts.get(hex(code),0)+1
 print(counts,flush=True)
 c.run(120);print('LATERZONE',hex(c.word(0xfe10)),'HULLS',sum((c.word(a)<<16|c.word(a+2))==t.address('MM_Obj254')for a in range(0xd940,0xf500,74)),flush=True)
os._exit(0)
