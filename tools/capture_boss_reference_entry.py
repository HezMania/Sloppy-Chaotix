import sys,os,json,ctypes as C
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
r=Path.cwd();em.test_rom=lambda:(r.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes();c=em.Core(r/'tools/32x/picodrive_libretro.dll',region='auto');c.run(1000)
c.word(0xfbc0,7);c.word(0xdff2,7);c.word(0xdff4,2);c.word(0xdff6,0);c.buttons.add(3);c.run(2);c.buttons.clear();rows=[]
for frames in (30,120,300,600,1200):
 c.run(frames);actors=[]
 for head in (0xe028,0xe02a,0xe02c,0xe02e):
  p=c.word(head);seen=set()
  while p and p not in seen and len(seen)<128:
   seen.add(p)
   actors.append(dict(pool=hex(head),ptr=hex(p),kind=hex(c.word(p+6)),state=hex(c.word(p+0x24)),x=c.word(p+8),y=c.word(p+12)))
   p=c.word(p)
 rows.append(dict(after=frames,scene=hex(c.word(0xdfde)),sub=hex(c.word(0xdfe0)),stage=[c.word(0xdff2),c.word(0xdff4),c.word(0xdff6)],camera=[c.word(0xc1de),c.word(0xc1ee)],actors=actors))
c.dll.retro_serialize_size.restype=C.c_size_t
n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);assert c.dll.retro_serialize(buf,n);(r/'TEMPfolder/reference-kai-entry.state').write_bytes(buf.raw)
c.save_frame(str(r/'TEMPfolder/reference-kai-entry.png'));(r/'TEMPfolder/reference-kai-ram.bin').write_bytes(bytes(c.byte(i)for i in range(65536)));(r/'TEMPfolder/reference-kai-entry.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows[-1])[:1800],flush=True);os._exit(0)
