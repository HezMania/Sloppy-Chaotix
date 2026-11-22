"""Isolated original mode5 renderer workload; original SH2 code and clocks retained."""
import ctypes as C,struct,json,hashlib
from pathlib import Path
import measure_original_cttz_cadence as m
R=m.R
rom=bytearray(m.ROM.read_bytes())
# Stop world/actor simulation only, allowing a stable source renderer workload.
for address in (0x88804a,0x889c10,0x891d2a,0x8aab82):struct.pack_into('>H',rom,address-0x880000,0x4e75)
m.em.test_rom=lambda:bytes(rom);c=m.Core(R/'tools/32x/picodrive_libretro.dll')
s=(R/'TEMPfolder/reference-cttz-boss-stage5.state').read_bytes();c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
assert c.dll.retro_unserialize(C.create_string_buffer(s),len(s))
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n)
actors=[]
for head in (0xe028,0xe02a,0xe02c,0xe02e):
 p=c.word(head);seen=set()
 while p and p not in seen:
  seen.add(p);actors.append(p);p=c.word(p)
body=next(p for p in actors if c.word(p+6)==0x110 and c.byte(p+0x13)==55 and c.byte(p+0x20)==51)
rows=[];prevu=c.word(0xe004);prevr=c.word(0xe006);prevfs=None
for frame in range(360):
 for p in actors:c.byte(p+5,c.byte(p+5)&127)
 if frame==10:
  c.byte(body+5,c.byte(body+5)|128);c.byte(body+0x12,5)
  c.word(body+8,c.word(0xdfe8)+160);c.word(body+12,c.word(0xdfea)+112)
 c.run(1);assert c.dll.retro_serialize(buf,n)
 raw=buf.raw;off=12;ram=None;fs=None
 while off+5<len(raw):
  kind,size=struct.unpack_from('<BI',raw,off);off+=5
  if kind==32:fs=struct.unpack_from('<H',raw,off+0x4a)[0]&1
  elif kind==36:
   d=raw[off:off+size];ram=bytearray(size);ram[::2]=d[1::2];ram[1::2]=d[::2]
  off+=size
 free,base=struct.unpack_from('>2I',ram,0x3860);free&=0x3ffff;base&=0x3ffff;cur=base;count=0;seen=set()
 while cur not in seen and count<=2048:
  seen.add(cur);cur=base+struct.unpack_from('>H',ram,cur+2)[0]
  if cur==free:break
  count+=1
 u=c.word(0xe004);r=c.word(0xe006)
 rows.append(dict(frame=frame,updates=(u-prevu)&65535,ready=(r-prevr)&65535,flip=prevfs is not None and fs!=prevfs,particles=count));prevu,prevr,prevfs=u,r,fs
result=dict(scope='Isolated original SH2 mode5 renderer, frozen actor simulation, one source55:51 emitter; not an unmodified gameplay baseline',patched_functions=['sub88804A','UpdatePlayers','UpdateStageObjects','UpdateObjPool3'],peak_particles=max(x['particles']for x in rows),rows=rows)
(R/'32x/generated/original-cttz-mode5-isolated.json').write_text(json.dumps(result,indent=2));print({k:v for k,v in result.items()if k!='rows'})

