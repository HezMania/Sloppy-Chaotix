"""Compress immutable native chunks/layouts; decode once on level entry."""
import json,re
from pathlib import Path
from kos_encode import encode
from pack_row_overlaps import pack
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=[];cache={}
 # BBZ chunks are immutable during gameplay; decode exactly once at entry.
 # Preserve canonical editable archives and emit only a relocated include.
 bbz=(ROOT/'_inc/BBZ Zone Archive.asm').read_text()
 def bbz_chunk(m):
  label,path=m.groups();raw=(ROOT/path).read_bytes()
  if label.startswith(("Level_BBZ","Regions_BBZ")):raw=raw.ljust(4096,b"\0")
  packed=encode(raw)
  target=f'artunc/Transition Packed/BBZ/{label}.kos'
  q=ROOT/target;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(packed)
  report.append(dict(label=label,raw=len(raw),packed=len(packed)))
  return f'{label}: incbin "{target}"'
 bbz=re.sub(r'^((?:Blk128_BBZ|Level_BBZ|Regions_BBZ)\d*): incbin "([^"]+)"',bbz_chunk,bbz,flags=re.M)
 bbz_chunk(re.match(r'(.*):(.*)', 'Blk128_BBZ:map128/BBZ.bin'))
 bbz_chunk(re.match(r'(.*):(.*)', 'Level_BBZ:levels/bbz1.bin'))
 bbz_chunk(re.match(r'(.*):(.*)', 'Regions_BBZ:levels/regions/bbz1.bin'))
 (ROOT/'_inc/BBZ Compressed Archive.asm').write_text(bbz)
 for zone in ('SSZ','AA'):
  source=ROOT/f'_inc/{zone} Archive.asm';text=source.read_text()
  def replace(match):
   label,path=match.groups()
   raw=(ROOT/path).read_bytes()
   if label.endswith(('_Chunks','_Layout','_Regions','_Blocks')):
    packed=encode(raw)
    target=f'artunc/Transition Packed/{zone}/{label}.kos';p=ROOT/target;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(packed)
   else:packed=raw;target=path
   if packed in cache:
    report.append(dict(label=label,raw=len(raw),packed=0,alias=cache[packed]));return f'{label}: equ {cache[packed]}'
   cache[packed]=label
   report.append(dict(label=label,raw=len(raw),packed=len(packed)))
   return f'{label}: incbin "{target}"'
  text=re.sub(r'^(\w+): incbin "([^"]+)"',replace,text,flags=re.M)
  raw=(ROOT/f'artunc/{zone} Shared Rows.bin').read_bytes();packed,positions=pack(raw)
  target=f'artunc/Transition Packed/{zone}/Shared Rows.bin';(ROOT/target).write_bytes(packed)
  text=text.replace(f'incbin "artunc/{zone} Shared Rows.bin"',f'incbin "{target}"')
  text=re.sub(zone+r'_SharedRows\+(\d+)',lambda m:zone+'_SharedRows+'+str(positions[int(m[1])]),text)
  report.append(dict(label=zone+'_SharedRows_overlap_saving',raw=0,packed=len(packed)-len(raw)))
  (ROOT/f'_inc/{zone} Compressed Archive.asm').write_text(text)
 (ROOT/'32x/generated/transition-compression.json').write_text(json.dumps(report,indent=2)+'\n')
 from build_native_row_dictionaries import main as build_dictionaries
 build_dictionaries()
 print('Transition archives',sum(v['raw']for v in report),'->',sum(v['packed']for v in report))
if __name__=='__main__':main()
