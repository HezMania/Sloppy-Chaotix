"""Unmodified retail-code NTSC CTTZ cadence probe; source timing target unchanged."""
import ctypes as C,struct,json,hashlib,re,os
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1];ref=R.parent/'chaotix-master';rom=(ref/'out/chaotix.32x').read_bytes()
class Options(dict):
 def __setitem__(self,k,v):
  if k==b'picodrive_region':v=b'US'
  if k in(b'picodrive_overclk68k',b'picodrive_frameskip'):v=b'disabled'
  super().__setitem__(k,v)
class Core(em.Core):
 def __setattr__(self,k,v):super().__setattr__(k,Options()if k=='options'else v)
class Geo(C.Structure):_fields_=[('base_width',C.c_uint),('base_height',C.c_uint),('max_width',C.c_uint),('max_height',C.c_uint),('aspect',C.c_float)]
class Timing(C.Structure):_fields_=[('fps',C.c_double),('sample_rate',C.c_double)]
class AV(C.Structure):_fields_=[('geometry',Geo),('timing',Timing)]
em.test_rom=lambda:rom;c=Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(1000)
av=AV();c.dll.retro_get_system_av_info(C.byref(av));print('REGION',c.dll.retro_get_region(),av.timing.fps,c.options,flush=True)
for a,v in((0xdff2,3),(0xdff4,5),(0xdff6,2),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18),(0xdfe0,0)):c.word(a,v)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);c.dll.retro_serialize(buf,n);s=bytearray(buf.raw)
listing=(ref/'out/chaotix.lst').read_text(errors='replace');loop=int(re.search(r'^([0-9A-F]+)[^\n]*\bGameLoop:',listing,re.M)[1],16)
struct.pack_into('<I',s,81,loop);struct.pack_into('<I',s,85,0x2300)
c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),n)
c.run(240)
def pools():
 out=[]
 for head in(0xe028,0xe02a,0xe02c,0xe02e):
  p=c.word(head);seen=set()
  while p and p not in seen and len(seen)<128:
   seen.add(p);out.append((head,p,c.word(p+6),c.word(p+0x24),c.word(p+8),c.word(p+12)));p=c.word(p)
 return out
print('LOADED',c.word(0xdff2),c.word(0xdff4),c.word(0xdfde),hex(c.word(0xe034)),hex(c.word(0xe036)),pools()[:5],flush=True)
for ca in(0xc1de,0xc1e0,0xdfe8,0xdfec):c.word(ca,0x9e0)
for ca in(0xc1ee,0xc1f0,0xdfea,0xdfee):c.word(ca,0x210)
records=(ref/'src/stages/techno_tower/Objects (5, Day).bin').read_bytes()
first=next(i for i in range(len(records)//8)if struct.unpack_from('>H',records,i*8)[0]>=0x940)
c.byte(0xe0a0,first)
for f in range(2400):
 for ptr in(c.word(0xe034),c.word(0xe036)):
  if ptr:
   c.word(ptr+0x30,120)
   if f<5:
    dx=(0xa80-c.word(ptr+8))<<16;dy=(0x290-c.word(ptr+12))<<16
    q=c.word(ptr+0x3a);r=c.word(q+0x2a)
    for part in(ptr,q,r):
     for off,delta in((8,dx),(12,dy)):
      value=((c.word(part+off)<<16)|c.word(part+off+2))+delta
      c.word(part+off,value>>16);c.word(part+off+2,value)
    for off in(0x18,0x1a,0x1c,0x1e,0x2c,0x28):c.word(ptr+off,0)
    c.byte(ptr+7,2);c.byte(ptr+0x25,c.byte(ptr+0x25)|0x41);c.byte(ptr+0x24,c.byte(ptr+0x24)|0x24)
 c.run(1)
 if f<5:print('PLAYERS',f,[(hex(p),hex(c.word(p+6)),c.word(p+8),c.word(p+12))for p in(c.word(0xe034),c.word(0xe036))],flush=True)
 if f%120==0:print('TRACE',f,c.word(0xe004),c.word(0xe006),[c.word(a)for a in(0xc1de,0xc1ee,0xdfe8,0xdfea)],[(hex(p),hex(k),hex(state),x,y)for h,p,k,state,x,y in pools()if k in(0x110,0x58,0x274)],flush=True)
c.dll.retro_serialize(buf,n);(R/'TEMPfolder/reference-cttz-boss-stage5.state').write_bytes(buf.raw)
c.save_frame(str(R/'TEMPfolder/reference-cttz-boss-stage5.png'));print('SAVED',flush=True);os._exit(0)
