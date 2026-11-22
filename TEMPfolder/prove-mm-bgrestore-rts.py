import os,sys,re,struct,ctypes as C,json
from pathlib import Path
r=Path.cwd();sys.path.insert(0,'tools');rom=r/('TEMPfolder/mm-no-bgrestore.32x'if len(sys.argv)>1 else'TEMPfolder/mm-integrated6.32x');os.environ.update(MM_TEST_ROM=str(rom),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integrated6.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-integrated6-sh2.lst'))
import test_mm_32x as t
c=t.core('auto');c.byte(0xf744,1)
for a in(0xd000,0xd4a0):t.long(c,a,t.address('TTZ_Return'));c.word(a+16,c.word(0xf700)-256)
for a in range(0xd940,0xf500,74):t.blank(c,a)
c.run(8);c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n);chunks={};at=12
while at+5<n:
 k,z=struct.unpack_from('<BI',buf.raw,at);at+=5
 if not z:break
 chunks[k]=buf.raw[at:at+z];at+=z
raw=chunks[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];listing=(r/'TEMPfolder/mm-integrated6-sh2.lst').read_text();base=int(re.search(r'^([0-9A-F]+)[^\n]*\bBGTexture:',listing,re.M)[1],16)&0x3ffff;entry=int.from_bytes(ram[base+60:base+64],'big');fb=chunks[37];pixels=bytearray(len(fb));pixels[::2]=fb[1::2];pixels[1::2]=fb[::2]
print(json.dumps(dict(control=len(sys.argv)>1,opcode=ram[base+entry:base+entry+8].hex(),background=[pixels[b*131072+512+30*512+300]for b in range(2)],entry=hex(base+entry))))
