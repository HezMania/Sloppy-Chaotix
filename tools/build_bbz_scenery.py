"""Extract Chaotix's original Botanic Base animation scripts and parallax bands."""
import json,struct
from pathlib import Path
from build_32x_sonic import nemesis
from import_ttz import enigma
from bbz_source_caps import source_caps

ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master'

def tile_ids(level):
    source=REF/'src/stages/botanic_base';used={0};offset=0
    caps=source_caps((REF/'out/chaotix.32x').read_bytes(),level)
    secondary='Secondary (1, 2)' if level<3 else f'Secondary ({level})'
    for side,width in (('FG',64),('BG',4)):
        art=b''.join(nemesis((source/f'{side} Art {n}.bin').read_bytes()) for n in ('Primary',secondary))
        definitions=b''.join(enigma((source/f'{side} Blocks {n}.bin').read_bytes()) for n in ('Primary',secondary))
        chunks=b''.join(enigma((source/f'{side} Chunks {n}.bin').read_bytes()) for n in ('Primary',f'Secondary ({level})' if side=='FG' else secondary))
        cells=enigma((source/(f'FG Layout ({level}).bin' if side=='FG' else f'BG Layout ({"1, 2" if level<3 else level}).bin')).read_bytes())
        needed=set(cells)
        if side=='FG':needed.update(c for states in caps for state in states for c in state)
        for chunk in needed:
            for word, in struct.iter_unpack('>H',chunks[chunk*128:chunk*128+128]):
                block=word&1023
                used.update((tile&2047)+offset for tile, in struct.iter_unpack('>H',definitions[block*8:block*8+8]))
        offset+=len(art)//32
    return {old:new for new,old in enumerate(sorted(used))}

def main():
    rom=(REF/'out/chaotix.32x').read_bytes()
    raw=nemesis(rom[0x2bff9a:])
    folder=ROOT/'artunc/BBZ Scenery';folder.mkdir(exist_ok=True)
    (folder/'Lift Colors.bin').write_bytes(b''.join(rom[a:a+14] for a in (0x2d9e2a,0x2d9e38,0x2d9e46,0x2d9e54)))
    (folder/'Animation.bin').write_bytes(raw)
    # The source camera builds one scroll value per eight background pixels.
    shifts=[]
    for address in (0x2bc732,0x2bc772,0x2bc7b2,0x2bc7f2,0x2bc832):
        pointers=struct.unpack_from('>16I',rom,address)
        shifts.extend(6-(p-0xffffc262)//4 for p in pointers)
    assert len(shifts)==80 and all(1<=n<=16 for n in shifts)
    (folder/'Parallax.bin').write_bytes(bytes(0 if n==16 else (7-n)*2 for n in shifts))
    # RAM sources E200..F0FF belong to the original common animation archive.
    groups=((0x56c0,24,(0,768,1536),(4,4,4),(0,1,2)),
            (0x5ac0,4,(2304,2432,2560),(120,5,3),(0,1,2)),
            (0x5b40,4,(2688,2816,2944),(5,5,5,5),(0,1,2,1)),
            (0x59c0,8,(3072,3328,3584),(40,5,40,5),(0,1,2,1)))
    text='BBZ_Parallax: incbin "artunc/BBZ Scenery/Parallax.bin"\n        even\n'
    text+='BBZ_AnimationPixels: incbin "artunc/BBZ Scenery/Animation.bin"\n        even\n'
    report={}
    for level in range(1,6):
        ids=tile_ids(level);details=[]
        text+=f'BBZ_AnimationLevel{level}:\n'
        text+='        dc.l '+','.join(f'BBZ_Anim{level}_{g}' for g in range(4))+'\n'
        for g,(destination,count,offsets,durations,poses) in enumerate(groups):
            # Source Levels 4/5 omit the first (large flower) animation.
            active=[i for i in range(count) if destination//32+i in ids] if (level<4 or g) else []
            text+=f'BBZ_Anim{level}_{g}: dc.w {len(durations)}\n'
            text+='        dc.b '+','.join(map(str,durations))+',0'*(len(durations)&1)+'\n'
            text+='        dc.l '+','.join(f'BBZ_Anim{level}_{g}_Frame{p}' for p in poses)+'\n'
            runs=[]
            for i in active:
                target=ids[destination//32+i]
                if runs and i==runs[-1][0]+runs[-1][2] and target==runs[-1][1]+runs[-1][2]:
                    a,b,n=runs[-1];runs[-1]=(a,b,n+1)
                else:runs.append((i,target,1))
            for frame,offset in enumerate(offsets):
                text+=f'BBZ_Anim{level}_{g}_Frame{frame}: dc.w {len(runs)-1}\n'
                for start,target,n in runs:
                    text+=f'        dc.l BBZ_AnimationPixels+{offset+start*32}\n        dc.w ${target*32:04X},{n-1}\n'
            details.append(dict(original_destination=destination,tiles=active,runs=runs,durations=durations,poses=poses))
        report[level]=details
    (ROOT/'_inc/BBZ Scenery Data.asm').write_text(text)
    (folder/'source-report.json').write_text(json.dumps(dict(parallax_shifts=shifts,animation_bytes=len(raw),levels=report),indent=2)+'\n')
    print('BBZ scenery: 80 original parallax bands; four source animation scripts for five levels')

if __name__=='__main__':main()
