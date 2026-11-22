import ctypes as C,struct,sys,json,os,re
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
ROOT=Path('.').resolve();ROM=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes();em.test_rom=lambda:ROM;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
raw=(ROOT/'exports/World Entrance/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(raw),len(raw))
# Execute the original native palette controller once from a one-shot RAM driver.
code=bytes.fromhex('46FC27002C7C00FFB1004EB9008B133213FC000100FFB0F060FE')
for i,b in enumerate(code):c.byte(0xb000+i,b)
for i in range(64):c.byte(0xb100+i,0)
c.word(0xb10a,0x2000);c.word(0xc1de,0);c.word(0xdff4,0);c.word(0xdff6,0);c.byte(0xc21d,0);c.byte(0xc25b,255)
for i in range(64):c.word(0xd460+i*2,0x222)
before=[c.word(0xd460+i*2)for i in range(64)]
c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size);state=bytearray(buf.raw);struct.pack_into('<I',state,81,0xffb000);struct.pack_into('<I',state,85,0x2700);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size);c.run(1)
report=dict(done=c.byte(0xb0f0),phase_after=hex(c.word(0xb10a)),object8=c.byte(0xb108),before=before,after=[c.word(0xd460+i*2)for i in range(64)],clocks=[c.byte(0xb110+i)for i in range(24)])
Path('exports/World Entrance/original-palette-kind-reset-audit.json').write_text(json.dumps(report,indent=2)+'\n');print(report);sys.stdout.flush();os._exit(0)

