exec(open('TEMPfolder/knuckles-smoke.py').read().replace("c.save_frame(Path('TEMPfolder/knuckles-smoke.png').resolve());", ""))
st.sample();raw=st.buffer.raw;off=12
while off+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,off);off+=5
 if k==36:
  data=raw[off:off+n];ram=bytearray(n);ram[::2]=data[1::2];ram[1::2]=data[::2]
  listing=Path('TEMPfolder/knuckles-a-sh2.lst').read_text();import re
  for name in ['SonicFrames','SonicPixels','BGPalette','PlayerBankDirty','Command','PackedFrame','SonicCacheID']:
   a=int(re.search(r'^([0-9A-F]+)[^\n]*\\b'+name+':',listing,re.M)[1],16)&0x3ffff if False else int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
   print(name,hex(a),ram[a:a+24].hex())
  a=int(re.search(r'^([0-9A-F]+)[^\n]*\bSonicFrames:',listing,re.M)[1],16)&0x3ffff
  print('frame26',ram[a+26*16:a+27*16].hex())
 off+=n
