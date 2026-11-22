import sys,os,struct,shutil,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-sorted28';t.LIST=base.with_suffix('.lst');raw=base.with_suffix('.32x').read_bytes();b=bytearray(raw);struct.pack_into('>H',b,t.address('OscillateNumDo'),0x4e75);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);patched=root/'TEMPfolder/mm-oscillator-rts28.32x';patched.write_bytes(b)
for kind,rom in(('base',base.with_suffix('.32x')),('rts',patched)):
 t.ROM=rom;out=root/f'TEMPfolder/mm-oscillator-{kind}28';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 for mode in(1,3):
  try:print(kind,mode,t.busy('auto',0,mode,False,30,2),flush=True)
  except AssertionError as e:print(kind,mode,'RESULT',e,flush=True)
os._exit(0)
