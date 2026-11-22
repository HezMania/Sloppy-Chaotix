from pathlib import Path
import struct
r=Path('TEMPfolder/ssz-left-blocked-native.ram').read_bytes();rom=Path('TEMPfolder/boss-solid-modes.32x').read_bytes();p=Path('artunc/Chaotix Boss Arenas')
w=lambda a:struct.unpack_from('>H',r,a)[0];L=lambda a:struct.unpack_from('>I',r,a)[0]
print('P',[(hex(a),hex(w(a)))for a in(0xd010,0xd014,0xd018,0xd01a,0xd01c,0xd01e,0xd02a,0xd033)],'indices',hex(L(0xf796)),hex(L(0xf5a0)))
print('Chunks exact',r[:2176]==(p/'SSZ Chunks.bin').read_bytes(),'layout exact',r[0x8000:0x9000]==(p/'SSZ Layout.bin').read_bytes())
for y in(336,352,368):
 print('Y',y)
 for x in(375,384,393,402,410):
  cell=r[w(0x8008+(y//128)*4)+x//128];at=cell*128+((y//16)%8)*16+((x//16)%8)*2;v=w(at);bid=v&1023;profile=rom[L(0xf796)+bid];print(x,hex(at),hex(v),bid,profile)
