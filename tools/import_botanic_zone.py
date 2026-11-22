"""Import the five daytime Botanic Base stages without changing reference files."""
import json,struct
from pathlib import Path
from build_32x_sonic import nemesis
from import_ttz import enigma
from import_botanic import nemesis_encode
from convert_ghz_chunks import layout
from merge_collision import merge,NAMES,to_sonic1_angles
from bbz_source_caps import source_caps

ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master'
# Reserved engine IDs for the remaining source interactions, not substitutes.
EXTRA={0x6c:0x12,0x70:0x13,0xa0:0x14,0xa8:0x16,0xac:0x1b,
       0x104:0x1d,0x134:0x1e,0x170:0x20,0x218:0x2a,0x224:0x2c,
       0x228:0x2d,0x274:0x2f,0x294:0x30,0x2e0:0x31}

def stage(rom,number):
    folder=REF/'src/stages/botanic_base'
    suffix='Secondary (1, 2)' if number<3 else f'Secondary ({number})'
    caps=source_caps(rom,number);cap_remap=None
    terrain=bytearray();blocks=[bytes(8)];chunks=[bytes(128)]
    block_ids={};chunk_ids={bytes(128):0};primary=[0];secondary=[0];planes={}
    collision=(folder/f'Collision ({"1, 2" if number<3 else "3, 4, 5"}).bin').read_bytes()
    for side,width in (('FG',64),('BG',4)):
        art=b''.join(nemesis((folder/f'{side} Art {name}.bin').read_bytes()) for name in ('Primary',suffix))
        tile_offset=len(terrain)//32;terrain.extend(art)
        definitions=b''.join(enigma((folder/f'{side} Blocks {name}.bin').read_bytes()) for name in ('Primary',suffix))
        source_chunks=b''.join(enigma((folder/f'{side} Chunks {name}.bin').read_bytes())
                              for name in ('Primary',f'Secondary ({number})' if side=='FG' else suffix))
        cells=enigma((folder/(f'FG Layout ({number}).bin' if side=='FG' else f'BG Layout ({"1, 2" if number<3 else number}).bin')).read_bytes())
        remap={}
        needed=set(cells)
        if side=='FG':needed.update(c for states in caps for state in states for c in state)
        for old_chunk in sorted(needed):
            words=[]
            for word, in struct.iter_unpack('>H',source_chunks[old_chunk*128:old_chunk*128+128]):
                old_block=word&1023
                image=struct.pack('>4H',*((v&0xf800)|((v&2047)+tile_offset)
                                       for v, in struct.iter_unpack('>H',definitions[old_block*8:old_block*8+8])))
                first=collision[old_block] if side=='FG' else 0
                second=collision[1024+old_block] if side=='FG' else 0
                key=(image,first,second)
                if key not in block_ids:
                    block_ids[key]=len(blocks);blocks.append(image);primary.append(first);secondary.append(second)
                flags=(word&0xc00)|((word&0xc000)>>2)|((word&0x3000)<<2)
                words.append(flags|block_ids[key])
            image=struct.pack('>64H',*words)
            if image not in chunk_ids:chunk_ids[image]=len(chunks);chunks.append(image)
            remap[old_chunk]=chunk_ids[image]
        if side=='FG':cap_remap=[[[remap[c] for c in state] for state in states] for states in caps]
        # The last source row in Levels 3-5 is below the original camera bound.
        # Native layouts have 32 row pointers; retain every reachable row.
        planes[side]=[[remap[c] for c in cells[y:y+width]] for y in range(0,min(len(cells),width*32),width)]
    tiles=sorted({v&2047 for block in blocks for v, in struct.iter_unpack('>H',block)})
    tile_ids={old:new for new,old in enumerate(tiles)}
    terrain=b''.join(terrain[old*32:old*32+32] for old in tiles)
    blocks=b''.join(struct.pack('>4H',*((v&0xf800)|tile_ids[v&2047] for v, in struct.iter_unpack('>H',block))) for block in blocks)
    assert len(terrain)<=0x9880 and len(blocks)<=0x1800 and len(chunks)<=256,(number,len(terrain),len(blocks),len(chunks))
    entry=0x2b4b74+number*8+2;pointer=entry+struct.unpack_from('>h',rom,entry)[0]
    foreground=struct.unpack_from('>I',rom,pointer)[0]-0x700000
    x,y,width,height,right,left,bottom,top=struct.unpack_from('>HHBB4H',rom,foreground)
    entry=0x2b32b0+number*8+2;palette=entry+struct.unpack_from('>h',rom,entry)[0]
    original=list(struct.iter_unpack('>4H',(folder/f'Objects ({number}, Day).bin').read_bytes()[:-2]))
    placements=[];ignored=[]
    for px,py,kind,subtype in original:
        if kind==0x24:
            mask,pattern=subtype>>8,subtype&255
            assert mask<16 and pattern<32
            placements.append((px,py,0x0e+(pattern>>4),(mask<<4)|(pattern&15)))
        elif kind==0x10c:placements.append((px,py,0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,8:6}.get(subtype&255,6)))
        elif kind==0x164:placements.append((px,py,4,subtype>>8))
        elif kind in (0x54,0x5c,0x60):
            placements.append((px,py|(0x4000 if kind==0x60 else 0),0x36,0x10 if kind in (0x5c,0x60) else 0))
        elif kind==0x1c8:placements.append((px,py,0x0d,0))
        elif kind in (0x194,0x1ac,0x288):placements.append((px,py,{0x194:8,0x1ac:9,0x288:10}[kind],0))
        elif kind in (0xb0,0xb8,0x118):placements.append((px,py,{0xb0:5,0xb8:6,0x118:7}[kind],subtype&255))
        elif kind==0x30:placements.append((px,py,0x7a,0))
        elif kind==0x210:ignored.append(dict(x=px,y=py,kind=kind,reason='Original no-op handler; no collision or graphics'))
        else:placements.append((px,py,EXTRA[kind],subtype&255))
    assert len(placements)<255
    data={f'artunc/BBZ{number} Terrain.bin':terrain,f'artnem/BBZ{number} Terrain.bin':nemesis_encode(terrain),
          f'map16/BBZ{number}.bin':blocks,f'map128/BBZ{number}.bin':b''.join(chunks).ljust(32768,b'\0'),
          f'levels/bbz{number}.bin':layout(planes['FG'],planes['BG'],0x8000),
          f'levels/regions/bbz{number}.bin':layout([[0]*64 for _ in planes['FG']],[[0]*4 for _ in planes['BG']],0x9000),
          f'collide/BBZ{number} Primary.bin':bytes(primary).ljust(1024,b'\0'),
          f'collide/BBZ{number} Secondary.bin':bytes(secondary).ljust(1024,b'\0'),
          f'palette/Botanic Base {number} Day.bin':rom[palette:palette+128],
          f'startpos/bbz{number}.bin':struct.pack('>HH',x+0xb8,y+0x70),
          f'objpos/bbz{number}.bin':b''.join(struct.pack('>HHBB',px,py,k|128,t) for px,py,k,t in sorted(placements))+bytes.fromhex('ffff00000000')}
    info=dict(level=number,source_objects=original,placements=len(placements),ignored=ignored,
              terrain_tiles=len(terrain)//32,blocks=len(blocks)//8,chunks=len(chunks),
              bounds=dict(left=left,right=right,top=top,bottom=bottom),start=[x+0xb8,y+0x70],
              source_palette=palette,tile_remap=tile_ids,caps=cap_remap)
    if caps:data[f'levels/bbz{number} Caps.bin']=bytes(c for states in cap_remap for state in states for c in state)
    return data,info

def main():
    rom=(REF/'out/chaotix.32x').read_bytes();assets={};manifest=[];indices=[]
    for number in range(2,6):
        data,info=stage(rom,number);assets.update(data);manifest.append(info)
        indices.extend(data[f'collide/BBZ{number} {side}.bin'] for side in ('Primary','Secondary'))
    reserved=b''.join((ROOT/'collide'/name).read_bytes() for name in ('GHZ.bin','TTZ Primary.bin','TTZ Secondary.bin','BBZ Primary.bin','BBZ Secondary.bin'))
    shapes=[bytes(16-v for v in rom[0x22d000:0x22e000]),bytes(16-v for v in rom[0x22c000:0x22d000]),rom[0x22e000:0x22e100]]
    shapes=to_sonic1_angles(shapes)
    shared,converted,remap=merge([(ROOT/'collide'/name).read_bytes() for name in NAMES],shapes,indices,reserved)
    for name,data in zip(NAMES,shared):assets['collide/'+name]=data
    for index,number in enumerate(range(2,6)):
        for side,data in zip(('Primary','Secondary'),converted[index*2:index*2+2]):assets[f'collide/BBZ{number} {side}.bin']=data
    for name,data in assets.items():(ROOT/name).write_bytes(data)
    (ROOT/'levels/bbz-zone-import.json').write_text(json.dumps(dict(levels=manifest,collision_remap=remap,extra_native_ids=EXTRA),indent=2)+'\n')
    # Preserve the existing Level 1 ring placements while the later levels use
    # one persistent state byte per original four-ring group.
    offsets=[]
    for pattern in range(32):
        offsets.extend(((0,0),*(struct.unpack_from('>hh',rom,0x121a4+pattern*16+n*4) for n in range(3))))
    (ROOT/'artunc/BBZ Scenery/Ring Offsets.bin').write_bytes(b''.join(struct.pack('>hh',*v) for v in offsets))
    print(json.dumps([dict(level=v['level'],tiles=v['terrain_tiles'],blocks=v['blocks'],chunks=v['chunks'],placements=v['placements']) for v in manifest]))

if __name__=='__main__':main()

