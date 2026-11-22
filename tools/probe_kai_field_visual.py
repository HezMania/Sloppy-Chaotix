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
c.run(4);before=c.frame[0];c.save_frame(str(R/'TEMPfolder/kai-field-on.png'))
c.byte(field+5,c.byte(field+5)&127)
c.run(4);after=c.frame[0];c.save_frame(str(R/'TEMPfolder/kai-field-off.png'))
changed=[]
for y in range(224):
 for x in range(320):
  a=y*c.frame[3]+x*2
  if before[a:a+2]!=after[a:a+2]:changed.append((x,y))
report=dict(field=hex(field),mode=c.word(field+0x12),changed_pixels=len(changed),bounds=[min(x for x,y in changed),min(y for x,y in changed),max(x for x,y in changed),max(y for x,y in changed)]if changed else None)
(R/'TEMPfolder/kai-field-probe.json').write_text(json.dumps(report,indent=2));print(report,flush=True);os._exit(0)
