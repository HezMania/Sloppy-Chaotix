"""Compare staged maps, graphics and collisions against the original source."""
import json,struct
from pathlib import Path
from audit_speed_slider import ROOT,ROM,extract
from merge_collision import NAMES,to_sonic1_angles

def main():
 out=ROOT/'exports/Speed Slider/import';manifest=json.loads((out/'manifest.json').read_text());cases=[]
 shapes=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 shared=[(out/'collide'/n).read_bytes() for n in NAMES]
 protected=set()
 for p in (ROOT/'collide').glob('*.bin'):
  if p.name not in NAMES and p.stat().st_size<=2048:protected.update(p.read_bytes())
 for name,new in zip(NAMES,shared):
  old=(ROOT/'collide'/name).read_bytes();stride=1 if name=='Angle Map.bin' else 16
  assert all(old[i*stride:(i+1)*stride]==new[i*stride:(i+1)*stride] for i in protected),'Existing collision profile changed'
 for info in manifest['levels']:
  n=info['level'];t=0 if info['variant']=='MD' else 2;stem=f"SSZ{n}-{info['variant']}"
  arts,groups,cells,col,bounds=extract(n,t);art=(out/f'artunc/{stem} Terrain.bin').read_bytes();blocks=(out/f'map16/{stem}.bin').read_bytes();chunks=(out/f'map128/{stem}.bin').read_bytes();layout=(out/f'levels/{stem.lower()}.bin').read_bytes()
  indices=[(out/f'collide/{stem} {side}.bin').read_bytes() for side in ('Primary','Secondary')]
  checked=0
  for side,width in ((0,64),(1,4)):
   native_cells=[]
   # Native S3K layout stores row pointers after its eight-byte header.
   for row in range((len(cells[side])+width-1)//width):
    pointer=struct.unpack_from('>H',layout,8+row*4+side*2)[0]
    native_cells.extend(layout[pointer-0x8000:pointer-0x8000+width])
   assert len(native_cells)==len(cells[side]),(stem,side,len(native_cells),len(cells[side]))
   for old,new in set(zip(cells[side],native_cells)):
    for j in range(64):
     source=groups[2+side][old*64+j];target=struct.unpack_from('>H',chunks,new*128+j*2)[0];a=source&1023;b=target&1023
     assert target&0xfc00==((source&0xc00)|((source&0xc000)>>2)|((source&0x3000)<<2)),(stem,'solidity/flip')
     for k in range(4):
      sw=groups[side][a*4+k];tw=struct.unpack_from('>H',blocks,b*8+k*2)[0]
      assert sw&0xf800==tw&0xf800
      assert arts[side][(sw&2047)*32:((sw&2047)+1)*32]==art[(tw&2047)*32:((tw&2047)+1)*32],(stem,side,old,j,k,'tile pixels')
     for axis in range(2):
      source_id=col[axis*1024+a] if not side else 0;target_id=indices[axis][b]
      if not source_id:assert target_id==0
      else:
       assert shared[0][target_id*16:target_id*16+16]==shapes[0][source_id*16:source_id*16+16]
       assert shared[1][target_id*16:target_id*16+16]==shapes[1][source_id*16:source_id*16+16]
       assert shared[2][target_id]==shapes[2][source_id]
     checked+=1
  cases.append(dict(level=n,variant=info['variant'],blocks_checked=checked))
 report=dict(cases=cases,source_pixels_and_solidity_preserved=True,existing_collision_indices_preserved=True)
 (out/'validation.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
