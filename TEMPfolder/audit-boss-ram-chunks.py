from pathlib import Path
import struct,json
for name in('levels/bbz5.bin','levels/world.bin','artunc/AA5-MD Runtime Layout.bin','artunc/AA5-SN Runtime Layout.bin'):
 p=Path(name)
 if not p.exists():continue
 d=p.read_bytes();w0,w1,h0,h1=struct.unpack_from('>4H',d);ids=set()
 for side,(w,h) in enumerate(((w0,h0),(w1,h1))):
  for y in range(min(h,64)):
   off=struct.unpack_from('>H',d,8+y*4+side*2)[0]&0xfff
   ids.update(d[off:off+w])
 print(name,'dimensions',w0,w1,h0,h1,'max',max(ids),'248..251',sorted(ids&set(range(248,252))))
print('Worldchunks',json.loads(Path('levels/world-import.json').read_text())['chunks'])
