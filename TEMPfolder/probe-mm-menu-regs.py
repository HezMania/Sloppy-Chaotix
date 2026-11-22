import os,sys,ctypes as C,struct
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-integrated7.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integrated7.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-integrated7-sh2.lst'))
import test_mm_32x as t
c=t.core('auto');c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
def chunk32():
 assert c.dll.retro_serialize(buf,n);p=12
 while p+5<n:
  k,z=struct.unpack_from('<BI',buf.raw,p);p+=5
  if k==32:return buf.raw[p:p+z]
  p+=z
m=chunk32();c.byte(0xf600,4);c.word(0xfe02,0);c.run(480);a=chunk32();print([(hex(i),hex(int.from_bytes(m[i:i+2],'little')),hex(int.from_bytes(a[i:i+2],'little')))for i in range(0,len(m),2)if m[i:i+2]!=a[i:i+2]])
