"""Independent original MM foreground/background art and transition decoder checks."""
import hashlib,json,struct
from pathlib import Path
from audit_marina_madness import ROOT,extract
from build_32x_sonic import nemesis

def unpack(raw):
 out=bytearray();i=0
 while True:
  count=struct.unpack_from('>h',raw,i)[0];i+=2
  if not count:assert i==len(raw);return bytes(out)
  if count<0:out.extend(raw[i:i+2]*-count);i+=2
  else:out.extend(raw[i:i+count*2]);i+=count*2

def main():
 report=[];checks=0
 mutable={int(k):bytes.fromhex(v) for k,v in json.loads((ROOT/'artunc/MM Scenery/mutable-first-tiles.json').read_text())['source_tiles'].items()}
 common=nemesis((ROOT/'artnem/MM Shared Terrain.bin').read_bytes())
 remaps=json.loads((ROOT/'levels/mm-runtime-tile-remaps.json').read_text())
 for n in range(1,6):
  arts,groups,cells,collision,bounds=extract(n,0)
  stem=f'MM{n}-MD';art=common+nemesis((ROOT/f'artnem/{stem} Runtime Terrain.bin').read_bytes())
  runtime=(ROOT/f'artunc/{stem} Rows.bin').read_bytes()
  full=(ROOT/f'artunc/{stem} Runtime Chunk Source.bin').read_bytes()
  encoded=(ROOT/f'artunc/{stem} Runtime Chunks.bin').read_bytes();decoded=unpack(encoded)
  assert decoded==full[:len(decoded)] and not any(full[len(decoded):])
  for kind in ('Layout','Regions'):
   packed=(ROOT/f'artunc/{stem} Packed {kind}.bin').read_bytes()
   raw=(ROOT/f'artunc/{stem} Runtime {kind}.bin').read_bytes()
   assert unpack(packed)==raw and len(raw)==4096,(stem,kind,'Layout transition RLE')
  layout=(ROOT/f'artunc/{stem} Runtime Layout.bin').read_bytes()
  assert struct.unpack_from('>2H',layout)==(32,32)
  sourceart=bytes(arts[0]+arts[1])
  assert len(arts[1])==0 # MM reuses one native art/block/chunk namespace.
  seen=set()
  for side in (0,1):
   width=32;h=struct.unpack_from('>H',layout,4+side*2)[0]
   native=[]
   for y in range(h):
    p=struct.unpack_from('>H',layout,8+y*4+side*2)[0]-0x8000
    native+=layout[p:p+width]
   assert len(native)==len(cells[side]) and h<=64
   for old,new in set(zip(cells[side],native)):
    if (side,old,new) in seen:continue
    seen.add((side,old,new))
    for j,sw in enumerate(groups[2+side][old*64:(old+1)*64]):
     block=groups[side][(sw&1023)*4:(sw&1023)*4+4]
     for y in range(2):
      for x in range(2):
       v=block[(1-y if sw&0x800 else y)*2+(1-x if sw&0x400 else x)]^((sw&0xc00)<<1)
       at=new*512+((j//8*2+y)*16+j%8*2+x)*2
       actual=struct.unpack_from('>H',runtime,at)[0]
       assert actual&0xf800==v&0xf800,(n,side,old,j,'Tile flags',hex(v),hex(actual))
       a=mutable.get(v&2047,sourceart[(v&2047)*32:(v&2047)*32+32])
       b=art[(actual&2047)*32:(actual&2047)*32+32]
       assert a==b,(n,side,old,j,'Original native tile pixels',v&2047,actual&2047)
       checks+=1
  # Blank renderer rows always remain transparent; animation slots cannot own0.
  assert art[:32]==bytes(32)
  report.append(dict(level=n,source_layout_cells=list(map(len,cells)),runtime_tiles=len(art)//32,chunk_rle_bytes=len(encoded),expanded_chunk_bytes=len(decoded)))
 result=dict(variants=report,original_tile_checks=checks,all_fg_bg_pixels_and_flags_exact=True,transition_rle_roundtrip=True)
 (ROOT/'32x/generated/test-mm-terrain.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
