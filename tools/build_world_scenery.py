"""Compile local exact World Entrance palette/raster data."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 folder=ROOT/'artunc/World Scenery';src=json.loads((folder/'source.json').read_text());asm='; Generated World Entrance source programs.\n';cache={}
 def blob(kind,raw):
  nonlocal asm
  key=bytes(raw)
  if key in cache:return cache[key]
  label=f'World_{kind}{len(cache)}';path=f'artunc/World Scenery/{label}.bin';(ROOT/path).write_bytes(raw);asm+=f'{label}: incbin "{path}"\n even\n';cache[key]=label;return label
 programs={}
 for key,groups in src['programs'].items():
  entries=[]
  for g in groups:
   raw=struct.pack('>'+str(len(g['values'])*2+2)+'H',*[v for pair in g['values']for v in pair],g['ending'],0);entries.append((g['destination'],blob('PaletteFrames',raw)))
  label='World_PaletteSet'+str(len(programs));programs[key]=label;asm+=label+f': dc.w {len(entries)}\n'
  for dest,p in entries:asm+=f' dc.w {dest}\n dc.l {p}\n'
 initial=blob('Initial',struct.pack('>11I',*src['initial_accumulators']));asm+=f'World_InitialAccumulators equ {initial}\n'
 light=blob('LightDest',struct.pack('>32H',*src['light_destinations']));asm+=f'World_LightDestinations equ {light}\n'
 records=[];fine=bytearray()
 for r in src['records']:
  rasters=[]
  for rows in r['raster']:
   # All World programs are constant throughout8px bands.
   words=[]
   for at in range(0,256,8):
    band=bytes(44 if v==255 else 64 if v==254 else v*4 for v in rows[at:at+8])
    if len(set(band))==1:words.append(band[0])
    else:
     offset=fine.find(band)
     if offset<0:offset=len(fine);fine.extend(band)
     words.append(0x8000|offset)
   rasters.append(blob('Raster',struct.pack('>32H',*words)))
  regional=blob('Regional',b''.join(struct.pack('>32H',*p)for p in r['regional_palettes']))
  lights=blob('Lights',b''.join(struct.pack('>32H',*p)for p in r['light_colors']))
  label=f'World_Time{r["time"]}';records.append(label);asm+=label+':\n dc.l '+','.join(rasters)+'\n dc.l '+regional+','+lights+','+','.join(programs[p]for p in r['programs'])+'\n'
 f=blob('RasterFine',fine);asm+=f'World_RasterFine equ {f}\n'
 asm+='World_SceneryRecords: dc.l '+','.join(records)+'\n'
 (ROOT/'_inc/World Scenery Archive.asm').write_text(asm);(folder/'build-report.json').write_text(json.dumps(dict(native_binary_bytes=sum(len(k)for k in cache),accumulator_bytes=48,time_variants=4),indent=2)+'\n');print('World scenerybinary',sum(len(k)for k in cache))
if __name__=='__main__':main()
