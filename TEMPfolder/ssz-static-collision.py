from pathlib import Path
import struct
p=Path('artunc/Chaotix Boss Arenas');lay=(p/'SSZ Layout.bin').read_bytes();ch=(p/'SSZ Chunks.bin').read_bytes();pri=(p/'SSZ Primary.bin').read_bytes();sec=(p/'SSZ Secondary.bin').read_bytes()
for y in range(320,400,16):
 row=[]
 for x in range(336,432,16):
  rowptr=struct.unpack_from('>H',lay,8+(y//128)*4)[0]-0x8000;c=lay[rowptr+x//128];w=struct.unpack_from('>H',ch,c*128+((y//16)%8)*16+((x//16)%8)*2)[0];b=w&1023;row.append((x,hex(w),pri[b],sec[b]))
 print(y,row)
