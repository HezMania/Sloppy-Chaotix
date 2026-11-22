from pathlib import Path
s=Path('tools/test_combi_replacement.py').read_text();at=s.index(' orders=[]');s=s[:at]+'''
 print('SPECIES',c.word(0xff84),c.byte(0xffe3),c.byte(0xfff6),c.byte(0xd02c),flush=True)
 assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
 while at+5<size:
  k,n=struct.unpack_from('<BI',raw,at);at+=5
  if k==36:
   ram=bytearray(n);d=raw[at:at+n];ram[::2]=d[1::2];ram[1::2]=d[::2]
   ls=(ROOT/'32x/generated/sh2.lst').read_text()
   lab=lambda name:int(re.search(r'^([0-9A-F]+)[^\\n]*\\b'+name+':',ls,re.M)[1],16)&0x3ffff
   pal=struct.unpack_from('>256H',ram,lab('BGPalette'))
   print('PAL',[(i,hex(pal[i]))for i in (162,163,164,165,170,171)],flush=True)
   print('FRAMES',ram[lab('SonicFrames'):lab('SonicFrames')+32].hex(),flush=True)
   break
  at+=n
 start();c.save_frame(str(ROOT/'TEMPfolder/combi-knux-probe.png'))
 os._exit(0)
'''+s[at:];Path('tools/probe_combi_species.py').write_text(s)
