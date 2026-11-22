"""Compile exact BBZ tile-row pairs once; native gameplay uses resident ROM dictionaries."""
import json,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def main():
 pairs=bytearray();ids={};headers={};rawbytes=0
 for n in range(1,6):
  raw=(R/f'artunc/BBZ Scenery/Tile Rows {n}.bin').read_bytes();assert len(raw)%512==0;rawbytes+=len(raw);h=[]
  for at in range(0,len(raw),512):
   one=[]
   for y in range(0,512,64):
    p=raw[at+y:at+y+64]
    if p not in ids:ids[p]=len(pairs);pairs.extend(p)
    one.append(ids[p])
   h.append(one)
  headers[n]=h
 out=R/'artunc/BBZ Scenery/Shared Row Pairs.bin';out.write_bytes(pairs)
 asm=['; Lossless 64-byte top/bottom tile-row pairs; canonical Tile Rows files stay editable.','        align 64,0 ; No32-byte ROM DMA row may cross a128KB source boundary.','BBZ_SharedRowPairs: incbin "artunc/BBZ Scenery/Shared Row Pairs.bin"','        even']
 for n,h in headers.items():
  asm.append(f'BBZ_TileRows{n}:')
  for k in range(0,len(h),4):asm.append('        dc.l '+','.join(f'BBZ_Dict{n}_{i}'for i in range(k,min(k+4,len(h)))))
  for i,one in enumerate(h):
   # Stage1's entire pair set fits a positive signed-word byte offset.
   # Its hot native leaf avoids the index conversion on every stripe.
   if n==1:assert max(one)<=32767
   asm.extend((f'BBZ_Dict{n}_{i}:','        dc.w '+','.join(str(v if n==1 else v//64)for v in one)))
  rebuilt=b''.join(bytes(pairs[v:v+64])for one in h for v in one);assert rebuilt==(R/f'artunc/BBZ Scenery/Tile Rows {n}.bin').read_bytes()
 (R/'_inc/BBZ Dictionary Archive.asm').write_text('\n'.join(asm)+'\n')
 used=len(pairs)+sum(len(h)*20 for h in headers.values());report=dict(raw_bytes=rawbytes,dictionary_bytes=len(pairs),pointer_bytes=used-len(pairs),packed_bytes=used,saved_bytes=rawbytes-used,exact=True,stage1_offsets="signed byte offsets",other_offsets="64-byte pair indices")
 (R/'32x/generated/bbz-row-dictionary.json').write_text(json.dumps(report,indent=2)+'\n');print('BBZ dictionary',report)
if __name__=='__main__':main()
