import sys,os,ctypes as C,struct
from pathlib import Path
r=Path.cwd();sys.path.insert(0,str(r/'tools'));import test_world_32x as w
c=w.core('auto');c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);p=12
while p+5<n:
 k,l=struct.unpack_from('<BI',b.raw,p);p+=5
 if not l:break
 print(k,l)
 p+=l
