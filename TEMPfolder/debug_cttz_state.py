import sys,os
from pathlib import Path
sys.path.insert(0,'tools')
import test_sound as em
em.test_rom=lambda:Path('TEMPfolder/cttz-release1.32x').read_bytes()
c=em.Core(Path('tools/32x/picodrive_libretro.dll').resolve())
def run(n,label):
 print('BEGIN',label,flush=True);c.run(n);print('END',label,'GM',c.byte(0xf600),'screen',c.word(0xa822),'sel',c.word(0xa820),flush=True)
def tap(b,label):
 c.buttons.add(b);run(2,label+' press');c.buttons.clear();run(24,label+' release')
run(720,'title')
tap(5,'down1');tap(5,'down2');tap(3,'select')
print('menu success',flush=True)
c.word(0xa820,24)
for n in range(3):tap(7,'right'+str(n))
print('time',c.byte(0xffd8),flush=True)
tap(3,'stage')
import ctypes as C,struct,re,json
ls=Path('TEMPfolder/cttz-release1-sh2.lst').read_text()
names=('StageCommitted','StageFrame','CTTZResidentSource','ObjectArtBank','BGTexture','ObjectWorkerStatus','SSZCachedCount','SSZCachedEnd')
labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',ls,re.M)[1],16)&0x3ffff for n in names}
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

os._exit(0)
