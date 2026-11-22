"""Stage-resident foreground visibility banks for all nine playable layouts."""
import struct,collections,json
from pathlib import Path
from build_32x_sonic import nemesis
from import_ttz import enigma
from test_terrain import plane

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'

def build_stage_masks():
    from signpost_art import encode_common
    archive=bytearray(); entries=[]
    scenery=json.loads((ROOT/"artunc/BBZ Scenery/source-report.json").read_text())["levels"]
    animation=(ROOT/"artunc/BBZ Scenery/Animation.bin").read_bytes()
    names=('ttz','ghz1','ghz2','ghz3','bbz1','bbz2','bbz3','bbz4','bbz5')
    records=[(stage,name,0,0) for stage,name in enumerate(names)]
    manifest={entry['level']:entry for entry in json.loads((ROOT/'levels/bbz-zone-import.json').read_text())['levels']}
    for stage,name,upper,lower in records:
        zone='TTZ' if stage==0 else 'GHZ' if stage<4 else 'BBZ'+(name[-1] if name[-1]!='1' else '')
        art=bytearray(65536)
        sources=([('TTZ FG.bin',0),('TTZ BG.bin',0x25e0)] if stage==0 else
                 [('8x8 - GHZ1.bin',0),('8x8 - GHZ2.bin',0x39a0)] if stage<4 else
                 [(zone+' Terrain.bin',0)])
        for filename,offset in sources:
            pixels=nemesis((ROOT/'artnem'/filename).read_bytes())
            art[offset:offset+len(pixels)]=pixels
        blocks=(ROOT/f'map16/{zone}.bin').read_bytes()
        if zone=='GHZ':blocks=enigma(blocks)
        def make_masks(pixels):
            result=[]
            for words in struct.iter_unpack('>4H',blocks):
                rows=[0]*16
                for corner,tile in enumerate(words):
                    if not tile&0x8000:continue
                    for y in range(8):
                        for x in range(8):
                            sx=7-x if tile&0x800 else x;sy=7-y if tile&0x1000 else y
                            value=pixels[(tile&2047)*32+sy*4+sx//2]>>(0 if sx&1 else 4)&15
                            if value:rows[(corner//2)*8+y]|=1<<(15-(corner%2)*8-x)
                result.append(rows)
            return result
        block_masks=make_masks(art)
        variants={}
        if stage>=4:
            offsets=((0,768,1536),(2304,2432,2560),(2688,2816,2944),(3072,3328,3584))
            for group,details in enumerate(scenery[str(stage-3)]):
                poses=[]
                for offset in offsets[group]:
                    pixels=bytearray(art)
                    for start,target,count in details['runs']:
                        pixels[target*32:(target+count)*32]=animation[offset+start*32:offset+(start+count)*32]
                    poses.append(make_masks(pixels))
                for block in range(len(block_masks)):
                    masks=tuple(struct.pack('>16H',*pose[block]) for pose in poses)
                    if len(set(masks))>1:
                        assert block not in variants,('Overlapping animation groups',stage,block)
                        variants[block]=(group,masks)
                        block_masks[block]=poses[0][block]
        rows=plane((ROOT/f'levels/{name}.bin').read_bytes())
        if stage>=6:
            caps=manifest[int(name[-1])]['caps']
            rows=list(rows)
            for state,location,offset in ((upper,0,1),(lower,1,24)):
                if state:
                    patch=caps[location][state-1]
                    for y in range(3):rows[offset+y]=bytes(patch[y*64:y*64+64])
        if stage>=4:
            height=(18,22,27,27,27)[stage-4]
            rows=[row[:34] for row in rows[:height]]
        source=(ROOT/f'map128/{zone}.bin').read_bytes()
        masks=[bytes(32)];ids={(-1,(bytes(32),)):0};chunks=[];seen={};remap={};changes={}
        needed={c for row in rows for c in row}
        if stage>=6:
            needed.update(patch[y*64+x] for states in caps for patch in states for y in range(3) for x in range(34))
        for old in sorted(needed):
            native=[]
            for word, in struct.iter_unpack('>H',source[old*128:old*128+128]):
                group,poses=variants.get(word&1023,(-1,(struct.pack('>16H',*block_masks[word&1023]),)))
                flipped=[]
                for pose in poses:
                    mask=list(struct.unpack('>16H',pose))
                    if word&0x400:mask=[int(f'{v:016b}'[::-1],2) for v in mask]
                    if word&0x800:mask=mask[::-1]
                    flipped.append(struct.pack('>16H',*mask))
                key=(group,tuple(flipped))
                if key not in ids:
                    ids[key]=len(masks);masks.append(flipped[0])
                    if group>=0:changes[ids[key]]=(group,tuple(flipped))
                native.append(ids[key])
            key=tuple(native)
            if key not in seen:seen[key]=len(chunks);chunks.append(key)
            remap[old]=seen[key]
        assert len(chunks)<=256
        packed=b''.join(masks)
        pattern_ids=list(range(len(masks)))
        cells=bytes(remap[c] for row in rows for c in row)
        bank=bytearray(struct.pack('>HHIII',len(rows[0]),len(rows),0,0,16))
        bank.extend(cells);bank.extend(bytes((-len(bank))%4))
        patterns=len(bank);bank.extend(packed)
        definitions=len(bank)
        bank.extend(b''.join(struct.pack('>64H',*(pattern_ids[p] for p in c)) for c in chunks))
        struct.pack_into('>II',bank,4,definitions,patterns)
        cap_offset=0
        if stage>=6:
            cap_offset=len(bank)
            for location,offset in ((0,1),(1,24)):
                bank.extend(remap[c] for row in rows[offset:offset+3] for c in row)
                for patch in caps[location]:bank.extend(remap[patch[y*64+x]] for y in range(3) for x in range(34))
            bank.extend(bytes((-len(bank))%4))
        anim_offset=0
        if changes:
            anim_offset=len(bank)
            bank.extend(struct.pack('>I',len(changes)))
            for index,(group,poses) in changes.items():
                bank.extend(struct.pack('>II',patterns+index*32,group*2))
                bank.extend(b''.join(poses))
        entries.append((len(archive),len(bank),cap_offset,anim_offset));archive.extend(encode_common(bank));archive.extend(bytes((-len(archive))%4))
    (OUT/'stage-mask-banks.bin').write_bytes(archive)
    maximum=max(size for _,size,_,_ in entries)
    text=f'StageMaskBytes equ {maximum}\nStageMaskSources:\n'
    text+=''.join(f'        dc.l $02180000+{offset},{size//4},{caps},{anim}\n' for offset,size,caps,anim in entries)
    (OUT/'stage-mask-sources.asm').write_text(text)
    print('32X stage visibility:',len(entries),'layouts;',maximum,'resident bytes')

if __name__=='__main__':build_stage_masks()
