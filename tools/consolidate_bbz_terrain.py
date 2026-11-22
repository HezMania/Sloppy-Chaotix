"""One-time migration: retain local edits while sharing original Chaotix art identities."""
import json,struct
from pathlib import Path
from build_32x_sonic import nemesis
from build_bbz_scenery import tile_ids
from import_botanic import nemesis_encode
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master/src/stages/botanic_base'

def main():
    target=ROOT/'levels/bbz-shared-terrain.json'
    assert not target.exists(),'Shared terrain is already installed; do not overwrite edited common art.'
    files={};uses={};stages=[]
    scenery=json.loads((ROOT/'artunc/BBZ Scenery/source-report.json').read_text())
    for level in range(1,6):
        secondary='Secondary (1, 2)' if level<3 else f'Secondary ({level})'
        old_order=[f'{side} Art {suffix}.bin' for side in ('FG','BG') for suffix in ('Primary',secondary)]
        canonical_order=[f'FG Art Primary.bin',f'BG Art Primary.bin',f'FG Art {secondary}.bin',f'BG Art {secondary}.bin']
        source_keys=[]
        for name in old_order:
            if name not in files:files[name]=bytearray(nemesis((REF/name).read_bytes()))
            source_keys.extend((name,i) for i in range(len(files[name])//32))
        source_map=tile_ids(level)
        zone='BBZ'+(str(level) if level>1 else '')
        local=bytes(nemesis((ROOT/f'artnem/{zone} Terrain.bin').read_bytes()))
        assert len(local)//32==len(source_map)
        keys=[source_keys[old] for old in sorted(source_map)]
        for native,key in enumerate(keys):uses.setdefault(key,set()).add(local[native*32:native*32+32])
        canonical_keys=[(name,i) for name in canonical_order for i in range(len(files[name])//32)]
        indices={key:i for i,key in enumerate(canonical_keys)}
        remap={old:indices[key] for old,key in enumerate(keys)}
        raw=(ROOT/f'map16/{zone}.bin').read_bytes()
        blocks=b''.join(struct.pack('>H',(word&0xf800)|remap[word&2047]) for word, in struct.iter_unpack('>H',raw))
        block_path=f'map16/BBZ/Level {level}.bin'
        (ROOT/block_path).parent.mkdir(exist_ok=True);(ROOT/block_path).write_bytes(blocks)
        groups=[]
        for group in scenery['levels'][str(level)]:
            copied=dict(group);copied['tiles']=[dict(source=start+i,tile=remap[destination+i]) for start,destination,count in group['runs'] for i in range(count)]
            copied.pop('runs');groups.append(copied)
        stages.append(dict(level=level,art=[f'artnem/BBZ/{name.replace(" Art","")}' for name in canonical_order],blocks=block_path,
                           source_tiles={str(old):indices[source_keys[old]] for old in source_map},animations=groups))
    # Different local versions of one source tile must not be silently discarded.
    for (name,index),variants in uses.items():
        original=bytes(files[name][index*32:index*32+32]);changed=variants-{original}
        assert len(changed)<=1,('Conflicting local edits to a shared tile',name,index)
        if changed:files[name][index*32:index*32+32]=next(iter(changed))
    folder=ROOT/'artnem/BBZ';folder.mkdir(exist_ok=True)
    for name,raw in files.items():(folder/name.replace(' Art','')).write_bytes(nemesis_encode(raw))
    target.write_text(json.dumps(dict(version=1,levels=stages),indent=2)+'\n')
    for name in ('SonLVL.ini','SonLVL.rev00.ini'):
        path=ROOT/'SonLVL INI Files'/name;text=path.read_text()
        for stage in stages:
            level=stage['level'];zone='BBZ'+(str(level) if level>1 else '')
            text=text.replace(f'tiles=../artnem/{zone} Terrain.bin', 'tiles='+'|'.join('../'+p for p in stage['art']))
            text=text.replace(f'blocks=../map16/{zone}.bin',f'blocks=../{stage["blocks"]}')
        path.write_text(text)
    print('Shared Chaotix primary art and four secondary sets installed; local tile edits retained.')

if __name__=='__main__':main()
