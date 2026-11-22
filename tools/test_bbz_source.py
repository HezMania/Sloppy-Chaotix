"""Independent terrain, tile flags and shared collision checks for all five acts."""
import json,struct
from pathlib import Path
from test_botanic import static_checks
from build_32x_sonic import nemesis
from import_ttz import enigma
from test_terrain import plane
from bbz_source_caps import source_caps
from merge_collision import to_sonic1_angles

ROOT=Path(__file__).resolve().parents[1]

def main():
    first=static_checks()
    reference=ROOT.parent/'chaotix-master'
    folder=reference/'src/stages/botanic_base'
    rom=(reference/'out/chaotix.32x').read_bytes()
    shapes=(bytes(16-v for v in rom[0x22d000:0x22e000]),bytes(16-v for v in rom[0x22c000:0x22d000]),rom[0x22e000:0x22e100])
    shapes=to_sonic1_angles(shapes)
    shared=[(ROOT/'collide'/name).read_bytes() for name in ('Collision Array (Normal).bin','Collision Array (Rotated).bin','Angle Map.bin')]
    checked=first['source_chunk_blocks_checked']
    for level in range(2,6):
        zone=f'BBZ{level}'
        art=nemesis((ROOT/f'artnem/{zone} Terrain.bin').read_bytes())
        assert art==(ROOT/f'artunc/{zone} Terrain.bin').read_bytes()
        blocks=(ROOT/f'map16/{zone}.bin').read_bytes()
        chunks=(ROOT/f'map128/{zone}.bin').read_bytes()
        native_collision=[(ROOT/f'collide/{zone} {side}.bin').read_bytes() for side in ('Primary','Secondary')]
        source_collision=(folder/f'Collision ({"1, 2" if level<3 else "3, 4, 5"}).bin').read_bytes()
        caps=source_caps(rom,level)
        native_caps=(ROOT/f'levels/bbz{level} Caps.bin').read_bytes() if caps else b''
        for side,width in (('FG',64),('BG',4)):
            secondary='Secondary (1, 2)' if level<3 else f'Secondary ({level})'
            old_art=b''.join(nemesis((folder/f'{side} Art {n}.bin').read_bytes()) for n in ('Primary',secondary))
            old_blocks=b''.join(enigma((folder/f'{side} Blocks {n}.bin').read_bytes()) for n in ('Primary',secondary))
            old_chunks=b''.join(enigma((folder/f'{side} Chunks {n}.bin').read_bytes()) for n in ('Primary',f'Secondary ({level})' if side=='FG' else secondary))
            old_cells=enigma((folder/(f'FG Layout ({level}).bin' if side=='FG' else f'BG Layout ({"1, 2" if level<3 else level}).bin')).read_bytes())[:width*32]
            cells=b''.join(plane((ROOT/f'levels/bbz{level}.bin').read_bytes(),side=='BG'))
            assert len(cells)==len(old_cells)
            pairs=set(zip(old_cells,cells))
            if side=='FG' and caps:
                pairs.update(zip(bytes(c for location in caps for state in location for c in state),native_caps))
            for old,new in pairs:
                for index in range(64):
                    ow=struct.unpack_from('>H',old_chunks,old*128+index*2)[0]
                    nw=struct.unpack_from('>H',chunks,new*128+index*2)[0]
                    assert ow&0xc00==nw&0xc00
                    assert ow>>12==((nw>>12&3)<<2)|(nw>>14)
                    ob,nb=ow&1023,nw&1023
                    for corner in range(4):
                        ot=struct.unpack_from('>H',old_blocks,ob*8+corner*2)[0]
                        nt=struct.unpack_from('>H',blocks,nb*8+corner*2)[0]
                        assert ot&0xf800==nt&0xf800
                        assert old_art[(ot&2047)*32:(ot&2047)*32+32]==art[(nt&2047)*32:(nt&2047)*32+32]
                    if side=='FG':
                        for path in range(2):
                            oi=source_collision[path*1024+ob];ni=native_collision[path][nb]
                            assert (oi==0)==(ni==0)
                            if oi:
                                for a,b,size in zip(shapes,shared,(16,16,1)):
                                    assert a[oi*size:(oi+1)*size]==b[ni*size:(ni+1)*size]
                    checked+=1
    print(json.dumps(dict(levels=5,source_blocks_checked=checked,both_collision_planes=True,passage_variants=True)))

if __name__=='__main__':main()
