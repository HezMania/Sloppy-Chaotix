"""Compare assembled native dictionary words with canonical pre-expanded source rows."""
from pathlib import Path
import hashlib,json,os,re,struct
ROOT=Path(__file__).resolve().parents[1]
def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);data=rom.read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();cases=[]
 labels={m[2]:int(m[1],16)for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\b([A-Za-z_][A-Za-z_0-9]*):',listing,re.M)}
 def addr(label):
  assert label in labels,label
  return labels[label]
 for z in ('SSZ','AA','CTTZ','MM'):
  source=ROOT/f'_inc/{z} {"Compressed Archive"if z in("SSZ","AA")else"Archive"}.asm';text=source.read_text()
  file=re.search(z+r'_SharedRows: incbin "([^"]+)"',text)[1];raw=(ROOT/file).read_bytes();offsets=sorted({int(x)for x in re.findall(z+r'_SharedRows\+(\d+)',text)}|{0});pool=addr(z+'_RowPairs')
  for i,off in enumerate(offsets):
   table=addr(f'{z}_DictChunk_{i}');indices=struct.unpack_from('>8H',data,table)
   if z=='SSZ':
    blocks=addr('SSZ_RowBlocks');pairs=[]
    for n in indices:
     ids=struct.unpack_from('>8I',data,pool+n*32)
     exact=[data[blocks+k:blocks+k+8]for k in ids]
     pairs.append(b''.join(b[:4]for b in exact)+b''.join(b[4:]for b in exact))
    got=b''.join(pairs)
   else:got=b''.join(data[pool+n*64:pool+n*64+64]for n in indices)
   assert got==raw[off:off+512],(z,i,off,hex(table))
  cases.append(dict(zone=z,source_rows=len(offsets),tile_words=len(offsets)*256,byte_exact=True,pool_address=hex(pool)))
 report=dict(rom_sha256=hashlib.sha256(data).hexdigest(),cases=cases,passed=True)
 (ROOT/'32x/generated/native-row-dictionary-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
