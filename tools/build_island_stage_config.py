"""Compile local shared Island opening assets; reference folders are not read."""
import json,struct
from pathlib import Path
from build_mm_stage_config import compile_rows,runtime_layout
from import_botanic import nemesis_encode
from kos_encode import encode
from pack_row_overlaps import pack
ROOT=Path(__file__).resolve().parents[1]
def main():
 assert json.loads((ROOT/'artunc/Island Scenery/source.json').read_text())['animation']is None,'Add mutable tile identities before enabling native tile animations'
 meta=json.loads((ROOT/'levels/island-import.json').read_text());levels=meta['levels'];archive=[];tables=[];cache={}
 def asset(label,file,raw=None):
  if raw is not None:(ROOT/file).write_bytes(raw)
  data=(ROOT/file).read_bytes()
  if data in cache:archive.append(f'{label}: equ {cache[data]}')
  else:cache[data]=label;archive.extend((f'{label}: incbin "{file}"','        even'))
 raw=(ROOT/'artunc/Island Shared Terrain.bin').read_bytes();tiles=[raw[i:i+32]for i in range(0,len(raw),32)];unique=[bytes(32)];ids={bytes(32):0};remap={}
 for i,tile in enumerate(tiles):
  if tile not in ids:ids[tile]=len(unique);unique.append(tile)
  remap[i]=ids[tile]
 assert len(unique)<=1408
 asset('Island_SharedArt','artnem/Island Shared Runtime Terrain.bin',nemesis_encode(b''.join(unique)))
 blocks=(ROOT/'map16/Island Shared Full.bin').read_bytes();mapped=b''.join(struct.pack('>H',(v&0xf800)|remap[v&2047])for v,in struct.iter_unpack('>H',blocks));(ROOT/'artunc/Island Shared Runtime Blocks.bin').write_bytes(mapped)
 chunks=(ROOT/'map128/Island Shared Full.bin').read_bytes();asset('Island_SharedChunks','artunc/Island Shared Runtime Chunks.kos',encode(chunks[:meta['chunks']*128]))
 output=compile_rows(mapped,chunks);(ROOT/'artunc/Island Shared Full Rows.bin').write_bytes(output);pairs=bytearray();pair_ids={};headers=[]
 for at in range(0,len(output),512):
  pointers=[]
  for y in range(0,512,64):
   pair=output[at+y:at+y+64]
   if pair not in pair_ids:pair_ids[pair]=len(pairs);pairs.extend(pair)
   pointers.append(pair_ids[pair])
  headers.append(pointers)
 asset('Island_RowPairs','artunc/Island Shared Row Pairs.bin',bytes(pairs))
 archive.append('Island_Rows:')
 for i in range(len(headers)):archive.append(f'        dc.l Island_RowChunk{i}')
 for i,pointers in enumerate(headers):archive.extend((f'Island_RowChunk{i}:','        dc.l '+','.join(f'Island_RowPairs+{p}'for p in pointers)))
 packed=bytes(pairs)
 for side in('Primary','Secondary'):asset('Island_'+side,f'collide/Island {side}.bin')
 for info in levels:
  n,v=info['level'],info['variant'];tag=f'Island{n}_{v}'
  for field,file in(('Layout',f'levels/island{n}-md.bin'),('Regions',f'levels/regions/island{n}-md.bin')):asset(tag+'_'+field,f'artunc/Island{n}-{v} Packed {field}.kos',encode(runtime_layout((ROOT/file).read_bytes())))
 for field in('Headers','Layouts','Collisions','Art','RowSets'):
  tables.append('Island_'+field+':')
  for info in levels:
   n,v=info['level'],info['variant'];tag=f'Island{n}_{v}'
   if field=='Headers':tables.append('        lhead 0,Island_SharedArt,0,0,Island_SharedChunks,bgm_ISL,palid_BBZ')
   elif field=='Layouts':tables.append(f'        dc.l {tag}_Layout,{tag}_Regions')
   elif field=='Collisions':tables.append('        dc.l Island_Primary,Island_Secondary')
   else:tables.append('        dc.l Island_'+('SharedArt'if field=='Art'else'Rows'))
 for info in levels[::2]:
  n,b=info['level'],info['bounds'];tables.extend((f'Island_Bounds{n}: dc.w 4,{b[5]},{b[4]},{b[7]},{b[6]},$60',f'Island_Start{n}: dc.w {b[0]+184},{b[1]+112}'))
 tables.extend(('Island_Bounds: dc.l '+','.join(f'Island_Bounds{n}'for n in range(1,6)),'Island_Starts: dc.l '+','.join(f'Island_Start{n}'for n in range(1,6)),'Island_Palettes:'))
 for n in range(1,6):
  tables.append('        dc.l '+','.join(f'Island_Pal{n}_{t}'for t in range(4)))
  for t,name in enumerate(('Morning','Day','Evening','Night')):asset(f'Island_Pal{n}_{t}',f'palette/Isolated Island {n} {name}.bin')
 tables.append('Island_ObjectLists:')
 for n in range(1,6):
  tables.append('        dc.l '+','.join(f'Island_Objects{n}_{t}'for t in range(4)))
  for t,name in enumerate(('morning','day','sunset','night')):asset(f'Island_Objects{n}_{t}',f'objpos/island{n}-{name}.bin')
 (ROOT/'_inc/Island Tables.asm').write_text('\n'.join(tables)+'\n');(ROOT/'_inc/Island Archive.asm').write_text('\n'.join(archive)+'\n')
 report=dict(runtime_tiles=len(unique),source_tile_remap=remap,row_bytes=len(output),packed_row_bytes=len(packed),native_asset_bytes=sum(len(v)for v in cache),sections=5,source_phases=list(range(5)),source_times=[0,0,2,4,6]);(ROOT/'levels/island-runtime.json').write_text(json.dumps(report,indent=2)+'\n');print('Island native:',{k:v for k,v in report.items()if k!='source_tile_remap'})
if __name__=='__main__':main()
