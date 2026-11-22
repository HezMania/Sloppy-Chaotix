from pathlib import Path
import struct,re
b=Path('TEMPfolder/cttz-invalid-renderer-auto.bin').read_bytes();ls=Path('TEMPfolder/cttz-release3-sh2.lst').read_text();a=int(re.search(r'^([0-9A-F]+)[^\n]*\bSSZCachedSources:',ls,re.M)[1],16)&0x3ffff
print('cacheSlots',[tuple(hex(v)for v in struct.unpack_from('>II',b,a+i*8))for i in range(8)])
rom=Path('TEMPfolder/cttz-release3.32x').read_bytes()
for pos in(0x12b44,0x18544,0x2cda0):
 data=b[pos:pos+64];print('MATCH',hex(pos),hex(rom.find(data)))
