import sys,os,re,struct,ctypes as C
from pathlib import Path
sys.path.insert(0,'tools');root=Path.cwd();os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/mm-integrated3-artfix.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-integrated3.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-integrated3-sh2.lst'))
import test_mm_32x as t
c=t.core('auto');c.byte(0xf744,1);t.long(c,0xd000,t.address('TTZ_Return'));c.run(4);c.word(0xd010,c.word(0xf700)-256)
for a in range(0xd940,0xf500,74):t.blank(c,a)
a=0xd940;t.long(c,a,t.address('DisplaySprite'));t.long(c,a+12,t.address('Map_MMObjects'));c.byte(a+4,0x44);c.byte(a+7,127);c.word(a+8,0x180);c.word(a+16,c.word(0xf700)+160);c.word(a+20,c.word(0xf704)+112);c.byte(a+0x22,1);c.run(8)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n);chunks={};p=12
while p+5<n:
 k,z=struct.unpack_from('<BI',buf.raw,p);p+=5
 if not z:break
 chunks[k]=buf.raw[p:p+z];p+=z
raw=chunks[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];listing=(root/'TEMPfolder/mm-integrated3-sh2.lst').read_text()
for name in ('ObjectFrameCount','ObjectArtBank','SSZCachedCount','SSZCachedEnd','SSZCacheTailOffset','SSZCacheCapacity','StageFrame','PresentedFrames','ObjectFrame','BGTexture'):
 p=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 print(name,hex(p),ram[p:p+24].hex(),int.from_bytes(ram[p:p+4],'big'))
print('nativePC',chunks[1][64:72].hex(),'SH2PC?',chunks[26][64:80].hex(),'playerRoutine',c.byte(0xd005),'gamemode',c.byte(0xf600),'nativequeue',c.word(0xa200))
Path('TEMPfolder/mm-debug.state').write_bytes(buf.raw)
