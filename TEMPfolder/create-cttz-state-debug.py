from pathlib import Path
p=Path('TEMPfolder/debug_cttz_menu.py');s=p.read_text();old="tap(3,'stage');run(600,'level')";new="""tap(3,'stage')
import ctypes as C,struct,re,json
ls=Path('TEMPfolder/cttz-release1-sh2.lst').read_text()
names=('StageCommitted','StageFrame','CTTZResidentSource','ObjectArtBank','BGTexture','ObjectWorkerStatus','SSZCachedCount','SSZCachedEnd')
labels={n:int(re.search(r'^([0-9A-F]+)[^\\n]*\\b'+n+':',ls,re.M)[1],16)&0x3ffff for n in names}
size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
for tick in range(600):
 assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12;info={'tick':tick,'gm':c.byte(0xf600)}
 while at+5<size:
  kind,n=struct.unpack_from('<BI',raw,at);at+=5
  if kind==36:
   data=raw[at:at+n];ram=bytearray(n);ram[::2]=data[1::2];ram[1::2]=data[::2]
   info.update({name:hex(struct.unpack_from('>I',ram,addr)[0])for name,addr in labels.items()})
   info['BGHeader']=[hex(v)for v in struct.unpack_from('>16I',ram,labels['BGTexture'])]
  if kind in(26,27):info['pc'+str(kind)]=hex(struct.unpack_from('<I',raw,at+64)[0])
  at+=n
 print(json.dumps(info),flush=True)
 c.run(1)
""";assert old in s;s=s.replace(old,new);Path('TEMPfolder/debug_cttz_state.py').write_text(s)
