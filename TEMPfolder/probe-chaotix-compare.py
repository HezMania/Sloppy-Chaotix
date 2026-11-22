import sys,os,json,hashlib,traceback,struct,zlib,binascii
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
r=Path('.');rom=r/'TEMPfolder/chaotix-compare.32x';em.test_rom=lambda:rom.read_bytes();c=em.Core(r/'tools/32x/picodrive_libretro.dll',region=sys.argv[1]);c.run(240)
def snap(name):
 data,w,h,pitch,fmt=c.frame
 def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',binascii.crc32(t+d)&0xffffffff)
 rows=b''.join(b'\0'+bytes(a for x in range(w)for v in[struct.unpack_from('<H',data,y*pitch+x*2)[0]]for a in(((v>>11)&31)*255//31,((v>>5)&63)*255//63,(v&31)*255//31))for y in range(h))
 (r/f'TEMPfolder/chaotix-compare-{sys.argv[1]}-{name}.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(rows))+chunk(b'IEND',b''))
print('Boot',hex(c.word(0xdfde)),hex(c.word(0xdfe0)),hex(c.byte(0xffec)),hex(c.byte(0xffee)),flush=True);snap('menu')
c.buttons.add(3);c.run(2);c.buttons.clear();c.run(600);print('Stage',hex(c.word(0xdfde)),hex(c.word(0xdfe0)),flush=True);snap('stage')
os._exit(0)
