from pathlib import Path
import struct
b=Path('exports/Chaotix Techno Tower/chaotix-original.state').read_bytes();p=12
while p+5<len(b):
 k,n=struct.unpack_from('<BI',b,p);p+=5
 if k==36:
  r=bytearray(n);r[::2]=b[p+1:p+n:2];r[1::2]=b[p:p+n:2];tab=struct.unpack_from('>I',r,0x3614+40*4)[0];print('TABLE',hex(tab));print('FRAME34',hex(struct.unpack_from('>I',r,(tab&0x3ffff)+34*4)[0]));break
 p+=n
