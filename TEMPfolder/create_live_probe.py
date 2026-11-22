from pathlib import Path
s=Path('tools/test_combi_seamless.py').read_text();s=s.replace(" expected=(1,0)",''' print('TAGS',c.byte(0xd02c),c.byte(0xd4cc),'XY',c.word(0xd010),c.word(0xd4b0),flush=True)
 assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
 while at+5<size:
  k,n=struct.unpack_from('<BI',raw,at);at+=5
  if k==36:
   d=raw[at:at+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2]
   ls=(ROOT/'32x/generated/sh2.lst').read_text();lab=lambda name:int(re.search(r'^([0-9A-F]+)[^\\n]*\\b'+name+':',ls,re.M)[1],16)&0x3ffff
   pp=struct.unpack_from('>256H',ram,lab('BGPalette'));print('PAL',[(i,hex(pp[i]))for i in(162,163,164,165,224,226,227,229)],flush=True)
   print('PAIRS',ram[lab('SpritePairTables')+512:lab('SpritePairTables')+544].hex(),flush=True)
   print('DIRTY',ram[lab('PlayerBankDirty'):lab('PlayerBankDirty')+4].hex(),'PENDING',ram[lab('PlayerPalettePending'):lab('PlayerPalettePending')+4].hex(),flush=True)
   break
  at+=n
 expected=(1,0)''',1)
Path('TEMPfolder/probe_combi_live.py').write_text(s)
