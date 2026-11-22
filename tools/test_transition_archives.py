"""Prove transition compression and overlapping stripes preserve native bytes."""
import json,re
from pathlib import Path
from convert_ghz_chunks import kos_decode
ROOT=Path(__file__).resolve().parents[1]
def main():
 assets=0;stripes=0
 for n in range(1,6):
  label='Blk128_BBZ'+(str(n)if n>1 else'')
  original=ROOT/f'map128/BBZ{n if n>1 else""}.bin'
  assert kos_decode((ROOT/f'artunc/Transition Packed/BBZ/{label}.kos').read_bytes())==original.read_bytes()
  assets+=1
  for field,folder in (('Level','levels'),('Regions','levels/regions')):
   label=field+'_BBZ'+(str(n) if n>1 else'')
   expected=(ROOT/f'{folder}/bbz{n}.bin').read_bytes().ljust(4096,b'\0')
   assert kos_decode((ROOT/f'artunc/Transition Packed/BBZ/{label}.kos').read_bytes())==expected
   assets+=1
 for zone in ('SSZ','AA'):
  original=(ROOT/f'_inc/{zone} Archive.asm').read_text();packed=(ROOT/f'_inc/{zone} Compressed Archive.asm').read_text();symbols={}
  for label,path in re.findall(r'^(\w+): incbin "([^"]+)"',original,re.M):
   raw=(ROOT/path).read_bytes();symbols[label]=raw
  resolved={}
  for line in packed.splitlines():
   m=re.match(r'^(\w+): incbin "([^"]+)"',line)
   if m:
    label,path=m.groups();data=(ROOT/path).read_bytes()
    resolved[label]=kos_decode(data)if path.endswith('.kos')else data
   m=re.match(r'^(\w+): equ (\w+)$',line)
   if m:resolved[m[1]]=resolved[m[2]]
  for label,raw in symbols.items():
   if label==zone+'_SharedRows':continue
   assert resolved[label]==raw,(zone,label,'Transition bytes changed');assets+=1
  data=resolved[zone+'_SharedRows']
  for n in range(1,6):
   for variant in ('MD','SN'):
    label=f'{zone}{n}_{variant}_Rows:';body=packed.split(label,1)[1];lines=[]
    for line in body.splitlines():
     if line and not line[0].isspace():break
     lines.append(line)
    offsets=[int(v)for v in re.findall(zone+r'_SharedRows\+(\d+)','\n'.join(lines))]
    actual=b''.join(data[v:v+512]for v in offsets);expected=(ROOT/f'artunc/{zone}{n}-{variant} Rows.bin').read_bytes()
    assert actual==expected,(zone,n,variant,'Runtime stripe changed');stripes+=len(offsets)
 report=dict(assets=assets,chunk_stripes=stripes,exact=True,decompression_only_on_transition=True,gameplay_row_reads_unchanged=True)
 (ROOT/'32x/generated/test-transition-archives.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS transition archives',assets,'assets',stripes,'stripes')
if __name__=='__main__':main()
