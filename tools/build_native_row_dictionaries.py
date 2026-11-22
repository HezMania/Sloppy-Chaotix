"""Lossless native 64-byte row-pair dictionaries; editable source rows remain canonical."""
import json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def build(zone,source,path):
 text=source.read_text();m=re.search(zone+r'_SharedRows: incbin "([^"]+)"',text)
 if not m:raise ValueError(('Missing canonical row bank',zone))
 raw=(ROOT/m[1]).read_bytes();offsets=sorted({int(x)for x in re.findall(zone+r'_SharedRows\+(\d+)',text)}|{0})
 pool=[];ids={};chunks=[]
 for off in offsets:
  data=raw[off:off+512]
  if len(data)!=512:raise ValueError((zone,off,len(raw)))
  row=[]
  for i in range(0,512,64):
   pair=data[i:i+64]
   if pair not in ids:ids[pair]=len(pool);pool.append(pair)
   row.append(ids[pair])
  chunks.append((off,row))
 lookup={off:f'{zone}_DictChunk_{i}'for i,(off,_)in enumerate(chunks)}
 text=re.sub(zone+r'_SharedRows\+(\d+)',lambda m:lookup[int(m[1])],text)
 binary=f'artunc/Terrain Dictionaries/{zone} Row Pairs.bin';p=ROOT/binary;p.parent.mkdir(exist_ok=True,parents=True)
 if zone=='SSZ':
  # Retain four-byte horizontal strides for the hot native row copier.
  # Each stripe names eight exact 8-byte top/bottom tile blocks.
  blocks=[];block_ids={};stripes=bytearray()
  for pair in pool:
   for x in range(0,32,4):
    block=pair[x:x+4]+pair[32+x:36+x]
    if block not in block_ids:block_ids[block]=len(blocks);blocks.append(block)
    # Resident byte offsets remove a per-block shift in the busy streamer.
    stripes.extend(struct.pack('>I',block_ids[block]*8))
  p.write_bytes(stripes)
  (ROOT/'artunc/Terrain Dictionaries/SSZ Row Blocks.bin').write_bytes(b''.join(blocks))
 else:p.write_bytes(b''.join(pool))
 if zone=='MM':replacement=f'{zone}_SharedRows: equ {lookup[0]}'
 else:replacement=f'        align 64,0\n{zone}_RowPairs: incbin "{binary}"\n{zone}_SharedRows: equ {lookup[0]}'
 if zone=='SSZ':replacement+='\nSSZ_RowBlocks: incbin \"artunc/Terrain Dictionaries/SSZ Row Blocks.bin\"'
 text=re.sub(zone+r'_SharedRows: incbin "[^"]+"',lambda _:replacement,text)
 for i,(_,row)in enumerate(chunks):text+=f'\n{zone}_DictChunk_{i}: dc.w '+','.join(map(str,row))+'\n'
 path.write_text('; Derived lossless row-pair dictionary. Regenerate with build_native_row_dictionaries.py.\n'+text)
 dictionary_bytes=p.stat().st_size+(len(blocks)*8 if zone=='SSZ' else 0)
 return dict(zone=zone,source=str(source.relative_to(ROOT)),source_bytes=len(raw),dictionary_bytes=dictionary_bytes,index_bytes=len(chunks)*16,chunks=len(chunks),pairs=len(pool),block_indexed=zone=='SSZ',saved=len(raw)-dictionary_bytes-len(chunks)*16)

def main():
 rows=[]
 for z in ('SSZ','AA','CTTZ','MM'):
  src=ROOT/f'_inc/{z} {"Compressed Archive"if z in("SSZ","AA")else"Archive"}.asm'
  rows.append(build(z,src,ROOT/f'_inc/{z} Dictionary Archive.asm'))
 (ROOT/'32x/generated/native-row-dictionaries.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('Lossless terrain row dictionaries:',sum(r['saved']for r in rows),'bytes saved')
if __name__=='__main__':main()
