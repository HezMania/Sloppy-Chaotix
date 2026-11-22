import sys,ctypes as C,struct,os
sys.path.insert(0,'tools')
import test_spring2 as f
n=f.Native('auto',executor_address=0xA600)
n.c.byte(0xFF8D,6)
try:n.call('CB_InitCameraMetadata')
except AssertionError:
 n.c.dll.retro_serialize_size.restype=C.c_size_t
 z=n.c.dll.retro_serialize_size();b=C.create_string_buffer(z);n.c.dll.retro_serialize(b,z)
 print(hex(struct.unpack_from('<I',b.raw,81)[0]),hex(n.c.word(0xA3D2)),hex(n.c.word(0xA3D0)),flush=True)
 n.c.run(30)
 print(hex(n.c.word(0xA3D2)),hex(n.c.word(0xA3D0)),flush=True)
sys.stdout.flush();os._exit(0)
