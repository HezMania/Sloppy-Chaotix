"""Compile editable Chaotix Techno Tower into shared native stage resources."""
import json,struct,re
from pathlib import Path
from build_mm_stage_config import compile_rows,runtime_layout
from import_botanic import nemesis_encode
from kos_encode import encode
ROOT=Path(__file__).resolve().parents[1]
def main(terrain_only=False):
 metadata=json.loads((ROOT/'levels/cttz-import.json').read_text())['levels']
 templates=json.loads((ROOT/'artunc/CTTZ Scenery/mutable-first-tiles.json').read_text())
 mutable={int(k):bytes.fromhex(v)for k,v in templates['source_tiles'].items()};ids=sorted(mutable)
 assert ids==list(range(759,775))
 sources={};roles={};statics={}
 for info in metadata:
  stem=f"CTTZ{info['level']}-{info['variant']}";raw=(ROOT/f'artunc/{stem} Terrain.bin').read_bytes()
  sources[stem]=[raw[i:i+32]for i in range(0,len(raw),32)]
  roles[stem]={v:int(k)for k,v in info['source_tile_remap'].items()if int(k)in mutable}
  statics[stem]={v for i,v in enumerate(sources[stem])if i not in roles[stem]}
 blank=bytes(32);common_static=sorted(set.intersection(*statics.values())-{blank});common=[blank]+[mutable[i]for i in ids]+common_static
 shared={blank:0,**{tile:17+i for i,tile in enumerate(common_static)}}
 (ROOT/'artnem/CTTZ Shared Terrain.bin').write_bytes(nemesis_encode(b''.join(common)))
 # Give matching day/night source roles the same runtime tile address. The
 # two ROM art banks may contain different pixels at that address, while the
 # shared chunk-row definitions remain identical and directly readable.
 stage_private={};stage_translation={}
 for n in range(1,6):
  by_variant={}
  for v in ('MD','SN'):
   info=next(i for i in metadata if i['level']==n and i['variant']==v)
   by_variant[v]={int(k):sources[f'CTTZ{n}-{v}'][i]for k,i in info['source_tile_remap'].items()}
  keys=sorted(set(by_variant['MD'])|set(by_variant['SN']));pairs=[];pair_ids={};translation={}
  for source in keys:
   if source in mutable:translation[source]=ids.index(source)+1;continue
   pair=tuple(by_variant[v].get(source)for v in ('MD','SN'));present=[p for p in pair if p is not None]
   if len(set(present))==1 and present[0] in shared:translation[source]=shared[present[0]];continue
   if pair not in pair_ids:pair_ids[pair]=len(pairs);pairs.append(pair)
   translation[source]=len(common)+pair_ids[pair]
  assert len(common)+len(pairs)<=1408,(n,len(common),len(pairs))
  stage_private[n]={v:[p[i] or blank for p in pairs]for i,v in enumerate(('MD','SN'))};stage_translation[n]=translation
 archive=['; Generated Chaotix Techno Tower resident native terrain.','CTTZ_SharedArt: incbin "artnem/CTTZ Shared Terrain.bin"','        even',f'CTTZ_SharedArtTiles: equ {len(common)}']
 tables=[];cache={};rows=bytearray();rowcache={};translations={};rowsets={};info_by={}
 def asset(label,path,raw=None):
  if raw is not None:(ROOT/path).parent.mkdir(parents=True,exist_ok=True);(ROOT/path).write_bytes(raw)
  raw=(ROOT/path).read_bytes()
  if raw in cache:archive.append(f'{label}: equ {cache[raw]}')
  else:cache[raw]=label;archive.extend((f'{label}: incbin "{path}"','        even'))
 for info in metadata:
  n=info['level'];variant=info['variant'];stem=f'CTTZ{n}-{variant}';tag=f'CTTZ{n}_{variant}';info_by[stem]=info
  unique=stage_private[n][variant]
  remap={editor:stage_translation[n][int(source)]for source,editor in info['source_tile_remap'].items()}
  assert len(common)+len(unique)<=1408,(stem,len(common),len(unique))
  translation={str(k):remap[v]for k,v in map(lambda v:(int(v[0]),v[1]),info['source_tile_remap'].items())};translation.update({str(k):i+1 for i,k in enumerate(ids)});translations[stem]=translation
  blocks=(ROOT/f'map16/{stem} Full.bin').read_bytes();mapped=b''.join(struct.pack('>H',(v&0xf800)|remap[v&2047])for v,in struct.iter_unpack('>H',blocks))
  (ROOT/f'artunc/{stem} Runtime Blocks.bin').write_bytes(mapped)
  chunks=(ROOT/f'map128/{stem} Full.bin').read_bytes();output=compile_rows(mapped,chunks);pointers=[]
  (ROOT/f'artunc/{stem} Rows.bin').write_bytes(output)
  for start in range(0,len(output),512):
   row=output[start:start+512]
   if row not in rowcache:rowcache[row]=len(rows);rows.extend(row)
   pointers.append(f'CTTZ_SharedRows+{rowcache[row]}')
  rowsets[tag]=pointers
  archive.append(f'{tag}_Blocks: equ 0')
  asset(tag+'_Art',f'artnem/{stem} Runtime Terrain.bin',nemesis_encode(b''.join(unique)))
  asset(tag+'_Chunks',f'artunc/{stem} Runtime Chunks.kos',encode(chunks))
  for label,path in [('Layout',f'levels/{stem.lower()}.bin'),('Regions',f'levels/regions/{stem.lower()}.bin')]:asset(tag+'_'+label,f'artunc/{stem} Packed {label}.kos',encode(runtime_layout((ROOT/path).read_bytes())))
  for label in ('Primary','Secondary'):asset(tag+'_'+label,f'collide/{stem} {label}.bin')
  archive.append(tag+'_Rows:')
  for start in range(0,len(pointers),4):archive.append('        dc.l '+','.join(pointers[start:start+4]))
 for label in ('Headers','Layouts','Collisions','Art','RowSets'):
  tables.append('CTTZ_'+label+':')
  for n in range(1,6):
   for v in ('MD','SN'):
    tag=f'CTTZ{n}_{v}'
    if label=='Headers':tables.append(f'        lhead 0,{tag}_Art,0,{tag}_Blocks,{tag}_Chunks,bgm_CTTZ,palid_BBZ')
    elif label=='Layouts':tables.append(f'        dc.l {tag}_Layout,{tag}_Regions')
    elif label=='Collisions':tables.append(f'        dc.l {tag}_Primary,{tag}_Secondary')
    else:tables.append(f'        dc.l {tag}_'+('Rows'if label=='RowSets'else'Art'))
 for n in range(1,6):
  b=info_by[f'CTTZ{n}-MD']['bounds'];tables.extend((f'CTTZ_Bounds{n}: dc.w 4,{b[5]},{b[4]},{b[7]},{b[6]},$60',f'CTTZ_Start{n}: dc.w {b[0]+184},{b[1]+112}'))
 tables.extend(('CTTZ_Bounds: dc.l '+','.join(f'CTTZ_Bounds{n}'for n in range(1,6)),'CTTZ_Starts: dc.l '+','.join(f'CTTZ_Start{n}'for n in range(1,6)),'CTTZ_Palettes:'))
 for n in range(1,6):
  tables.append('        dc.l '+','.join(f'CTTZ_Pal{n}_{t}'for t in range(4)))
  for t,name in enumerate(('Morning','Day','Evening','Night')):asset(f'CTTZ_Pal{n}_{t}',f'palette/Chaotix Techno Tower {n} {name}.bin')
 (ROOT/'levels/cttz-runtime-tile-remaps.json').write_text(json.dumps(dict(common_tiles=len(common),mutable_source_ids=ids,variants=translations),indent=2)+'\n')
 if terrain_only:
  print('CTTZ terrain compiled for source verification');return
 tables.append('CTTZ_ObjectLists:')
 for n in range(1,6):
  tables.append('        dc.l '+','.join(f'CTTZ_Objects{n}_{t}'for t in range(4)))
  for t,name in enumerate(('morning','day','sunset','night')):asset(f'CTTZ_Objects{n}_{t}',f'objpos/cttz{n}-{name}.bin')
 from pack_row_overlaps import pack
 packed_rows,row_positions=pack(bytes(rows))
 archive=[re.sub(r'CTTZ_SharedRows\+(\d+)',lambda m:'CTTZ_SharedRows+'+str(row_positions[int(m[1])]),line)for line in archive]
 asset('CTTZ_SharedRows','artunc/CTTZ Shared Rows.bin',packed_rows)
 # Night differs in a small set of source tiles and decorative block words.
 # Load the day bank once, then apply exact sparse differences at transition.
 for n in range(1,6):
  for field in ('Art','Chunks'):
   label=f'CTTZ{n}_SN_{field}'
   archive=[f'{label}: equ CTTZ{n}_MD_{field}'if line.startswith(label+':')else line for line in archive]
  day=common+stage_private[n]['MD'];night=common+stage_private[n]['SN'];assert len(day)==len(night)
  patch=bytearray()
  for tile,(a,b)in enumerate(zip(day,night)):
   if a!=b:patch.extend(struct.pack('>H',tile*32)+b)
  patch.extend(b'\xff\xff');asset(f'CTTZ{n}_NightArtPatch',f'artunc/CTTZ{n} Night Art Patch.bin',bytes(patch))
  day=(ROOT/f'map128/CTTZ{n}-MD Full.bin').read_bytes();night=(ROOT/f'map128/CTTZ{n}-SN Full.bin').read_bytes();patch=bytearray()
  for offset in range(0,len(day),2):
   if day[offset:offset+2]!=night[offset:offset+2]:patch.extend(struct.pack('>H',offset)+night[offset:offset+2])
  patch.extend(b'\xff\xff');asset(f'CTTZ{n}_NightChunkPatch',f'artunc/CTTZ{n} Night Chunk Patch.bin',bytes(patch))
 for label in ('NightArtPatches','NightChunkPatches'):
  tables.append('CTTZ_'+label+': dc.l '+','.join(f'CTTZ{n}_'+('NightArtPatch'if label=='NightArtPatches'else'NightChunkPatch')for n in range(1,6)))
 low=[];high=[];sound_padding=[]
 for line in archive:
  (low if line.startswith(('CTTZ1_MD_Art:','CTTZ3_MD_Art:')) else sound_padding if line.startswith(('CTTZ4_MD_Art:','CTTZ5_MD_Art:')) else high).append(line)
 (ROOT/'_inc/CTTZ Low Archive.asm').write_text('\n'.join(low)+'\n        even\n')
 (ROOT/'_inc/CTTZ Sound Padding.asm').write_text('\n'.join(sound_padding)+'\n        even\n')
 (ROOT/'_inc/CTTZ Archive.asm').write_text('\n'.join(high)+'\n');(ROOT/'_inc/CTTZ Tables.asm').write_text('\n'.join(tables)+'\n')
 (ROOT/'levels/cttz-runtime-tile-remaps.json').write_text(json.dumps(dict(common_tiles=len(common),mutable_source_ids=ids,variants=translations),indent=2)+'\n')
 print('CTTZ native shared rows',len(rows),'common tiles',len(common))
if __name__=='__main__':
 import sys
 main('--terrain-only' in sys.argv)
