import os,sys,inspect,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.ROM=root/'TEMPfolder/mm-unroll31.32x';t.LIST=root/'TEMPfolder/mm-unroll31.lst';s=inspect.getsource(t.busy).replace('def busy(','def busy_trace(',1);needle='c.word(burst+16,c.word(0xd010))';s=s.replace(needle,"print('ORIGINAL_BIRTH',c.word(0xd010),c.word(0xd012),c.word(0xd014),c.word(0xd016),c.word(0xf700),c.word(0xf704),'slot',hex(burst),flush=True);"+needle);exec(s,t.__dict__);out=root/'TEMPfolder/mm-original-burst-trace31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
for mode in(1,3):
 try:print(t.busy_trace('auto',0,mode,False,30,0),flush=True)
 except AssertionError as e:print('RESULT',e,flush=True)
os._exit(0)
