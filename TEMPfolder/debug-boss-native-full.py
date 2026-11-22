import sys,ctypes as C,struct,os
sys.path.insert(0,'tools')
import test_spring2 as f
old=f.Native.call
def call(n,label,*a,**kw):
 try:return old(n,label,*a,**kw)
 except AssertionError:
  n.c.dll.retro_serialize_size.restype=C.c_size_t
  z=n.c.dll.retro_serialize_size();b=C.create_string_buffer(z);n.c.dll.retro_serialize(b,z)
  print('STALL',label,hex(struct.unpack_from('<I',b.raw,81)[0]),hex(n.c.word(0xA3D2)),hex(n.c.word(0xA3D0)),flush=True)
  n.c.run(30)
  print('AFTER',hex(n.c.word(0xA3D2)),hex(n.c.word(0xA3D0)),flush=True)
  raise
f.Native.call=call
import test_chaotix_boss_native as t
t.main()
sys.stdout.flush();os._exit(0)
