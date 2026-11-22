"""Compile locally editable SSZ scenery programs; reference ROM not used by builds."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 source=json.loads((ROOT/'artunc/SSZ Scenery/source.json').read_text());meta=json.loads((ROOT/'levels/ssz-import.json').read_text())['levels'];folder=ROOT/'artunc/SSZ Scenery'
 archive='; Generated source-faithful SSZ scenery data.\n';labels={};raster_labels={};fine=bytearray();binary=bytearray();pixel_offsets={}
 def data_label(prefix,data):
  nonlocal archive
  key=(prefix,bytes(data))
  if key in labels:return labels[key]
  name=f'SSZ_{prefix}{len(labels)}';path=f'artunc/SSZ Scenery/{name}.bin';(ROOT/path).write_bytes(data);archive+=f'{name}: incbin "{path}"\n        even\n';labels[key]=name;return name
 def raster_label(raster):
  rows=raster['rows'];out=bytearray()
  for i in range(0,len(rows),8):
   band=bytes(208 if v==255 else v*4 for v in rows[i:i+8]);assert len(band)==8
   if len(set(band))==1:out.extend(struct.pack('>H',band[0]))
   else:
    at=fine.find(band)
    if at<0:at=len(fine);fine.extend(band)
    out.extend(struct.pack('>H',0x8000|at))
  return data_label('Raster',out)
 palettes={}
 for key,programs in source['palette_programs'].items():
  name=f'SSZ_PaletteProgram{key}';palettes[key]=name;records=[]
  for program in programs:
   p=data_label('PaletteFrames',struct.pack('>'+str(len(program['frames']))+'H',*program['frames']))
   records.append((program['destination'],len(program['frames']),p))
  archive+=name+f': dc.w {len(records)}\n'
  for destination,length,label in records:archive+=f'        dc.w {destination},{length}\n        dc.l {label}\n'
 archive+='SSZ_PaletteRegionRecords:\n'
 for i in range(0,172,4):
  region=source['palette_regions'].get(str(i))
  if region:
   p=data_label('PaletteBase',struct.pack('>32H',*region['colors']))
   # The table is generated separately below; interspersed labels would break indexing.
  else:p='0'
 regions=[]
 for i in range(0,172,4):
  region=source['palette_regions'].get(str(i));regions.append((data_label('PaletteBase',struct.pack('>32H',*region['colors'])) if region else '0',palettes[region['program']] if region and region['program'] else '0'))
 archive+='SSZ_PaletteRegionPointers:\n'+''.join(f'        dc.l {a},{b}\n' for a,b in regions)
 records=[]
 for stage in source['stages']:
  assert all(len(source['palette_programs'][p])<=6 for p in stage['palette_primary'])
  assert all(not r['program'] or len(source['palette_programs'][r['program']])<=10 for r in source['palette_regions'].values())
  raster=[raster_label(r) for r in stage['rasters']];waves=[]
  for r in stage['rasters']:
   values=[len(r['waves'])]
   for wave in r['waves']:values.extend(wave)
   waves.append(data_label('Waves',struct.pack('>'+str(len(values))+'H',*values)))
  reg=[]
  for state in stage['palette_regions']:reg.append(data_label('PaletteThreshold',b''.join(struct.pack('>hH',*r) for r in state)))
  records.append((stage,raster,waves,reg))
 fine_label=data_label('RasterFine',fine)
 archive+=f'SSZ_RasterFine: equ {fine_label}\nSSZ_ScrollCoefficients: dc.w '+','.join(str(v[0]) for v in source['accumulators'])+'\nSSZ_SceneryRecords:\n'
 for stage,raster,waves,reg in records:
  values=[stage['origin'],stage['split'],stage['base'],*stage['first'],*stage['second'],stage['maxy'],stage['threshold'],*stage['palette_area'],0]
  assert len(values)==12
  archive+='        dc.w '+','.join(map(str,values))+'\n'
  archive+='        dc.l '+','.join([*raster,*[palettes[p] for p in stage['palette_primary']],*reg,*waves])+'\n        dc.l 0,0\n'
 # 24 header bytes + 32 pointer bytes +8 pad =64-byte stage record.
 archive+='SSZ_SourceSine: incbin "artunc/SSZ Scenery/Sine.bin"\n        even\n'
 sine=struct.unpack('>256h',(folder/'Sine.bin').read_bytes())
 assert {w[3] for stage in source['stages'] for r in stage['rasters'] for w in r['waves']} <= {2,3}
 wave_bytes=bytes((-(value*(1<<amplitude)//65536))&255 for amplitude in (2,3) for value in sine)
 (folder/'Wave Sine.bin').write_bytes(wave_bytes)
 archive+='SSZ_WaveSine: incbin "artunc/SSZ Scenery/Wave Sine.bin"\n        even\n'
 animation_tables=[]
 for info in meta:
  n=info['level'];variant=info['variant'];ids={int(k):v for k,v in info['source_tile_remap'].items()};tables=[]
  for index,group in enumerate(source['animations']):
   if index==4 and n<4:continue
   poses=[]
   for pose,image_hex in enumerate(group['frames']):
    image=bytes.fromhex(image_hex);runs=[];pending=bytearray();destination=None
    def flush():
     nonlocal pending,destination
     if not pending:return
     pixels=bytes(pending)
     if pixels not in pixel_offsets:
      binary.extend(bytes((-len(binary))%4));pixel_offsets[pixels]=len(binary);binary.extend(pixels)
     runs.append((pixel_offsets[pixels],destination,len(pixels)))
     pending=bytearray();destination=None
    for tile in range(len(image)//32):
     old=group['destination']+tile
     if old not in ids:flush();continue
     pixels=image[tile*32:tile*32+32]
     dest=ids[old]*32
     if pending and (destination+len(pending)!=dest or len(pending)==128):flush()
     if destination is None:destination=dest
     pending.extend(pixels)
    flush()
    name=f'SSZ_Anim{n}{variant}_{index}_{pose}';archive+=f'{name}: dc.w {len(runs)}\n'
    for offset,dest,length in runs:archive+=f'        dc.l SSZ_AnimationPixels+{offset}\n        dc.w {dest},{length}\n'
    poses.append(name)
   name=f'SSZ_Anim{n}{variant}_{index}';archive+=f'{name}: dc.w {len(poses)},{group["duration"]}\n        dc.l '+','.join(poses)+'\n';tables.append(name)
  name=f'SSZ_Animation{n}{variant}';archive+=f'{name}: dc.w {len(tables)}\n        dc.l '+','.join(tables)+'\n';animation_tables.append(name)
 path='artunc/SSZ Scenery/Animation Pixels.bin';(ROOT/path).write_bytes(binary);archive+=f'SSZ_AnimationPixels: incbin "{path}"\n        even\nSSZ_AnimationSets: dc.l '+','.join(animation_tables)+'\n'
 (ROOT/'_inc/SSZ Scenery Archive.asm').write_text(archive)
 # Auto-scroll updates are unrolled; all pixels remain resident in native VRAM.
 code='; Original fractional X rates, one update per gameplay frame.\nSSZ_UpdateAutoScroll:\n'
 for i,(coefficient,rate) in enumerate(source['accumulators']):
  if rate:code+=f'        {"addi" if rate>0 else "subi"}.l #${abs(rate):X},(v_ssz_scrollstate+{i*4}).w\n'
 code+='        rts\nSSZ_UpdateCameraScroll:\n        ext.l d7\n        asl.l #8,d7\n        asl.l #3,d7\n        moveq #0,d0\n'
 for coefficient in range(1,max(v[0] for v in source['accumulators'])+1):
  code+='        add.l d7,d0\n'
  for i,v in enumerate(source['accumulators']):
   if v[0]==coefficient:code+=f'        add.l d0,(v_ssz_scrollstate+{i*4}).w\n'
 code+='        rts\n'
 (ROOT/'_inc/SSZ Auto Scroll.asm').write_text(code)
 report=dict(stage_time_records=len(records),original_scroll_accumulators=48,raster_fine_bytes=len(fine),native_animation_pixel_bytes=len(binary),palette_programs=len(palettes),tile_animation_sets=len(animation_tables))
 (folder/'build-report.json').write_text(json.dumps(report,indent=2)+'\n');print('SSZ scenery:',report)
if __name__=='__main__':main()
