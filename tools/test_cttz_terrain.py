"""Independent source tile/priority/flip and shared collision proofs."""
import json,struct,re,hashlib
from pathlib import Path
from audit_cttz import ROOT,ROM,extract,entry
from build_32x_sonic import nemesis
from convert_ghz_chunks import kos_decode
from merge_collision import NAMES,to_sonic1_angles

def main():
 shared=[(ROOT/'collide'/n).read_bytes()for n in NAMES]
 baseline=(ROOT/'TEMPfolder/mm-release76.32x').read_bytes();listing=(ROOT/'TEMPfolder/mm-release76.lst').read_text()
 for label,name in (('AngleMap','Angle Map.bin'),('CollArray1','Collision Array (Normal).bin'),('CollArray2','Collision Array (Rotated).bin')):
  offset=int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16);raw=(ROOT/'collide'/name).read_bytes()
  # Later zones may fill unused global slots; every existing level index must
  # still resolve to precisely the same normal/rotated profile and angle.
  old=baseline[offset:offset+len(raw)];stride=1 if len(raw)==256 else 16
  referenced={0}
  for path in (ROOT/'collide').glob('*.bin'):
   if path.name in NAMES or path.name.startswith(('Island','World')) or path.stat().st_size>2048:continue
   referenced.update(path.read_bytes())
  for index in referenced:
   assert old[index*stride:(index+1)*stride]==raw[index*stride:(index+1)*stride],(label,'Existing collision profile changed',index)
 original=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 mutable={int(k):bytes.fromhex(v)for k,v in json.loads((ROOT/'artunc/CTTZ Scenery/mutable-first-tiles.json').read_text())['source_tiles'].items()}
 common=nemesis((ROOT/'artnem/CTTZ Shared Terrain.bin').read_bytes());checks=0;contacts=0;cases=[]
 metadata=json.loads((ROOT/'levels/cttz-import.json').read_text())['levels']
 for n in range(1,6):
  for time in range(4):
   variant='MD'if time<3 else'SN';stem=f'CTTZ{n}-{variant}'
   arts,groups,cells,collision,bounds=extract(n,time);sourceart=bytes(arts[0]+arts[1]);bg_offset=len(arts[0])//32 if arts[1] else 0
   art=bytearray(common+nemesis((ROOT/f'artnem/CTTZ{n}-MD Runtime Terrain.bin').read_bytes()));runtime=(ROOT/f'artunc/{stem} Rows.bin').read_bytes()
   chunks=bytearray(kos_decode((ROOT/f'artunc/CTTZ{n}-MD Runtime Chunks.kos').read_bytes()))
   if time==3:
    for field,target,width in (('Art',art,32),('Chunk',chunks,2)):
     patch=(ROOT/f'artunc/CTTZ{n} Night {field} Patch.bin').read_bytes();cursor=0
     while True:
      offset=struct.unpack_from('>H',patch,cursor)[0];cursor+=2
      if offset==65535:break
      target[offset:offset+width]=patch[cursor:cursor+width];cursor+=width
     assert cursor==len(patch),(stem,'Patch terminator')
   assert art==common+nemesis((ROOT/f'artnem/{stem} Runtime Terrain.bin').read_bytes()),(stem,'Night art patch')
   assert chunks==(ROOT/f'map128/{stem} Full.bin').read_bytes(),(stem,'Night chunk patch')
   layout=kos_decode((ROOT/f'artunc/{stem} Packed Layout.kos').read_bytes());assert len(layout)==4096 and struct.unpack_from('>2H',layout)==(32,4)
   indices=[(ROOT/f'collide/{stem} {s}.bin').read_bytes()for s in ('Primary','Secondary')]
   for side,width in ((0,32),(1,4)):
    native=[];height=struct.unpack_from('>H',layout,4+side*2)[0]
    for y in range(height):
     p=struct.unpack_from('>H',layout,8+y*4+side*2)[0]-0x8000;native.extend(layout[p:p+width])
    mapping=metadata[(n-1)*2+int(time==3)]['source_chunk_remaps'][side]
    expected_cells=[mapping[str(v)]for v in cells[side]]
    assert native==expected_cells[:len(native)]and not any(expected_cells[len(native):]),(stem,'Layout remap',side)
    for old,new in set(zip(cells[side],native)):
     for j,sw in enumerate(groups[2+side][old*64:(old+1)*64]):
      block=groups[side][(sw&1023)*4:(sw&1023)*4+4]
      for y in range(2):
       for x in range(2):
        v=block[(1-y if sw&0x800 else y)*2+(1-x if sw&0x400 else x)]^((sw&0xc00)<<1)
        actual=struct.unpack_from('>H',runtime,new*512+((j//8*2+y)*16+j%8*2+x)*2)[0]
        assert actual&0xf800==v&0xf800,(stem,side,old,j,'Flags')
        sourceid=(v&2047)+(bg_offset if side else 0)
        expected=mutable.get(sourceid,sourceart[sourceid*32:sourceid*32+32]);assert expected==art[(actual&2047)*32:(actual&2047)*32+32],(stem,side,old,j,'Pixels')
        checks+=1
      target=struct.unpack_from('>H',chunks,new*128+j*2)[0]&1023
      for plane in (0,1):
       a=collision[(sw&1023)+plane*1024];b=indices[plane][target]
       if not a:
        assert not b,(stem,'Empty collision must remain empty');contacts+=1;continue
       assert original[0][a*16:a*16+16]==shared[0][b*16:b*16+16]and original[1][a*16:a*16+16]==shared[1][b*16:b*16+16]and original[2][a]==shared[2][b],(stem,'Collision',a,b)
       contacts+=1
   palette=(ROOT/'palette'/f'Chaotix Techno Tower {n} {("Morning","Day","Evening","Night")[time]}.bin').read_bytes()
   p=entry('StagePalettes',n,time);assert palette==ROM[p:p+128]
   cases.append(dict(level=n,time=time,tiles=len(art)//32,foreground_width=32,background_width=4,background_rows=8))
 report=dict(variants=cases,original_tile_checks=checks,shared_collision_checks=contacts,source_exact=True,new_collision_shapes=0,existing_level_collision_profiles_identical_to_previous_release=True,baseline_sha256=hashlib.sha256(baseline).hexdigest())
 (ROOT/'32x/generated/test-cttz-terrain.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS CTTZ terrain',checks,'tilewords',contacts,'collisionprofiles')
if __name__=='__main__':main()
