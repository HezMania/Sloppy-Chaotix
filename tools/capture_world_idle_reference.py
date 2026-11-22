import ctypes as C,json,os,struct
from pathlib import Path
import test_sound as e
R=Path(__file__).resolve().parents[1];O=R/'exports/World Entrance';e.test_rom=lambda:(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();c=e.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1);s=(O/'chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(s),len(s))
for off in(0xe034,0xe036):
 p=c.word(off);print('actor',hex(p),flush=True);c.word(p+8,1712);c.word(p+12,160);c.word(p+0x18,0);c.word(p+0x1a,0)
for a in(0xc1de,0xdfe8):c.word(a,1552)
for a in(0xc1e0,0xdfea):c.word(a,0)
c.run(120);rows=[]
for head in(0xe028,0xe02a,0xe02c,0xe02e):
 p=c.word(head);seen=set()
 for n in range(256):
  if p==head or not p or p in seen:break
  seen.add(p)
  if c.word(p+6)in(0x270,0x274):
   rows.append(dict(id=c.word(p+6),flags=c.word(p+4),address=p,subtype=c.word(p+0x28),x=c.word(p+8),y=c.word(p+12),sprite=(c.word(p+0x10)<<16)|c.word(p+0x12),style=c.word(p+0x20),state=c.word(p+0x2a)))
  p=c.word(p)
print('camera',c.word(0xc1de),c.word(0xc1e0),c.word(0xdfe8),c.word(0xdfea),rows,flush=True)
n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);(O/'original-idle-cabinet.state').write_bytes(b.raw);(O/'original-idle-cabinet-objects.json').write_text(json.dumps(rows,indent=2));os._exit(0)
