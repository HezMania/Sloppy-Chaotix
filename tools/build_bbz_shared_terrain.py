"""Compile shared editable terrain into compact, level-resident tile maps."""
import json,struct
from pathlib import Path
from build_32x_sonic import nemesis
from import_botanic import nemesis_encode
ROOT=Path(__file__).resolve().parents[1]

def main():
    spec=json.loads((ROOT/'levels/bbz-shared-terrain.json').read_text())
    folder=ROOT/'artunc/BBZ Scenery';sources={};sets=[];maps=[];sizes=[]
    scene=json.loads((folder/'source-report.json').read_text());scene['levels']={}
    text='; Generated shared source pointers; only stage entry decodes these assets.\n'
    archive='; Each common/secondary tile file occurs once in the cartridge.\n'
    for stage in spec['levels']:
        level=stage['level'];zone='BBZ'+(str(level) if level>1 else '')
        data=bytearray()
        for path in stage['art']:
            if path not in sources:
                label=f'BBZ_SharedArt{len(sources)}';sources[path]=label
                archive+=f'{label}: incbin "{path}"\n        even\n'
            data.extend(nemesis((ROOT/path).read_bytes()))
        assert len(data)%32==0 and len(data)//32<=2048
        original=(ROOT/stage['blocks']).read_bytes()
        words=struct.unpack('>'+str(len(original)//2)+'H',original)
        used=sorted({word&2047 for word in words}|{0})
        assert used[-1]<len(data)//32,('Block refers past the editable tile files',level,used[-1])
        slots={tile:i for i,tile in enumerate(used)}
        raw=b''.join(data[tile*32:tile*32+32] for tile in used)
        assert len(raw)<=0x9880,('Terrain overlaps common object art',level,len(raw))
        blocks=b''.join(struct.pack('>H',(word&0xf800)|slots[word&2047]) for word in words)
        (ROOT/f'artunc/{zone} Terrain.bin').write_bytes(raw)
        (ROOT/f'artnem/{zone} Terrain.bin').write_bytes(nemesis_encode(raw))
        (ROOT/f'map16/{zone}.bin').write_bytes(blocks)
        path=f'artunc/BBZ Scenery/Tile Destinations {level}.bin'
        (ROOT/path).write_bytes(b''.join(struct.pack('>H',slots[tile]*32 if tile in slots else 0xffff) for tile in range(len(data)//32)))
        maps.append(f'BBZ_TileDestinations{level}')
        sizes.append((ROOT/path).stat().st_size)
        assert sizes[-1]<=0x8000
        archive+=f'BBZ_TileDestinations{level}: incbin "{path}"\n        even\n'
        sets.append([sources[p] for p in stage['art']])
        groups=[]
        for group in stage['animations']:
            runs=[];active=[]
            for entry in group['tiles']:
                source,tile=entry['source'],entry['tile']
                if tile not in slots:continue
                target=slots[tile];active.append(source)
                if runs and source==runs[-1][0]+runs[-1][2] and target==runs[-1][1]+runs[-1][2]:
                    a,b,count=runs[-1];runs[-1]=(a,b,count+1)
                else:runs.append((source,target,1))
            groups.append(dict(original_destination=group['original_destination'],tiles=active,runs=runs,durations=group['durations'],poses=group['poses']))
        scene['levels'][str(level)]=groups
        stage['runtime_tiles']=len(used)
        stage['runtime_source_tiles']={old:slots[tile] for old,tile in stage['source_tiles'].items() if tile in slots}
    text+='BBZ_SharedArtSets:\n'+''.join('        dc.l '+','.join(row)+'\n' for row in sets)
    text+='BBZ_TileDestinationSets: dc.l '+','.join(maps)+'\n'
    text+='BBZ_TileDestinationSizes: dc.w '+','.join(map(str,sizes))+'\n'
    text+='Nem_BBZ: equ '+sets[0][0]+'\n'
    for n in range(2,6):text+=f'Nem_BBZ{n}: equ {sets[n-1][0]}\n'
    (ROOT/'_inc/BBZ Shared Terrain Data.asm').write_text(text)
    (ROOT/'_inc/BBZ Shared Terrain Archive.asm').write_text(archive)
    (folder/'source-report.json').write_text(json.dumps(scene,indent=2)+'\n')
    # Animation uploads and visibility patches follow the compiled, compact tile IDs.
    offsets=((0,768,1536),(2304,2432,2560),(2688,2816,2944),(3072,3328,3584))
    asm='BBZ_Parallax: incbin "artunc/BBZ Scenery/Parallax.bin"\n        even\n'
    asm+='BBZ_AnimationPixels: incbin "artunc/BBZ Scenery/Animation.bin"\n        even\n'
    for level,groups in scene['levels'].items():
        asm+=f'BBZ_AnimationLevel{level}:\n        dc.l '+','.join(f'BBZ_Anim{level}_{g}' for g in range(4))+'\n'
        for g,group in enumerate(groups):
            times,poses=group['durations'],group['poses']
            asm+=f'BBZ_Anim{level}_{g}: dc.w {len(times)}\n        dc.b '+','.join(map(str,times))+(',0' if len(times)&1 else '')+'\n'
            asm+='        dc.l '+','.join(f'BBZ_Anim{level}_{g}_Frame{p}' for p in poses)+'\n'
            for pose,offset in enumerate(offsets[g]):
                runs=group['runs'];asm+=f'BBZ_Anim{level}_{g}_Frame{pose}: dc.w {len(runs)-1}\n'
                for source,dest,count in runs:asm+=f'        dc.l BBZ_AnimationPixels+{offset+source*32}\n        dc.w ${dest*32:04X},{count-1}\n'
    (ROOT/'_inc/BBZ Scenery Data.asm').write_text(asm)
    metadata=json.loads((ROOT/'levels/bbz-zone-import.json').read_text())
    for stage,entry in zip(spec['levels'][1:],metadata['levels']):
        entry['tile_remap']=stage['runtime_source_tiles'];entry['terrain_tiles']=stage['runtime_tiles']
    (ROOT/'levels/bbz-zone-import.json').write_text(json.dumps(metadata,indent=2)+'\n')
    report=dict(shared_files=len(sources),shared_source_tiles=sum(len(nemesis((ROOT/p).read_bytes()))//32 for p in sources),levels=[dict(level=s['level'],runtime_tiles=s['runtime_tiles']) for s in spec['levels']])
    (folder/'shared-terrain-build.json').write_text(json.dumps(report,indent=2)+'\n')
    print('BBZ shared terrain:',report)

if __name__=='__main__':main()
