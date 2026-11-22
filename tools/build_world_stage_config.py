"""Compile local shared World opening assets; reference folders are not read."""
import json,struct
from pathlib import Path
from build_mm_stage_config import compile_rows,runtime_layout
from import_botanic import nemesis_encode
from kos_encode import encode
from pack_row_overlaps import pack
ROOT=Path(__file__).resolve().parents[1]

def decorations(tiles):
 folder=ROOT/'artunc/World Scenery';source=json.loads((folder/'native-decoration-source.json').read_text());raw=(folder/'Native Decoration Pixels.bin').read_bytes();pieces={}
 for m in source['maps']:
  for p in m['pieces']:
   offset=(p['source_tile']-source['first_source_tile'])*32;seq=raw[offset:offset+p['tiles']*32];pieces[seq]=None
 data=b''.join(tiles)
 for seq in sorted(pieces,key=lambda x:-len(x)):
  at=data.find(seq)
  while at>=0 and at%32:at=data.find(seq,at+1)
  if at<0:
   overlap=min(len(seq)-32,len(data))
   while overlap and data[-overlap:]!=seq[:overlap]:overlap-=32
   at=len(data)-overlap;data+=seq[overlap:]
  pieces[seq]=at//32
 result=[];assembly=[]
 for m in source['maps']:
  label='World_MDMap_'+m['source'][4:];assembly.append(label+':');rewritten=[]
  for p in m['pieces']:
   offset=(p['source_tile']-source['first_source_tile'])*32;seq=raw[offset:offset+p['tiles']*32];tile=(p['tile']&0xf800)|pieces[seq];rewritten.append([p['y'],tile,p['x']]);assembly.append(f' dc.w ${p["y"]:04X},${tile:04X},${p["x"]:04X}')
  result.append(dict(source=m['source'],label=label,group=m['group'],pieces=rewritten))
 (ROOT/'_inc/World Native Maps.asm').write_text('\n'.join(assembly)+'\n');(folder/'native-decoration-runtime.json').write_text(json.dumps(dict(maps=result,runtime_tiles=len(data)//32,terrain_tiles=len(tiles)),indent=2)+'\n')
 return data
def main():

 meta=json.loads((ROOT/'levels/world-import.json').read_text());levels=[dict(level=1,variant='MD',bounds=meta['bounds']),dict(level=1,variant='SN',bounds=meta['bounds'])];archive=[];tables=[];cache={}
 def asset(label,file,raw=None):
  if raw is not None:(ROOT/file).write_bytes(raw)
  data=(ROOT/file).read_bytes()
  if data in cache:archive.append(f'{label}: equ {cache[data]}')
  else:cache[data]=label;archive.extend((f'{label}: incbin "{file}"','        even'))
 raw=(ROOT/'artunc/World Shared Terrain.bin').read_bytes();tiles=[raw[i:i+32]for i in range(0,len(raw),32)];unique=[bytes(32)];ids={bytes(32):0};remap={}
 for i,tile in enumerate(tiles):
  if tile not in ids:ids[tile]=len(unique);unique.append(tile)
  remap[i]=ids[tile]
 complete=decorations(unique)
 assert len(complete)//32<=1408,len(complete)//32
 # Keep the Nemesis file for tooling/source comparisons; the cartridge stores
 # two transition-only Kosinski pieces, each fitting temporary chunk RAM.
 (ROOT/'artnem/World Shared Runtime Terrain.bin').write_bytes(nemesis_encode(complete))
 asset('World_RuntimeArt0','artunc/World Runtime Art0.kos',encode(complete[:32768]))
 asset('World_RuntimeArt1','artunc/World Runtime Art1.kos',encode(complete[32768:]))
 archive.append('World_SharedArt equ World_RuntimeArt0')
 tables.extend((f'World_RuntimeArt0Bytes equ {min(32768,len(complete))}',f'World_RuntimeArt1Bytes equ {max(0,len(complete)-32768)}'))
 blocks=(ROOT/'map16/World Shared Full.bin').read_bytes();mapped=b''.join(struct.pack('>H',(v&0xf800)|remap[v&2047])for v,in struct.iter_unpack('>H',blocks));(ROOT/'artunc/World Shared Runtime Blocks.bin').write_bytes(mapped)
 chunks=(ROOT/'map128/World Shared Full.bin').read_bytes();asset('World_SharedChunks','artunc/World Shared Runtime Chunks.kos',encode(chunks[:meta['chunks']*128]))
 output=compile_rows(mapped,chunks);(ROOT/'artunc/World Shared Full Rows.bin').write_bytes(output);pairs=bytearray();pair_ids={};headers=[]
 for at in range(0,len(output),512):
  pointers=[]
  for y in range(0,512,64):
   pair=output[at+y:at+y+64]
   if pair not in pair_ids:pair_ids[pair]=len(pairs);pairs.extend(pair)
   pointers.append(pair_ids[pair])
  headers.append(pointers)
 asset('World_RowPairs','artunc/World Shared Row Pairs.bin',bytes(pairs))
 archive.append('World_Rows:')
 for i in range(len(headers)):archive.append(f'        dc.l World_RowChunk{i}')
 for i,pointers in enumerate(headers):archive.extend((f'World_RowChunk{i}:','        dc.l '+','.join(f'World_RowPairs+{p}'for p in pointers)))
 packed=bytes(pairs)
 for side in('Primary','Secondary'):asset('World_'+side,f'collide/World {side}.bin')
 for info in levels:
  n,v=info['level'],info['variant'];tag=f'World{n}_{v}'
  for field,file in(('Layout','levels/world.bin'),('Regions','levels/regions/world.bin')):asset(tag+'_'+field,f'artunc/World{n}-{v} Packed {field}.kos',encode(runtime_layout((ROOT/file).read_bytes())))
 for field in('Headers','Layouts','Collisions','Art','RowSets'):
  tables.append('World_'+field+':')
  for info in levels:
   n,v=info['level'],info['variant'];tag=f'World{n}_{v}'
   if field=='Headers':tables.append('        lhead 0,World_SharedArt,0,0,World_SharedChunks,bgm_World,palid_BBZ')
   elif field=='Layouts':tables.append(f'        dc.l {tag}_Layout,{tag}_Regions')
   elif field=='Collisions':tables.append('        dc.l World_Primary,World_Secondary')
   else:tables.append('        dc.l World_'+('SharedArt'if field=='Art'else'Rows'))
 for info in levels[::2]:
  n,b=info['level'],info['bounds'];tables.extend((f'World_Bounds{n}: dc.w 4,{b[5]},{b[4]},{b[7]},{b[6]},$60',f'World_Start{n}: dc.w {b[0]+184},{b[1]+112}'))
 tables.extend(('World_Bounds: dc.l '+','.join(f'World_Bounds{n}'for n in range(1,2)),'World_Starts: dc.l '+','.join(f'World_Start{n}'for n in range(1,2)),'World_Palettes:'))
 for n in range(1,2):
  tables.append('        dc.l '+','.join(f'World_Pal{n}_{t}'for t in range(4)))
  for t,name in enumerate(('Morning','Day','Evening','Night')):asset(f'World_Pal{n}_{t}',f'palette/World Entrance {name}.bin')
 tables.append('World_ObjectLists:')
 for n in range(1,2):
  tables.append('        dc.l '+','.join(f'World_Objects{n}_{t}'for t in range(4)))
  for t,name in enumerate(('morning','day','sunset','night')):asset(f'World_Objects{n}_{t}',f'objpos/world-{name}.bin')
 (ROOT/'_inc/World Tables.asm').write_text('\n'.join(tables)+'\n');(ROOT/'_inc/World Archive.asm').write_text('\n'.join(archive)+'\n')
 report=dict(runtime_tiles=len(complete)//32,terrain_tiles=len(unique),source_tile_remap=remap,row_bytes=len(output),packed_row_bytes=len(packed),native_asset_bytes=sum(len(v)for v in cache),sections=1,source_phases=[0],source_times=[0,2,4,6]);(ROOT/'levels/world-runtime.json').write_text(json.dumps(report,indent=2)+'\n');print('World native:',{k:v for k,v in report.items()if k!='source_tile_remap'})
if __name__=='__main__':main()
