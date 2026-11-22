"""Reference-only draw-mode-B comparison with actors frozen in memory."""
import ctypes as C,os,struct,json
from pathlib import Path
import test_sound as em
R=Path(__file__).resolve().parents[1]
rom=bytearray((R.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes())
for a in (0x893010,0x892B3E,0x8AB222):rom[a-0x880000:a-0x880000+2]=bytes.fromhex('4e75')
em.test_rom=lambda:bytes(rom)
c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
state=(R/'TEMPfolder/reference-kai-entry.state').read_bytes();buf=C.create_string_buffer(state)
c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
assert c.dll.retro_unserialize(buf,len(state))
p=c.word(0xe02c);seen=set();field=None
while p and p not in seen:
 seen.add(p)
 if c.word(p+6)==0x80:field=p;break
 p=c.word(p)
assert field

for frame in range(12):
 for head in (0xe028,0xe02a,0xe02c,0xe02e):
  obj=c.word(head);seen=set()
  while obj and obj not in seen:
   seen.add(obj)
   if obj!=field:c.byte(obj+5,c.byte(obj+5)&127)
   obj=c.word(obj)
 c.run(1)
c.save_frame(str(R/'TEMPfolder/kai-field-only-reference.png'))
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buf=C.create_string_buffer(n);c.dll.retro_serialize(buf,n);raw=buf.raw;pos=12;ch={}
while pos+5<len(raw):
 k,n=struct.unpack_from('<BI',raw,pos);pos+=5;ch[k]=raw[pos:pos+n];pos+=n
fb=bytearray(len(ch[37]));fb[::2]=ch[37][1::2];fb[1::2]=ch[37][::2];base=(struct.unpack_from('<H',ch[32],0x4a)[0]&1)*131072
pix=bytearray()
for y in range(224):
 row=base+struct.unpack_from('>H',fb,base+y*2)[0]*2
 pix.extend(fb[row:row+320])
r=dict(field=field,angle=c.byte(field+0x13),anchor=[c.word(field+0x3a),c.word(field+0x3c)],scale=c.word(field+0x3e),pixels=pix.hex(),palette=list(struct.unpack('<256H',ch[38])),nonzero=sum(v!=0 for v in pix),colors=sorted(set(pix)))
(R/'TEMPfolder/kai-field-only-reference.json').write_text(json.dumps(r));print({k:v for k,v in r.items()if k not in ('pixels','palette')},flush=True);os._exit(0)
