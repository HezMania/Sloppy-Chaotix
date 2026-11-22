import ctypes as C,sys,struct,re,json,os
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
r=Path.cwd();ref=r.parent/'chaotix-master';rom=(ref/'out/chaotix.32x').read_bytes();listing=(ref/'out/chaotix.lst').read_text(errors='replace')
loop=int(re.search(r'^([0-9A-F]{8})[^\n]*\bGameLoop:',listing,re.M)[1],16)
em.test_rom=lambda:rom;c=em.Core(r/'tools/32x/picodrive_libretro.dll');c.run(1000)
for address,value in [(0xdff2,0),(0xdff4,6),(0xdff6,2),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18),(0xdfe0,0)]:c.word(address,value)
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();b=C.create_string_buffer(size);c.dll.retro_serialize(b,size);state=bytearray(b.raw);struct.pack_into('<I',state,81,loop);struct.pack_into('<I',state,85,0x2300);c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size)
for n in range(12):
 c.run(120);print(n,c.word(0xdfde),c.word(0xdfe0),'cam',c.word(0xdfe8),c.word(0xdfea),'head',hex(c.word(0xe02c)),'music',hex(c.byte(0xfcfc)),flush=True)
c.save_frame(str(r/'TEMPfolder/boss-reference-bbz6.png'));c.dll.retro_serialize(b,size);(r/'TEMPfolder/boss-reference-bbz6.state').write_bytes(b.raw)
sys.stdout.flush();os._exit(0)
