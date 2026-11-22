import sys,os,struct,json,re
from pathlib import Path
sys.path.insert(0,'tools');import test_egg_barrier as t
b=bytearray(t.ROM.read_bytes());ls=Path('32x/generated/egg-kernel.lst').read_text();pos=lambda n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',ls,re.M)[1],16)
base=0x3c0000+json.loads(Path('32x/generated/egg-render-source.json').read_text())['kernel_offset'];a=pos('KFillSpan');dest=pos('KReturn');struct.pack_into('>2H',b,base+a,0xa000|((dest-a-4)//2&0xfff),9)
b[0x18e:0x190]=(sum(int.from_bytes(b[i:i+2],'big')for i in range(512,len(b),2))&65535).to_bytes(2,'big');p=Path('TEMPfolder/egg-diag.32x');p.write_bytes(b);t.ROM=p
try:t.busy(1)
except AssertionError as e:print(repr(e))
sys.stdout.flush();os._exit(0)
