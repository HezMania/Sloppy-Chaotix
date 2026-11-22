"""Compile editable Island source palette/raster programs, no reference reads."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 folder=ROOT/'artunc/Island Scenery';source=json.loads((folder/'source.json').read_text());asm='; Generated source-exact Island scenery.\n';cache={};fine=bytearray()
 def blob(kind,raw):
  nonlocal asm
  key=(kind,bytes(raw))
  if key in cache:return cache[key]
  label='Island_'+kind+str(len(cache));path=f'artunc/Island Scenery/{label}.bin';(ROOT/path).write_bytes(raw);asm+=f'{label}: incbin "{path}"\n        even\n';cache[key]=label;return label
 programs={}
 for key,groups in source['programs'].items():
  entries=[]
  for g in groups:
   raw=struct.pack('>'+str(len(g['values'])*2+2)+'H',*[v for pair in g['values']for v in pair],g['ending'],0);entries.append((g['destination'],blob('PaletteFrames',raw)))
  label='Island_PaletteSet'+str(len(programs));programs[key]=label;asm+=label+f': dc.w {len(entries)}\n'
  for dest,p in entries:asm+=f'        dc.w {dest}\n        dc.l {p}\n'
 records=[]
 for r in source['records']:
  rows=r['raster'];raw=bytearray()
  for at in range(0,len(rows),8):
   band=bytes(184 if v==255 else v*4 for v in rows[at:at+8])
   if len(set(band))==1:raw.extend(struct.pack('>H',band[0]))
   else:
    p=fine.find(band)
    if p<0:p=len(fine);fine.extend(band)
    raw.extend(struct.pack('>H',0x8000|p))
  records.append((r,blob('Raster',raw)))
 f=blob('RasterFine',fine);asm+=f'Island_RasterFine equ {f}\nIsland_SceneryRecords:\n'
 for r,p in records:asm+=f'        dc.w {r["background"][0]},{r["background"][1]},{r["divisor"]},0\n        dc.l {p},{programs[r["palette_program"]]}\n        dc.l 0,0,0,0\n'
 (ROOT/'_inc/Island Scenery Archive.asm').write_text(asm);(folder/'build-report.json').write_text(json.dumps(dict(sections=5,accumulators=22,native_animation_bytes=0,bytes=sum(len(k[1])for k in cache),raster_fine_bytes=len(fine)),indent=2)+'\n');print('Island scenery:',sum(len(k[1])for k in cache),'binarybytes; no native tileanimations')
if __name__=='__main__':main()
