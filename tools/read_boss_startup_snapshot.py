"""Locate the startup observer RAM snapshot inside an emulator save file.

Supports raw/word-swapped RAM windows and gzip wrappers; unknown compression
fails explicitly instead of guessing CPU/COMM state.
"""
import gzip,json,struct,sys
from pathlib import Path
p=Path(sys.argv[1]);b=p.read_bytes()
if b[:2]==b'\x1f\x8b':b=gzip.decompress(b)
layout=json.loads(Path('32x/generated/probe-startup-2.json').read_text());found=[]
for marker,swap in((b'BST0',False),(b'SB0T',True)):
 start=0
 while True:
  at=b.find(marker,start)
  if at<0:break
  start=at+1;base=at-0x7c
  if base<0 or base+128>len(b):continue
  data=bytearray(b[base:base+128])
  if swap:data[::2],data[1::2]=data[1::2],data[::2]
  row={k:struct.unpack_from('>I',data,v-0x7e00)[0]for k,v in layout['offsets'].items()}
  row.update(file_offset=hex(base),word_swapped=swap,version=struct.unpack_from('>H',data)[0],comm=[hex(x)for x in struct.unpack_from('>8H',data,4)])
  found.append(row)
assert found,'No uncompressed startup snapshot marker; unsupported state format or IRQ did not reach diagnostic hook'
print(json.dumps(dict(file=str(p),snapshots=found,not_CPU_register_decoder=True),indent=2))
