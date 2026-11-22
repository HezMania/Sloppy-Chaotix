import os,sys,inspect,struct,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-unroll31';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();b=bytearray(raw);struct.pack_into('>H',b,t.address('MM_FindWallDual'),0x4e75);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);fn=root/'TEMPfolder/mm-wall-rts-fixedburst31.32x';fn.write_bytes(b)
src=inspect.getsource(t.busy).replace('def busy(','def busy_fixedburst(',1);needle='c.word(burst+16,c.word(0xd010))';assert src.count(needle)==1;src=src.replace(needle,'c.word(burst+16,2069)');exec(src,t.__dict__)
for kind,rom in(('base',base.with_suffix('.32x')),('wallrts',fn)):
 t.ROM=rom;out=root/f'TEMPfolder/mm-wall-rts-fixedburst-{kind}31';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for mode in(1,3):
  try:print(kind,mode,t.busy_fixedburst('auto',0,mode,False,30,0),flush=True)
  except AssertionError as e:print(kind,mode,'RESULT',e,flush=True)
os._exit(0)

