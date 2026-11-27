"""Import the exact native-plane replacements used by SSZ/CTTZ boss intros.

This writes independent arena assets, not the existing editable stage assets.
The live engine must opt into these files on an encounter transition.
"""
import hashlib, json, struct
from pathlib import Path
from audit_island import ROOT, ROM, entry, L, ptr
from audit_cttz import addr
from build_32x_sonic import nemesis
from import_ttz import enigma
from import_botanic import nemesis_encode
from import_marina_madness import layout
from merge_collision import NAMES, to_sonic1_angles
from build_ssz_stage_config import compile_rows
from kos_encode import encode as kos_encode

OUT = ROOT / 'artunc/Chaotix Boss Arenas'
CASES = {
    'SSZ': dict(attraction=1, stage=5, camera='unk_9BDE18',
                bg_camera='unk_9BDE26', palette='off_9BA55C',
                blocks=('byte_94C26E', None),
                chunks=('byte_95309A', 'byte_9633EE'),
                cells=('byte_9566FC', 'byte_963548'),
                collision='byte_954B54',
                start=[0x100, 0x150], start_source='sub_8AEE0E'),
    'CTTZ': dict(attraction=3, stage=6, camera='unk_9BDE34',
                 bg_camera=None, palette='off_9BA354',
                 blocks=('byte_97FEA4', None),
                 chunks=('byte_984B1E', None),
                 cells=('byte_987AD2', None),
                 start=[0x140, 0x178], start_source='sub_8AF35A'),
    'Kai': dict(attraction=7, stage=2, time=0,
                start=[0x200,0x2D0], start_source='Obj2_0080 rotating main-fight field; floor $300',
                fight_bounds=[0xC8,0x1F8,0xB0,0x258]),
}


def decode(label):
    return enigma(ROM[addr(label):])


def source_art(a, n):
    p = entry('StageArtIndex', a, n, 1)
    arts = [bytearray(), bytearray()]
    side = 0
    while True:
        v = L(p); p += 4
        if v == 0xffffffff: return arts
        if not v: side = 1
        else: arts[side].extend(nemesis(ROM[ptr(v):]))


def camera(label):
    return list(struct.unpack_from('>HHBB4H', ROM, addr(label)))


def source_collision_shapes():
    return to_sonic1_angles([
        bytes(16-v for v in ROM[0x22d000:0x22e000]),
        bytes(16-v for v in ROM[0x22c000:0x22d000]),
        ROM[0x22e000:0x22e100],
    ])

def ensure_boss_collision_profile():
    """Reuse one unreferenced index, keeping all live profiles and table sizes."""
    paths=[ROOT/'collide'/n for n in NAMES];current=[bytearray(p.read_bytes())for p in paths]
    source=source_collision_shapes();wanted=(source[0][1024:1040],source[1][1024:1040],source[2][64])
    def shape(i):return bytes(current[0][i*16:i*16+16]),bytes(current[1][i*16:i*16+16]),current[2][i]
    report_path=ROOT/'32x/generated/boss-collision-profile.json'
    proof=json.loads(report_path.read_text())if report_path.exists()else{}
    matches=[i for i in range(1,256)if shape(i)==wanted]
    if not matches:
        ordinary=sorted(p for p in (ROOT/'collide').glob('*.bin')if p.name not in NAMES and p.stat().st_size<=2048)
        boss=sorted(p for p in OUT.glob('*.bin')if p.name.endswith(('Primary.bin','Secondary.bin')))
        references=ordinary+boss
        assert all(191 not in p.read_bytes()for p in references),'Reserved boss profile191 is already referenced'
        proof={'source_profile':64,'native_profile':191,'table_slots':256,
            'pre_assignment_audit':{'ordinary_index_banks':len(ordinary),'boss_index_banks':len(boss),
                'slot191_reference_count':0,'index_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()for p in references}}}
        current[0][191*16:192*16]=wanted[0];current[1][191*16:192*16]=wanted[1];current[2][191]=wanted[2]
        for p,data in zip(paths,current):p.write_bytes(data)
        matches=[191]
    target=min(matches)
    assert target==191,('Boss exact profile moved unexpectedly',target)
    # Existing zone importers reserve every small collision-index file. This
    # explicit index keeps future imports from reclaiming a boss-only shape.
    (ROOT/'collide/Boss Reserved Profiles.bin').write_bytes(bytes([target]))
    cttz_table=ptr(L(entry('StageCollisionIndex',3,6,1)))
    # The reference listing spells this data label with uppercase Col_; the
    # source intro's case-insensitive LEA names that same exact table.
    cttz_hook=addr('Col_TechnoTower6')
    assert cttz_table==cttz_hook,'CTTZ replacement collision table differs from stage6 source'
    proof.update(source_profile=64,native_profile=target,table_slots=256,
        exact_normal_heights=wanted[0].hex(),exact_rotated_heights=wanted[1].hex(),exact_angle=wanted[2],
        normal_bytes=len(current[0]),rotated_bytes=len(current[1]),angle_bytes=len(current[2]),
        reserved_index_file='collide/Boss Reserved Profiles.bin',
        ssz_primary_pointer=addr('byte_954B54'),ssz_secondary_pointer=addr('byte_954B54')+1024,
        cttz_table_pointer=cttz_table,cttz_intro_pointer=cttz_hook,cttz_stage6_table_exact=True)
    report_path.write_text(json.dumps(proof,indent=2)+'\n')
    return proof

def collision_remap():
    current = [(ROOT/'collide'/n).read_bytes() for n in NAMES]
    source = source_collision_shapes()
    def shape(data, i):
        return data[0][i*16:i*16+16], data[1][i*16:i*16+16], data[2][i]
    existing = {shape(current, i): i for i in range(255, 0, -1)}
    return {i: existing[shape(source, i)] for i in range(1,256)
            if shape(source,i) in existing} | {0:0}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    collision_profile=ensure_boss_collision_profile()
    remap = collision_remap(); reports=[]; row_pairs=bytearray(); pair_ids={}; chunk_rows={}
    for tag,cfg in CASES.items():
        a,n=cfg['attraction'],cfg['stage']
        if tag=='Kai':
            from audit_island import extract
            arts,groups,cells,cams=extract(a,n,0)
            definitions=[struct.pack('>'+str(len(g))+'H',*g)for g in groups[:2]]
            chunks=[struct.pack('>'+str(len(g))+'H',*g)for g in groups[2:]]
            # FinalStageLayout's $03000000 flags share both FG block/chunk
            # atlases with BG. There is no second art bank or collision index.
            bg_tile=0;original_col=bytes(2048)
        else:
            arts=source_art(a,n); bg_tile=len(arts[0])//32
        # Boss CTTZ uses one foreground plane; its native background is blank.
        # SSZ retains its original stage-5 BG block atlas, then patches its
        # second bank at byte $218, exactly as loc_8AD8EA does.
        if tag!='Kai':fg_blocks=decode(cfg['blocks'][0])
        if tag=='SSZ':
            # Retail loc_8AD886 replaces the stage art before the following
            # block/chunk/layout patches. Those blocks index these atlases,
            # not the ordinary stage-5 graphics with the same tile numbers.
            fg_replacement=nemesis(ROM[addr('Art_948CEE'):])
            bg_replacement=nemesis(ROM[addr('ArtBGB_SpeedSlider45MD'):])
            assert len(fg_replacement)==447*32 and len(bg_replacement)==316*32
            arts[0][:len(fg_replacement)]=fg_replacement
            arts[1][0x88*32:0x88*32+len(bg_replacement)]=bg_replacement
            from audit_island import extract
            _,groups,_,_=extract(a,n,1)
            bg_blocks=bytearray(struct.pack('>'+str(len(groups[1]))+'H',*groups[1]))
            patch=decode('Blk2B_SpeedSlider45MD')
            bg_blocks[0x218:0x218+len(patch)]=patch
        elif tag!='Kai': bg_blocks=bytearray(8)
        if tag!='Kai':
            definitions=[fg_blocks,bytes(bg_blocks)]
            chunks=[decode(v) if v else bytes(128) for v in cfg['chunks']]
            cams=[camera(cfg['camera']),camera(cfg['bg_camera']) if cfg['bg_camera'] else [0,0,1,1,0,0,0,0]]
            cells=[decode(v) if v else bytes(1) for v in cfg['cells']]
            original_col=ROM[ptr(L(entry('StageCollisionIndex',a,n,1))):][:2048]
            if tag=='SSZ':
                # loc_8AD982 replaces both paths with this raw1024-byte table;
                # the ordinary stage5 collision index belongs to other blocks.
                original_col=ROM[addr(cfg['collision']):][:2048]
        blocks=[bytes(8)]; bis={(bytes(8),0,0):0}; indices=[[0],[0]]
        native_chunks=[bytes(128)]; cis={bytes(128):0}; planes=[]; source_chunk_maps=[];source_block_maps=[]
        for side in range(2):
            width,height=cams[side][2:4]
            plane=cells[side][:width*height].ljust(width*height,b'\0')
            cmap={};bmap={}
            for old in sorted(set(plane)|{0}):
                words=[]
                for w, in struct.iter_unpack('>H', chunks[side][old*128:old*128+128].ljust(128,b'\0')):
                    b=w&1023; raw=definitions[side][b*8:b*8+8].ljust(8,b'\0')
                    image=struct.pack('>4H',*((v&0xf800)|((v&2047)+(bg_tile if side else 0)) for v, in struct.iter_unpack('>H',raw)))
                    pair=tuple(remap[original_col[b+i*1024]] if not side else 0 for i in range(2))
                    key=(image,*pair)
                    if key not in bis:
                        bis[key]=len(blocks);blocks.append(image)
                        for i in range(2):indices[i].append(pair[i])
                    bmap[b]=bis[key]
                    flags=(w&0xc00)|((w&0xc000)>>2)|((w&0x3000)<<2)
                    words.append(flags|bis[key])
                image=struct.pack('>64H',*words)
                if image not in cis:cis[image]=len(native_chunks);native_chunks.append(image)
                cmap[old]=cis[image]
            planes.append([[cmap[v] for v in plane[y:y+width]] for y in range(0,len(plane),width)])
            source_chunk_maps.append(cmap);source_block_maps.append(bmap)
        if len(blocks)>768 or len(native_chunks)>256:raise ValueError((tag,len(blocks),len(native_chunks)))
        original_art=bytes(arts[0]+arts[1])
        used_tiles=sorted({v&2047 for block in blocks for v, in struct.iter_unpack('>H',block)}) if tag!='Kai' else list(range(len(original_art)//32))
        tile_ids={old:new for new,old in enumerate(used_tiles)}
        art=b''.join(original_art[t*32:t*32+32] for t in used_tiles)
        blocks=[struct.pack('>4H',*((v&0xf800)|tile_ids[v&2047] for v, in struct.iter_unpack('>H',block))) for block in blocks]
        # Extra boss art is addressed independently by the SSZ lever native
        # tilemap controller. Keep the full supplied 176-tile atlas resident.
        extra=nemesis(ROM[addr('Art_9D2388'):]) if tag=='SSZ' else bytes()
        if len(art)+len(extra)>0xc000:raise ValueError(('Native VRAM art limit',tag,len(art),len(extra)))
        if tag=='Kai':palette_at=entry('StagePalettes',a,n,0)
        else:
            palette_table=addr(cfg['palette'])+2
            palette_at=palette_table+struct.unpack_from('>h',ROM,palette_table)[0]
        assets={'Art.nem':nemesis_encode(art+extra),'Art.bin':art+extra,
                'Blocks.bin':b''.join(blocks),
                'Chunks.bin':b''.join(native_chunks),
                'Layout.bin':layout(*planes,0x8000),
                'Primary.bin':bytes(indices[0]).ljust(1024,b'\0'),
                'Secondary.bin':bytes(indices[1]).ljust(1024,b'\0'),
                'Palette.bin':ROM[palette_at:palette_at+128]}
        if tag=='Kai':
            assets['Source Layout.bin']=cells[0].ljust(cams[0][2]*cams[0][3],b'\0')
            assets['Source Chunks.bin']=chunks[0]
            assets['Source Blocks.bin']=definitions[0]
            assets['ChunkRemap.bin']=struct.pack('>256H',*(source_chunk_maps[0].get(i,0xffff)for i in range(256)))
            assets['BlockRemap.bin']=struct.pack('>1024H',*(source_block_maps[0].get(i,0xffff)for i in range(1024)))
        for name in ('Blocks','Chunks','Layout'):
            assets[name+'.kos']=kos_encode(assets[name+'.bin'])
        raw_rows=compile_rows(assets['Blocks.bin'],assets['Chunks.bin'])
        # compile_rows drops trailing empty chunks; this table covers every
        # retained collision chunk, including all-zero chunk zero.
        raw_rows=raw_rows.ljust(len(native_chunks)*512,b'\0')
        table=[]
        for at in range(0,len(raw_rows),64):
            pair=raw_rows[at:at+64]
            if pair not in pair_ids:
                pair_ids[pair]=len(row_pairs)//64;row_pairs.extend(pair)
            table.append(pair_ids[pair])
        assets['RowIndices.bin']=struct.pack('>'+str(len(table))+'H',*table)
        chunk_rows[tag]=len(native_chunks)
        for suffix,data in assets.items():(OUT/f'{tag} {suffix}').write_bytes(data)
        if tag=='Kai':(OUT/'Kai Art.kos').write_bytes(kos_encode(assets['Art.bin']))
        reports.append(dict(tag=tag,source=cfg,foreground_camera=cams[0],background_camera=cams[1],
                            source_fg_tiles=len(arts[0])//32,background_tile_offset=bg_tile,terrain_tiles=len(art)//32,
                            boss_art_tile=len(art)//32,boss_art_tiles=len(extra)//32,
                            blocks=len(blocks),chunks=len(native_chunks),
                            source_foreground_block_remap=source_block_maps[0],
                            assets={suffix:len(data)for suffix,data in assets.items()},
                            collision_profiles_added=1 if tag=='SSZ' else 0,
                            collision_table_slots=256))
    (OUT/'source.json').write_text(json.dumps(reports,indent=2)+'\n')
    (OUT/'Shared Row Pairs.bin').write_bytes(row_pairs)
    archive=['; Generated exact native arena assets. ROM placement belongs to root allocator.']
    for row in reports:
        tag=row['tag'];archive.append(f'CB_{tag}_BossArtTile: equ {row["boss_art_tile"]}')
        archive.append(f'CB_{tag}_SourceBGArt: equ {row["boss_art_tile"]+row["boss_art_tiles"]}')
        for suffix,label in [('Art.nem','Art'),('Blocks.kos','Blocks'),('Chunks.kos','Chunks'),
                             ('Layout.kos','Layout'),('Primary.bin','Primary'),
                             ('Secondary.bin','Secondary'),('Palette.bin','Palette'),
                             ('RowIndices.bin','RowIndices')]:
            if tag=='Kai' and label=='Art':suffix,label='Art.kos','ArtKos'
            archive.extend((f'CB_{tag}_{label}: incbin "artunc/Chaotix Boss Arenas/{tag} {suffix}"',' even'))
        archive.append(f'CB_{tag}_Rows:')
        for first in range(0,chunk_rows[tag],4):
            archive.append(' dc.l '+','.join(f'CB_{tag}_RowIndices+{n*16}' for n in range(first,min(first+4,chunk_rows[tag]))))
        art_label='ArtKos' if tag=='Kai' else 'Art'
        archive.append(f'CB_{tag}_ArenaPointers: dc.l CB_{tag}_{art_label},CB_{tag}_Blocks,CB_{tag}_Chunks,CB_{tag}_Layout,CB_{tag}_Primary,CB_{tag}_Secondary,CB_{tag}_Palette,CB_{tag}_Rows')
        c=row['foreground_camera'];start=row['source']['start']
        left,right,top,bottom=row['source'].get('fight_bounds',[c[5],c[4],c[7],c[6]])
        archive.append(f'CB_{tag}_Bounds: dc.w 4,${left:X},${right:X},${top:X},${bottom:X},$60')
        archive.append(f'CB_{tag}_Start: dc.w ${start[0]:X},${start[1]:X}')
        archive.append(f'CB_{tag}_Camera: dc.w ${c[0]:X},${c[1]:X}')
        if tag=='Kai':
            for name in ('Layout','Chunks','Blocks'):
                ext='kos' if name=='Chunks' else 'bin'
                if name=='Chunks':(OUT/f'Kai Source {name}.kos').write_bytes(kos_encode((OUT/f'Kai Source {name}.bin').read_bytes()))
                archive.extend((f'CB_Kai_Source{name}: incbin "artunc/Chaotix Boss Arenas/Kai Source {name}.{ext}"',' even'))
            for name in ('ChunkRemap','BlockRemap'):
                archive.extend((f'CB_Kai_{name}: incbin "artunc/Chaotix Boss Arenas/Kai {name}.bin"',' even'))
    archive.extend((' align 64,0','CB_ArenaRowPairs: incbin "artunc/Chaotix Boss Arenas/Shared Row Pairs.bin"',' even'))
    # The weaponized selector retains World Entrance terrain and its runtime
    # VRAM atlas. CPU tile-query helpers require original block/chunk IDs,
    # not the merged native collision IDs, but must return the actual VRAM
    # tile numbers. Reproduce the existing exact World deduplication mapping.
    from audit_island import extract
    _,groups,cells,bounds=extract(7,1,1)
    world=(ROOT/'artunc/World Shared Terrain.bin').read_bytes()
    tile_ids={};unique={bytes(32):0}
    for i in range(len(world)//32):
        tile=world[i*32:(i+1)*32]
        if tile not in unique:unique[tile]=len(unique)
        tile_ids[i]=unique[tile]
    source_assets={
        'Layout':cells[0].ljust(bounds[0][2]*bounds[0][3],b'\0'),
        'Chunks':struct.pack('>'+str(len(groups[2]))+'H',*groups[2]),
        'Blocks':b''.join(struct.pack('>H',(v&0xf800)|tile_ids[v&2047])for v in groups[0]),
    }
    for name,data in source_assets.items():
        (OUT/f'Selector Source {name}.bin').write_bytes(data)
        ext='kos' if name=='Chunks' else 'bin'
        if name=='Chunks':(OUT/f'Selector Source {name}.kos').write_bytes(kos_encode(data))
        archive.extend((f'CB_Selector_Source{name}: incbin "artunc/Chaotix Boss Arenas/Selector Source {name}.{ext}"',' even'))
    world_meta=json.loads((ROOT/'levels/world-import.json').read_text())
    for name,field,count in [('ChunkRemap','source_chunk_remaps',256),('BlockRemap','source_block_remaps',1024)]:
        mapping={int(k):v for k,v in world_meta[field][0].items()}
        data=struct.pack('>'+str(count)+'H',*(mapping.get(i,0xffff)for i in range(count)))
        (OUT/f'Selector {name}.bin').write_bytes(data)
        archive.extend((f'CB_Selector_{name}: incbin "artunc/Chaotix Boss Arenas/Selector {name}.bin"',' even'))
    query=dict(selector=dict(width=bounds[0][2],height=bounds[0][3],mask_x=bounds[0][2]*128-1,
                            mask_y=bounds[0][3]*128-1,row_shift=(bounds[0][2]-1).bit_length(),
                            source_ids_preserved=True,native_vram_tiles=True),
               kai=dict(width=16,height=16,mask_x=2047,mask_y=2047,row_shift=4,
                        source_ids_preserved=True,native_vram_tiles=True))
    (OUT/'source-query.json').write_text(json.dumps(query,indent=2)+'\n')
    bridge=nemesis(ROM[addr('Art_BBZBossGround'):])
    if len(bridge)!=64*32:raise ValueError('Unexpected original BBZ bridge atlas')
    (OUT/'BBZ Bridge Art.nem').write_bytes(nemesis_encode(bridge))
    (OUT/'BBZ Bridge Art.bin').write_bytes(bridge)
    pieces=[];p=addr('unk_9BE486')
    while True:
        y,tile,x=struct.unpack_from('>3H',ROM,p);p+=6
        sy=(y&4095)-(4096 if y&0x800 else 0)
        sx=(x&32767)-(32768 if x&0x4000 else 0)
        pieces.append((sy,y>>12,tile,sx))
        if x&0x8000:break
    if not all(-128<=y<=127 and-128<=x<=127 for y,size,tile,x in pieces):
        raise ValueError('BBZ original bridge mapping exceeds native S1 offsets')
    mapping=bytearray(struct.pack('>HB',2,len(pieces)))
    for y,size,tile,x in pieces:
        mapping.extend(bytes((y&255,size,tile>>8,tile&255,x&255)))
    mapping.extend(bytes(len(mapping)&1))
    (OUT/'BBZ Bridge Mapping.bin').write_bytes(mapping)
    archive.extend(('CB_BBZ_BridgeArt: incbin "artunc/Chaotix Boss Arenas/BBZ Bridge Art.nem"',
                    ' even','CB_BBZ_BridgeMap: incbin "artunc/Chaotix Boss Arenas/BBZ Bridge Mapping.bin"',' even'))
    (OUT/'BBZ Bridge Source.json').write_text(json.dumps(dict(source='unk_9BE486',
        art='Art_BBZBossGround',tile_base=0x5c0,source_gfx=0x85c0,pieces=pieces,
        original_renderer='Mega Drive',source_centers=[[x,0x4a0]for x in range(0xe10,0xf11,0x40)]),indent=2)+'\n')
    (ROOT/'_inc/Chaotix Boss Arena Data.asm').write_text('\n'.join(archive)+'\n')
    print('Imported dedicated native boss arenas:',[(r['tag'],r['blocks'],r['chunks'])for r in reports])


if __name__=='__main__':main()
