import sys,os,re,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
saved=[];orig=t.core
def core(*a,**kw):c=orig(*a,**kw);saved.append(c);return c
t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError as e:print('timing',e)
c=saved[0];state=t.RenderState(c);state.sample();raw=state.buffer.raw;off=12
lst=Path('TEMPfolder/ring-span-sh2.lst').read_text();bg=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',lst,re.M)[1],16)&0x3ffff
k=Path('TEMPfolder/ring-span-kernel.lst').read_text();co=int(re.search(r'^([0-9A-F]+)[^\n]*\bRingSpanCount:',k,re.M)[1],16)
while off+5<len(raw):
 kind,n=struct.unpack_from('<BI',raw,off);off+=5
 if kind==36:
  d=raw[off:off+n];a=bg+22428+co;count=int.from_bytes(bytes((d[a+1],d[a],d[a+3],d[a+2])),'big');print('RING_SPAN_EXECUTED_CALLS',count);break
 off+=n
sys.stdout.flush();os._exit(0)
