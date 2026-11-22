import sys,os,struct,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
p=Path('TEMPfolder')/(sys.argv[1]+'.32x');em.test_rom=lambda:p.read_bytes();c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(240)
def long(a,v=None):
 if v is None:return c.word(a)<<16|c.word(a+2)
 c.word(a,v>>16);c.word(a+2,v)
original=long(0xc032);code=bytes.fromhex('13fc000000a1510731f900a15180fd8013fc008000a151074ef9')+struct.pack('>I',original)
for i,v in enumerate(code):c.byte(0x2000+i,v)
long(0xc032,0xff2000);c.run(3);mode=c.word(0xfd80);long(0xc032,original)
print('Mode',hex(mode),flush=True)
c.save_frame('chaotix-menu-'+sys.argv[1]+'.png');os._exit(0)
