"""Selected build/resource checks for native boss-arena transition assets."""
import json,struct
from pathlib import Path
from convert_ghz_chunks import kos_decode
from build_32x_sonic import nemesis
from build_ssz_stage_config import compile_rows
from audit_island import extract

ROOT=Path(__file__).resolve().parents[1]


def main():
    folder=ROOT/'artunc/Chaotix Boss Arenas'
    cases=json.loads((folder/'source.json').read_text())
    pairs=(folder/'Shared Row Pairs.bin').read_bytes();proof=[]
    for info in cases:
        tag=info['tag']
        for name in ('Blocks','Chunks','Layout'):
            assert kos_decode((folder/f'{tag} {name}.kos').read_bytes())==(folder/f'{tag} {name}.bin').read_bytes(),(tag,name)
        blocks=(folder/f'{tag} Blocks.bin').read_bytes();chunks=(folder/f'{tag} Chunks.bin').read_bytes()
        raw=compile_rows(blocks,chunks).ljust(len(chunks)//128*512,b'\0')
        table=(folder/f'{tag} RowIndices.bin').read_bytes()
        rebuilt=b''.join(pairs[i*64:(i+1)*64]for i, in struct.iter_unpack('>H',table))
        assert raw==rebuilt,tag
        assert len(blocks)//8==info['blocks'] and len(chunks)//128==info['chunks']
        art=(folder/f'{tag} Art.bin').read_bytes()
        assert nemesis((folder/f'{tag} Art.nem').read_bytes())==art,(tag,'Nemesis roundtrip')
        if tag=='Kai':assert kos_decode((folder/'Kai Art.kos').read_bytes())==art,('Kai','Transition art KOS roundtrip')
        assert len(art)//32==info['terrain_tiles']+info['boss_art_tiles'] and len(art)<0xc000
        assert all((w&2047)<len(art)//32 for w, in struct.iter_unpack('>H',blocks)),tag
        if tag=='SSZ':
            from import_chaotix_boss_arenas import ROM,addr,collision_remap
            original=ROM[addr('byte_954B54'):][:2048];remap=collision_remap()
            primary=(folder/'SSZ Primary.bin').read_bytes();secondary=(folder/'SSZ Secondary.bin').read_bytes()
            for old,native in info['source_foreground_block_remap'].items():
                assert primary[native]==remap[original[int(old)]] and secondary[native]==remap[original[int(old)+1024]],('Original SSZ boss collision',old,native)
        proof.append(dict(tag=tag,kos_exact=True,row_dictionary_exact=True,nemesis_exact=True,
                          tiles=len(art)//32,blocks=info['blocks'],chunks=info['chunks'],
                          source_start=info['source']['start'],camera=info['foreground_camera'][:2]))
    # Original source query IDs must resolve to identical graphics even though
    # the native selector atlas deduplicates tiles and merges collision blocks.
    arts,groups,cells,bounds=extract(7,1,1)
    runtime=b''.join(kos_decode((ROOT/f'artunc/World Runtime Art{i}.kos').read_bytes())for i in (0,1))
    mapped=(folder/'Selector Source Blocks.bin').read_bytes()
    assert len(mapped)==len(groups[0])*2
    for original,(rewritten,) in zip(groups[0],struct.iter_unpack('>H',mapped)):
        assert original&0xf800==rewritten&0xf800
        a=original&2047;b=rewritten&2047
        assert arts[0][a*32:(a+1)*32]==runtime[b*32:(b+1)*32],('Selector tile',a,b)
    assert (folder/'Selector Source Chunks.bin').read_bytes()==struct.pack('>'+str(len(groups[2]))+'H',*groups[2])
    assert (folder/'Selector Source Layout.bin').read_bytes()==cells[0].ljust(bounds[0][2]*bounds[0][3],b'\0')
    arts,groups,cells,bounds=extract(7,2,0)
    assert (folder/'Kai Art.bin').read_bytes()==bytes(arts[0])
    assert (folder/'Kai Source Blocks.bin').read_bytes()==struct.pack('>'+str(len(groups[0]))+'H',*groups[0])
    assert (folder/'Kai Source Chunks.bin').read_bytes()==struct.pack('>'+str(len(groups[2]))+'H',*groups[2])
    assert (folder/'Kai Source Layout.bin').read_bytes()==cells[0].ljust(bounds[0][2]*bounds[0][3],b'\0')
    for tag in ('Selector','Kai'):
        assert kos_decode((folder/f'{tag} Source Chunks.kos').read_bytes())==(folder/f'{tag} Source Chunks.bin').read_bytes(),(tag,'Original query chunks transition decompression')
    audit=json.loads((ROOT/'32x/generated/boss-collision-profile.json').read_text())
    assert audit['table_slots']==256 and audit['normal_bytes']==audit['rotated_bytes']==4096 and audit['angle_bytes']==256
    assert audit['cttz_stage6_table_exact'] and audit['cttz_table_pointer']==audit['cttz_intro_pointer']
    import hashlib
    for name,digest in audit.get('pre_assignment_audit',{}).get('index_sha256',{}).items():
        if name.startswith('collide'):
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,('Existing index bank changed',name)
    report=dict(cases=proof,pair_bytes=len(pairs),passed=True,original_query_graphics_exact=True,query_transition_kos_exact=True,
                ssz_replacement_collision_paths_exact=True,cttz_stage6_collision_exact=True,existing_collision_index_banks_unchanged=True,
                scope='Native arena build/resource checks only; no gameplay or timing claim')
    (ROOT/'32x/generated/boss-arena-assets.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))


if __name__=='__main__':main()
