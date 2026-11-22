"""Build MM headers/row stripes from local editable native assets, no reimport."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def compile_foreground(root,stem):
    """Full editor maps own both runtime collision chunks and visible tile rows."""
    blocks=(root/f'map16/{stem} Full.bin').read_bytes()
    chunks=(root/f'map128/{stem} Full.bin').read_bytes()
    layout=(root/f'levels/{stem.lower()}.bin').read_bytes()
    assert len(blocks)%8==0 and len(blocks)<=1024*8 and len(chunks)==32768,stem
    assert not any(chunks[:128]),(stem,'Chunk0 must remain blank for out-of-bounds sensors')
    width,_,height,_=struct.unpack_from('>4H',layout)
    assert 0<width<=200 and 0<height<=64,(stem,'Invalid foreground layout size')
    used=set()
    for row in range(height):
        pointer=struct.unpack_from('>H',layout,8+row*4)[0]-0x8000
        assert 0<=pointer and pointer+width<=len(layout),(stem,'Invalid foreground row pointer')
        used.update(layout[pointer:pointer+width])
    highest=0
    for chunk in used:
        highest=max(highest,max(w&1023 for w, in struct.iter_unpack('>H',chunks[chunk*128:(chunk+1)*128])))
    assert highest<len(blocks)//8,(stem,'Foreground references a missing Full block',highest)
    assert highest<1024,(stem,'Foreground exceeds 1024 RAM blocks; Collision block IDs must fit ten bits',highest)
    # Preserve block and chunk IDs, and the editor's two 1024-byte collision
    # index tables. Only the referenced foreground block prefix enters RAM.
    (root/f'map16/{stem}.bin').write_bytes(blocks[:(highest+1)*8])
    (root/f'map128/{stem}.bin').write_bytes(chunks)
    return highest+1

def compile_rows(blocks,chunks):
    blocks=list(struct.iter_unpack('>4H',blocks));output=bytearray()
    count=max(1,(len(chunks.rstrip(bytes(1)))+127)//128)
    for start in range(0,count*128,128):
        tiles=[[0]*16 for _ in range(16)]
        for i,(word,) in enumerate(struct.iter_unpack('>H',chunks[start:start+128])):
            block=blocks[word&1023]
            for y in range(2):
                for x in range(2):tiles[i//8*2+y][i%8*2+x]=block[(1-y if word&0x800 else y)*2+(1-x if word&0x400 else x)]^((word&0xc00)<<1)
        output.extend(struct.pack('>256H',*(v for row in tiles for v in row)))
    return bytes(output)

def runtime_layout(raw):
    width,bgwidth,height,bgheight=struct.unpack_from('>4H',raw)
    rows=[]
    for side,(w,h) in enumerate(((width,height),(bgwidth,bgheight))):
        plane=[]
        for y in range(h):
            address=struct.unpack_from('>H',raw,8+y*4+side*2)[0]&0xfff
            plane.append(raw[address:address+w] if address else bytes(w))
        rows.append(plane)
    result=bytearray(4096);result[:8]=raw[:8];cursor=520
    for side,plane in enumerate(rows):
        pointers=[]
        for row in plane:
            pointers.append(0x8000+cursor);result[cursor:cursor+len(row)]=row;cursor+=len(row)
        for y in range(64):
            address=pointers[y] if y<len(pointers) else (pointers[y%len(pointers)] if side and pointers else 0)
            struct.pack_into('>H',result,8+y*4+side*2,address)
    assert cursor<=0xf00,'Tall layout overlaps placement activation flags'
    return bytes(result)

def pack_chunks(raw):
    words=[v for v, in struct.iter_unpack('>H',raw)];out=bytearray();i=0
    while i<len(words):
        j=i+1
        while j<len(words) and words[j]==words[i] and j-i<32767:j+=1
        if j-i>=3:
            out.extend(struct.pack('>hH',-(j-i),words[i]));i=j
        else:
            start=i;i=j
            while i<len(words) and i-start<32765:
                if i+2<len(words) and words[i]==words[i+1]==words[i+2]:break
                i+=1
            out.extend(struct.pack('>h',i-start));out.extend(struct.pack('>'+str(i-start)+'H',*words[start:i]))
    out.extend(bytes(2));return bytes(out)

def prepare_runtime_tiles():
    from import_botanic import nemesis_encode
    # Animated destinations are mutable identities, not pixel-dedup candidates.
    # Exact first-pose pixels were explicitly imported once from original RAM art.
    templates=json.loads((ROOT/'artunc/MM Scenery/mutable-first-tiles.json').read_text())
    assert templates['attraction']==4
    mutable={int(k):bytes.fromhex(v) for k,v in templates['source_tiles'].items()}
    ids=sorted(mutable);assert len(ids)==48 and all(len(v)==32 for v in mutable.values())
    private={source:i+1 for i,source in enumerate(ids)}
    sources={}
    for n in range(1,6):
        for variant in ('MD','SN'):
            stem=f'MM{n}-{variant}'
            raw=(ROOT/f'artunc/{stem} Terrain.bin').read_bytes()
            sources[stem]=[raw[i:i+32] for i in range(0,len(raw),32)]
    metadata=json.loads((ROOT/'levels/mm-import.json').read_text())['levels']
    roles={};statics={}
    for info in metadata:
        stem=f"MM{info['level']}-{info['variant']}"
        roles[stem]={editor:int(source) for source,editor in info['source_tile_remap'].items() if int(source) in mutable}
        assert len(roles[stem])==sum(int(source) in mutable for source in info['source_tile_remap'])
        statics[stem]={tile for i,tile in enumerate(sources[stem]) if i not in roles[stem]}
    blank=bytes(32)
    shared_static=sorted(set.intersection(*statics.values())-{blank})
    common=[blank]+[mutable[i] for i in ids]+shared_static
    shared_lookup={blank:0,**{tile:len(ids)+1+i for i,tile in enumerate(shared_static)}}
    (ROOT/'artnem/MM Shared Terrain.bin').write_bytes(nemesis_encode(b''.join(common)))
    translations={}
    for info in metadata:
        stem=f"MM{info['level']}-{info['variant']}";tiles=sources[stem]
        unique=sorted(statics[stem]-set(shared_static)-{blank});runtime=common+unique
        assert len(runtime)<=0x580,(stem,len(runtime))
        lookup={**shared_lookup,**{tile:len(common)+i for i,tile in enumerate(unique)}}
        remap={i:private[roles[stem][i]] if i in roles[stem] else lookup[tile] for i,tile in enumerate(tiles)}
        translation={str(source):remap[editor] for source,editor in map(lambda kv:(int(kv[0]),kv[1]),info['source_tile_remap'].items())}
        # Unreferenced animation destinations still have valid private runtime IDs;
        # editable art and Full maps retain their original compact editor indices.
        translation.update({str(source):target for source,target in private.items()})
        translations[stem]=translation
        (ROOT/f'artnem/{stem} Runtime Terrain.bin').write_bytes(nemesis_encode(b''.join(unique)))
        blocks=(ROOT/f'map16/{stem} Full.bin').read_bytes()
        mapped=b''.join(struct.pack('>H',(v&0xf800)|remap[v&2047]) for v, in struct.iter_unpack('>H',blocks))
        (ROOT/f'artunc/{stem} Runtime Blocks.bin').write_bytes(mapped)
    report=dict(common_tiles=len(common),mutable_source_ids=ids,private_mutable_runtime_ids=private,variants=translations)
    (ROOT/'levels/mm-runtime-tile-remaps.json').write_text(json.dumps(report,indent=2)+'\n')
    return len(common)

def main():
    from audit_mm_oscillator_dependencies import emit as emit_oscillator_policy
    emit_oscillator_policy(ROOT)
    from build_mm_candidate_sizes import main as candidate_sizes
    candidate_sizes()
    common_count=prepare_runtime_tiles()
    from build_mm_chunk_runtime import prepare
    runtime_chunks=prepare(ROOT)
    row_cache={}; row_data=bytearray(); asset_cache={}
    metadata=json.loads((ROOT/'levels/mm-import.json').read_text())['levels']
    for n in range(1,6):
        for variant in ('MD','SN'):compile_foreground(ROOT,f'MM{n}-{variant}')
    archive='; Local MM terrain/placements; no reference reads in normal builds.\nMM_SharedArt: incbin \"artnem/MM Shared Terrain.bin\"\n        even\n'
    archive+=f'MM_SharedArtTiles: equ {common_count}\n'
    tables='; Generated by tools/build_mm_stage_config.py.\n'
    for label in ('Headers','Layouts','Collisions','Art','BlockSizes','ChunkSizes','RowSets','BackgroundStates'):
        tables+='MM_'+label+':\n'
        for n in range(1,6):
            for variant in ('MD','SN'):
                tag=f'MM{n}_{variant}';stem=f'MM{n}-{variant}'
                if label=='Headers':tables+=f'        lhead 0,{tag}_Art,0,{tag}_Blocks,{tag}_Chunks,bgm_MM,palid_BBZ\n'
                elif label=='Layouts':tables+=f'        dc.l {tag}_Layout,{tag}_Regions\n'
                elif label=='Collisions':tables+=f'        dc.l {tag}_Primary,{tag}_Secondary\n'
                elif label=='Art':tables+=f'        dc.l {tag}_Art\n'
                elif label=='BlockSizes':tables+=f'        dc.l {(ROOT/f"map16/{stem}.bin").stat().st_size//4-1}\n'
                elif label=='ChunkSizes':tables+=f'        dc.l {max(128,((len(runtime_chunks[stem]["runtime_chunks"].rstrip(bytes(1)))+127)//128)*128)}\n' 
                elif label=='BackgroundStates':tables+=f'        dc.l {tag}_Background0,{tag}_Background1\n'
                else:tables+=f'        dc.l {tag}_Rows\n'
    for n in range(1,6):
        for variant in ('MD','SN'):
            tag=f'MM{n}_{variant}';stem=f'MM{n}-{variant}'
            files={'Art':f'artnem/{stem} Runtime Terrain.bin','Blocks':f'map16/{stem}.bin','Chunks':f'map128/{stem}.bin','Layout':f'levels/{stem.lower()}.bin','Regions':f'levels/regions/{stem.lower()}.bin','Primary':f'collide/{stem} Primary.bin','Secondary':f'collide/{stem} Secondary.bin'}
            for layout_kind in ('Layout','Regions'):
                raw=runtime_chunks[stem]['runtime_layout'] if layout_kind=='Layout' else (ROOT/files[layout_kind]).read_bytes()
                raw=runtime_layout(raw)
                if layout_kind=='Regions':
                    raw=bytes((b^0x10) if i<264 and i>=8 and i%2==0 and b>=0x80 else b for i,b in enumerate(raw))
                files[layout_kind]=f'artunc/{stem} Runtime {layout_kind}.bin'
                (ROOT/files[layout_kind]).write_bytes(raw)
                files[layout_kind]=f'artunc/{stem} Packed {layout_kind}.bin'
                (ROOT/files[layout_kind]).write_bytes(pack_chunks(raw))
            native_chunks=runtime_chunks[stem]['runtime_chunks']
            chunk_length=max(128,((len(native_chunks.rstrip(bytes(1)))+127)//128)*128)
            files['Chunks']=f'artunc/{stem} Runtime Chunks.bin'
            (ROOT/files['Chunks']).write_bytes(pack_chunks(native_chunks[:chunk_length]))
            blocks=(ROOT/f'artunc/{stem} Runtime Blocks.bin').read_bytes();chunks=runtime_chunks[stem]['runtime_chunks']
            assert not any((ROOT/f'artunc/{stem} Runtime Regions.bin').read_bytes()[0xf20:0x1000]),'MM scroll state overlaps region data'
            assert (ROOT/f'artunc/{stem} Terrain.bin').stat().st_size<=0xB000
            output=compile_rows(blocks,chunks)
            path=f'artunc/{stem} Rows.bin';(ROOT/path).write_bytes(output);files['Rows']=path
            for label,path in files.items():
                if label=='Rows':
                    pointers=[]
                    for start in range(0,len(output),512):
                        chunk=output[start:start+512]
                        if chunk not in row_cache:row_cache[chunk]=len(row_data);row_data.extend(chunk)
                        pointers.append(f'MM_SharedRows+{row_cache[chunk]}')
                    archive+=f'{tag}_Rows:\n'
                    for start in range(0,len(pointers),8):archive+='        dc.l '+','.join(pointers[start:start+8])+'\n'
                elif label=='Blocks':
                    archive+=f'{tag}_{label}: equ 0 ; row archive supplies native terrain art\n'
                else:
                    raw=(ROOT/path).read_bytes()
                    if raw in asset_cache:archive+=f'{tag}_{label}: equ {asset_cache[raw]}\n'
                    else:asset_cache[raw]=f'{tag}_{label}';archive+=f'{tag}_{label}: incbin "{path}"\n        even\n' 
            for state in (0,1):
                path=f'levels/{stem.lower()} Background {state}.bin';raw=bytes(runtime_chunks[stem]['mapping'][v] for v in (ROOT/path).read_bytes());assert len(raw)%32==0
                path=f'artunc/{stem} Runtime Background {state}.bin';(ROOT/path).write_bytes(raw)
                data=struct.pack('>H',len(raw)//32)+raw
                if data in asset_cache:archive+=f'{tag}_Background{state}: equ {asset_cache[data]}\n'
                else:
                    asset_cache[data]=f'{tag}_Background{state}'
                    archive+=f'{tag}_Background{state}: dc.w {len(raw)//32}\n        incbin "{path}"\n        even\n'
        b=metadata[(n-1)*2]['bounds']
        tables+=f'MM_Bounds{n}: dc.w 4,{b[5]},{b[4]},{b[7]},{b[6]},$60\nMM_Start{n}: dc.w {b[0]+184},{b[1]+112}\n'
    tables+='MM_Bounds: dc.l '+','.join(f'MM_Bounds{n}' for n in range(1,6))+'\nMM_Starts: dc.l '+','.join(f'MM_Start{n}' for n in range(1,6))+'\nMM_Palettes:\n'
    for n in range(1,6):
        tables+='        dc.l '+','.join(f'MM_Pal{n}_{t}' for t in range(4))+'\n'
        for t,name in enumerate(('Morning','Day','Evening','Night')):archive+=f'MM_Pal{n}_{t}: incbin "palette/Marina Madness {n} {name}.bin"\n        even\n'
    tables+='MM_ObjectLists:\n'
    for n in range(1,6):
        tables+='        dc.l '+','.join(f'MM_Objects{n}_{t}' for t in range(4))+'\n'
        for t,name in enumerate(('morning','day','sunset','night')):
            path=f'objpos/mm{n}-{name}.bin';raw=(ROOT/path).read_bytes()
            assert raw[-6:]==bytes.fromhex('ffff00000000') and len(raw)//6-1<=255
            placement_x=[struct.unpack_from('>H',raw,i)[0] for i in range(0,len(raw)-6,6)]
            assert placement_x==sorted(placement_x), f'{path}: MM placement X order must stay sorted; duplicate X entries retain their existing order'
            archive+=f'MM_Objects{n}_{t}: incbin "{path}"\n        even\n'
    (ROOT/'artunc/MM Shared Rows.bin').write_bytes(row_data)
    archive+='MM_SharedRows: incbin "artunc/MM Shared Rows.bin"\n        even\n'
    (ROOT/'_inc/MM Tables.asm').write_text(tables)
    (ROOT/'_inc/MM Archive.asm').write_text(archive)
    print('MM: 10 local terrain banks, 20 palette/placement variants; native row stripes compiled')
if __name__=='__main__':main()
