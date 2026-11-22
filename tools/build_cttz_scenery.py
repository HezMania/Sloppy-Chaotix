"""Build CTTZ palette/raster/resident animation data from editable local files."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 folder=ROOT/'artunc/CTTZ Scenery';src=json.loads((folder/'source.json').read_text());assert src['attraction']==3
 runtime=ROOT/'levels/cttz-runtime-tile-remaps.json'
 if runtime.exists():maps=json.loads(runtime.read_text())['variants']
 else:
  meta=json.loads((ROOT/'levels/cttz-import.json').read_text())['levels'];maps={f'CTTZ{v["level"]}-{v["variant"]}':v['source_tile_remap']for v in meta}
 asm='; Generated CTTZ scenery; normal build never reads reference ROM.\n';cache={};fine=bytearray()
 def blob(prefix,raw):
  nonlocal asm
  key=(prefix,bytes(raw))
  if key in cache:return cache[key]
  label='CTTZ_'+prefix+str(len(cache));file=f'artunc/CTTZ Scenery/{label}.bin';(ROOT/file).write_bytes(raw);asm+=f'{label}: incbin "{file}"\n        even\n';cache[key]=label;return label
 atlas=(folder/'Animation Pixels.bin').read_bytes();assert len(atlas)==2048
 atlas_label=blob('Atlas',atlas);asm+=f'CTTZ_AtlasSource: dc.l {atlas_label}\n'
 pals={}
 for key,programs in src['programs'].items():
  entries=[]
  for g in programs:
   raw=struct.pack('>'+str(len(g['values'])*2+2)+'H',*[v for pair in g['values']for v in pair],g['ending'],0);entries.append((g['destination'],blob('PaletteFrames',raw)))
  label='CTTZ_Palette'+key;pals[key]=label;asm+=label+f': dc.w {len(entries)}\n'
  for dest,p in entries:asm+=f'        dc.w {dest}\n        dc.l {p}\n'
 records=[]
 for stage in src['stages']:
  raw=bytearray();rows=stage['raster'];assert len(rows)%8==0
  for i in range(0,len(rows),8):
   band=bytes(208 if v==255 else v*4 for v in rows[i:i+8])
   if len(set(band))==1:raw.extend(struct.pack('>H',band[0]))
   else:
    at=fine.find(band)
    if at<0:at=len(fine);fine.extend(band)
    raw.extend(struct.pack('>H',0x8000|at))
  raster=blob('Raster',raw);mapping=maps[f'CTTZ{stage["level"]}-'+('MD'if stage['time']!=3 else'SN')];animations=[]
  for pose in src['animations']:
   runs=[];current=None
   for tile in range(pose['bytes']//32):
    source=0xffff9000+pose['source_offset']+tile*32;dest=int(mapping[str(pose['destination']+tile)])*32
    if current and current[0]+current[2]==source and current[1]+current[2]==dest:current[2]+=32
    else:
     if current:runs.append(current)
     current=[source,dest,32]
   if current:runs.append(current)
   data=bytearray(struct.pack('>HH',pose['duration'],len(runs)))
   for source,dest,size in runs:
    ptr=(source&0xffffff)>>1;words=size//2;commands=[0x9300|(words&255),0x9400|(words>>8),0x9500|(ptr&255),0x9600|(ptr>>8&255),0x9700|(ptr>>16&127),0x4000|(dest&0x3fff),0x80|(dest>>14)];data.extend(struct.pack('>7H',*commands))
   animations.append(blob('AnimationPose',data))
  table_key=','.join(animations);label='CTTZ_AnimationSet'+str(len(records));asm+=label+': dc.l '+table_key+'\n';records.append((stage,raster,label))
 fine_label=blob('RasterFine',fine);asm+=f'CTTZ_RasterFine: equ {fine_label}\nCTTZ_SceneryRecords:\n'
 for stage,raster,animation in records:
  b=stage['background'];f=stage['foreground'];values=[b[0],b[1],b[6],f[0],f[1],0,0,0]
  asm+='        dc.w '+','.join(map(str,values))+'\n        dc.l '+','.join([raster,*[pals[p]for p in stage['programs']],animation])+'\n        dc.l 0,0,0,0,0,0,0\n'
 #16header+20pointers+28padding=64bytes.
 (ROOT/'_inc/CTTZ Scenery Archive.asm').write_text(asm);report=dict(variants=20,atlas_bytes=2048,accumulators=49,source_programs=len(pals),local_binary_bytes=sum(len(k[1])for k in cache),raster_fine_bytes=len(fine));(folder/'build-report.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
