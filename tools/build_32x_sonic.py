"""Build upright-only 32X Sonic frames and native foreground occlusion masks."""
from pathlib import Path
import json
import math
import struct
import png_indexed
from import_sonic_sprites import native_group, asm_data
from export_sonic_sprites import png, render, word, palette
from import_players import table
from build_spring_row_views import append_spring_row_views
from test_terrain import plane
from import_ttz import enigma

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'
REMOVED=set(range(12,30))|set(range(34,46))
TAIL_FRAMES=(0,*range(9,14),*range(0x49,0x59),*range(0x81,0x85),*range(0x87,0x8b))
TAILS_GAIT=(*range(0x0e,0x16),*range(0x2e,0x34))
TAILS_ANGLED=set(range(0x16,0x2e))|set(range(0x34,0x46))
SINE=[round(math.sin(i*math.tau/256)*256) for i in range(256)]


def rotation_bounds(x,y,width,height):
    """Conservative raster bounds for each group of eight Q8 angles and both facings."""
    data=bytearray()
    for group in range(0,256,8):
        for left,right in ((x,x+width),(-x-width-1,-x-1)):
            corners=[]
            for angle in range(group,group+8):
                sine,cosine=SINE[angle],SINE[(angle+64)&255]
                scale=256/(sine*sine+cosine*cosine)
                for u in (left,right):
                    for v in (y,y+height):
                        corners.append(((cosine*u-sine*v)*scale,(sine*u+cosine*v)*scale))
            xs,ys=zip(*corners)
            x0=math.ceil(min(xs)-1e-8)
            y0=math.ceil(min(ys)-1e-8)
            w=math.floor(max(xs)+1e-8)+1-x0
            h=math.floor(max(ys)+1e-8)+1-y0
            assert -63<=x0<=0 and -63<=y0<=0 and 0<w<64 and 0<h<64
            data.extend(((-x0<<18)|(-y0<<12)|(w<<6)|h).to_bytes(3,'big'))
    return data


def tails_art_sources():
    players=ROOT/'artunc/Players'
    art,maps,dplc=[(players/f'Tails {kind}.bin').read_bytes() for kind in ('Art','Mappings','DPLC')]
    count=word(dplc,0)//2
    scripts=[]
    for frame in range(count):
        offset=word(dplc,frame*2)
        entries=word(dplc,offset)
        scripts.append(bytes([entries])+dplc[offset+2:offset+2+entries*2])
    return art,maps,table(scripts),count


def pack_sprite_pairs(data):
    """LZ pixel-pair stream; backreferences copy already expanded pixel words."""
    result=bytearray();literal=bytearray();cursor=0
    def flush():
        if literal:result.append(len(literal)-1);result.extend(literal);literal.clear()
    while cursor<len(data):
        best=0;distance=0;run=1
        while run<66 and cursor+run<len(data) and data[cursor+run]==data[cursor]:run+=1
        for start in range(cursor-1,-1,-1):
            if data[start]!=data[cursor]:continue
            count=1
            while count<67 and cursor+count<len(data) and data[start+count]==data[cursor+count]:count+=1
            if count>best:best=count;distance=cursor-start
        if run>=3 and run>=best-1:
            flush();result.extend((128+run-3,data[cursor]));cursor+=run
        elif best>=4:
            flush();result.append(192+best-4);result.extend(distance.to_bytes(2,'big'));cursor+=best
        else:
            literal.append(data[cursor]);cursor+=1
            if len(literal)==128:flush()
    flush()
    return result


def build_tails():
    art,maps,scripts,count=tails_art_sources()
    data=bytearray()
    descriptors=[]
    trim_images={}
    used_colors=set()
    for frame in range(count):
        if frame in TAILS_ANGLED:
            descriptors.append((0,0,0,0,0))
            continue
        pixels,_,_=render(maps,scripts,art,frame,cell=128)
        used_colors.update(pixels)
        points=[(i%128,i//128) for i,value in enumerate(pixels) if value]
        if not points:
            descriptors.append((0,0,0,0,0))
            continue
        xs,ys=zip(*points)
        left,right=min(xs),max(xs)+1
        top,bottom=min(ys),max(ys)+1
        # Pad to two pixels so each scanline starts on a byte boundary.
        right+=(right-left)&1
        descriptors.append((len(data),left-64,top-64,right-left,bottom-top))
        if frame in (89,90):trim_images[frame]=(right-left,bottom-top,bytes(pixels[y*128+x]for y in range(top,bottom)for x in range(left,right)))
        packed=bytearray()
        for y in range(top,bottom):
            row=pixels[y*128+left:y*128+right]
            packed.extend((row[x]<<4)|row[x+1] for x in range(0,len(row),2))
        data.extend(pack_sprite_pairs(packed))
    assert max(w*h for _,_,_,w,h in descriptors)<=4096
    maximum=max(w*h for offset,x,y,w,h in descriptors)
    assert all(w<=64 and h<=64 for offset,x,y,w,h in descriptors)
    stride=((maximum+3)&~3)+4
    slots=1<<min(2,(12300//stride).bit_length()-1)
    assert max(w*h for i,(o,x,y,w,h) in enumerate(descriptors) if i in TAIL_FRAMES)<=420
    sizes=[((max(w*h for i,(o,x,y,w,h) in enumerate(descriptors) if i%slots==slot)+3)&~3)+4 for slot in range(slots)]
    offsets=[];total=0
    for size in sizes:offsets.append(total);total+=size
    assert total<=5264,(total,sizes)
    total=5264
    text=f'TailsCacheStride: equ {stride}\nTailsCacheMask: equ {slots-1}\nTailsCacheSlots: equ {slots}\nTailsCacheBytes: equ {total}\nTailsCacheOffsets: dc.w '+','.join(map(str,offsets))+'\nTailsFrames:\n'
    bounds=bytearray()
    for frame,(offset,x,y,width,height) in enumerate(descriptors):
        pointer='0'
        text+=f'        dc.l TailsPixels+{offset}\n        dc.w {x},{y},{width},{height}\n        dc.l {pointer}\n'
    text+='TailFrameIDs:\n'+asm_data(bytes(TAIL_FRAMES))+'        cnop 0,4\n'
    text,trim_report=append_spring_row_views(text,'Tails',trim_images)
    (OUT/'tails-spring-rows.json').write_text(json.dumps(trim_report,indent=2)+'\n')
    (OUT/'tails-frames.asm').write_text(text)
    (OUT/'tails-used-colors.json').write_text(json.dumps(sorted(used_colors)))
    (OUT/'tails-rotation-bounds.bin').write_bytes(bounds)
    (OUT/'tails-pixels.bin').write_bytes(data)
    lookup=bytearray(256)
    for code,frame in enumerate(TAIL_FRAMES):lookup[frame]=code
    (OUT/'tail-frame-ids.bin').write_bytes(lookup)
    build_native_tails(art,maps,scripts,count)
    print(f'32X Tails: {count-len(TAILS_ANGLED)} frames, {len(data)} packed pixel bytes')
    return palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')[0]


def build_native_tails(art,maps,scripts,count):
    """Keep pre-level native Tails artwork with only the retained poses."""
    packed_art=bytearray()
    cue_offsets={}
    mappings=[]
    cues=[]
    for frame in range(count):
        if frame in TAILS_ANGLED:
            mappings.append(b'\0')
            cues.append(b'\0\0')
            continue
        offset=word(maps,2*frame)
        mappings.append(maps[offset:offset+1+maps[offset]*5])
        offset=word(scripts,2*frame)
        entries=scripts[offset]
        script=bytearray(struct.pack('>H',entries))
        for index in range(entries):
            entry=word(scripts,offset+1+index*2)
            if entry not in cue_offsets:
                cue_offsets[entry]=len(packed_art)//32
                start=(entry&0xfff)*32
                length=((entry>>12)+1)*32
                packed_art.extend(art[start:start+length])
            script.extend(struct.pack('>H',(entry&0xf000)|cue_offsets[entry]))
        cues.append(script)
    assert len(packed_art)//32<=4096
    (OUT/'tails-native-art.bin').write_bytes(packed_art)
    (OUT/'tails-native-maps.bin').write_bytes(table(mappings))
    (OUT/'tails-native-dplc.bin').write_bytes(table(cues))


def nemesis(raw):
    header=int.from_bytes(raw[:2],'big'); pos=2; table={}; color=0
    while raw[pos]!=255:
        value=raw[pos];pos+=1
        if value&128:color=value&15;continue
        length=value&15; count=((value>>4)&7)+1
        code=raw[pos];pos+=1
        table[length,code]=(color,count)
    pos+=1; bitpos=pos*8
    def bits(n):
        nonlocal bitpos
        value=0
        for _ in range(n):
            value=value*2+((raw[bitpos//8]>>(7-bitpos%8))&1);bitpos+=1
        return value
    pixels=[]
    while len(pixels)<(header&32767)*64:
        code=0
        for length in range(1,9):
            code=code*2+bits(1)
            if length==6 and code==63:
                count=bits(3)+1;color=bits(4);break
            if (length,code) in table:
                color,count=table[length,code];break
        else:raise ValueError('Invalid Nemesis code')
        pixels.extend([color]*count)
    packed=bytearray((pixels[i]<<4)|pixels[i+1] for i in range(0,len(pixels),2))
    if header&32768:
        for i in range(4,len(packed)):packed[i]^=packed[i-4]
    return packed


def main():
    master=ROOT/'artunc/Players/Sonic32X.png'
    retained=[i for i in range(94) if i not in REMOVED]
    if not master.exists():
        w,h,pixels,colors=png_indexed.read(ROOT/'artunc/Players/SonicSprite.png')
        assert (w,h)==(1024,384)
        compact=bytearray(1024*256)
        for cell,i in enumerate(retained):
            for y in range(64):
                compact[(cell//16*64+y)*1024+cell%16*64:(cell//16*64+y)*1024+cell%16*64+64]=pixels[(i//16*64+y)*w+i%16*64:(i//16*64+y)*w+i%16*64+64]
        png(master,1024,256,compact,colors)
    w,h,pixels,colors=png_indexed.read(master)
    (OUT/'sonic-used-colors.json').write_text(json.dumps(sorted(set(pixels))))
    assert (w,h)==(1024,256) and len(colors)<=64,'32X sheet: 16 x 4 cells, at most 64 palette entries'
    frames=[bytes(4096) for _ in range(94)]
    for cell,i in enumerate(retained):
        frames[i]=b''.join(pixels[(cell//16*64+y)*w+cell%16*64:(cell//16*64+y)*w+cell%16*64+64] for y in range(64))
    assert not any(frames[0]),'Frame zero must remain transparent'
    # Keep the existing frame IDs for scripts; removed angles contain no artwork.
    for i in REMOVED:frames[i]=bytes(4096)
    data=bytearray();descriptors=[];trim_images={}
    pixel_bits=4 if len(colors)<=16 else 6
    for index,frame in enumerate(frames):
        points=[(x,y) for y in range(64) for x in range(64) if frame[y*64+x]]
        anchor_y=32
        if points:
            xs,ys=zip(*points);x0,x1=min(xs),max(xs)+1;y0,y1=min(ys),max(ys)+1
            if 6<=index<=11 or 30<=index<=33:
                # Keep an overhanging shoe at the standing collision radius.
                anchor_y=max(anchor_y,y1-1-19)
            assert max((x-32)**2+(y-anchor_y)**2 for x,y in points)<36**2, "Sprite exceeds the 36-pixel rotation radius"
        else:x0=x1=y0=y1=32
        descriptors.append((len(data),x0-32,y0-anchor_y,x1-x0,y1-y0))
        cropped=[pixel for y in range(y0,y1) for pixel in frame[y*64+x0:y*64+x1]]
        if index==64:trim_images[index]=(x1-x0,y1-y0,bytes(cropped))
        block=2 if pixel_bits==4 else 4
        cropped += [0]*((-len(cropped))%block)
        packed=bytearray()
        for start in range(0,len(cropped),block):
            value=0
            for pixel in cropped[start:start+block]:value=value<<pixel_bits|pixel
            packed.extend(value.to_bytes(1 if pixel_bits==4 else 3,'big'))
        data.extend(pack_sprite_pairs(packed) if pixel_bits==4 else packed)
    (OUT/'sonic-pixels.bin').write_bytes(data)
    # Pointers are resolved by the SH-2 assembler, not fixed to a payload offset.
    maximum=max(w*h for offset,x,y,w,h in descriptors)
    assert all(w<=64 and h<=64 for offset,x,y,w,h in descriptors)
    stride=((maximum+3)&~3)+4
    slots=1<<min(2,(16384//stride).bit_length()-1)
    assert slots>=1 and slots&(slots-1)==0
    sizes=[((max(w*h for i,(o,x,y,w,h) in enumerate(descriptors) if i%slots==slot)+3)&~3)+4 for slot in range(slots)]
    offsets=[];total=0
    for size in sizes:offsets.append(total);total+=size
    assert total<=6760,(total,sizes)
    total=6760 # Includes the Knuckles4036B cache +2724B resident overflow.
    text=f'SonicPixelBits: equ {pixel_bits}\nSonicCacheStride: equ {stride}\nSonicCacheMask: equ {slots-1}\nSonicCacheSlots: equ {slots}\nSonicCacheBytes: equ {total}\nSonicCacheOffsets: dc.w '+','.join(map(str,offsets))+'\nSonicFrames:\n'
    bounds=bytearray();bounds_lookup={}
    for offset,x,y,width,height in descriptors:
        pointer='0'
        text+=f'        dc.l SonicPixels+{offset}\n        dc.w {x},{y},{width},{height}\n        dc.l {pointer}\n'
    text,trim_report=append_spring_row_views(text,'Sonic',trim_images)
    (OUT/'sonic-spring-rows.json').write_text(json.dumps(trim_report,indent=2)+'\n')
    (OUT/'sonic-frames.asm').write_text(text)
    (OUT/'sonic-rotation-bounds.bin').write_bytes(bounds)
    (OUT/'sine.bin').write_bytes(struct.pack('>256h',*SINE))
    forward=[round(SINE[a]*256*16384/(SINE[a]**2+SINE[(a+64)&255]**2)) for a in range(256)]
    (OUT/'forward-sine.bin').write_bytes(struct.pack('>256h',*forward))
    # Hybrid native fallback resources also omit all thirty angled images.
    # Native continue-screen fallback stays within the original 16-color palette.
    _,_,_,native_colors=png_indexed.read(ROOT/'artunc/Players/SonicSprite.png')
    remap=[0]+[min(range(1,16),key=lambda n:sum((a-b)**2 for a,b in zip(color,native_colors[n]))) for color in colors[1:]]
    native=native_group([bytes(remap[p] for p in frame) for frame in frames[:88]])
    for filename,label,records in [('sonic-map.asm','Map_Sonic_internal',native[3]),
                                   ('sonic-dplc.asm','SonicDynPLC_internal',native[4])]:
        text=label+':\n'+''.join(f'        dc.w {label}_F{i}-{label}\n' for i in range(88))
        text+=''.join(f'{label}_F{i}:\n'+asm_data(record)+'        even\n' for i,record in enumerate(records))
        (OUT/filename).write_text(text)
    (OUT/'sonic-native.bin').write_bytes(native[2])
    (OUT/'sonic-frame-report.json').write_text(json.dumps(dict(source='artunc/Players/Sonic32X.png',frames=94,
        removed_angled_frames=sorted(REMOVED),sheet_frame_ids=retained,palette_entries=len(colors),
        retained_frames=64,pixel_bytes=len(data),descriptors=descriptors),indent=2)+'\n')
    build_masks()
    from build_32x_stage_masks import build_stage_masks
    build_stage_masks()
    return colors


def build_masks():
    all_masks=bytearray();chunks=[];pattern_offsets=[];chunk_remaps=[]
    for zone in ('TTZ','GHZ','BBZ'):
        masks=[bytes(32)];mask_ids={masks[0]:0}
        pattern_offsets.append(len(all_masks))
        art=bytearray(65536)
        sources={'TTZ':[('TTZ FG.bin',0),('TTZ BG.bin',0x25e0)],
                 'GHZ':[('8x8 - GHZ1.bin',0),('8x8 - GHZ2.bin',0x39a0)],
                 'BBZ':[('BBZ Terrain.bin',0)]}[zone]
        for name,offset in sources:
            decoded=nemesis((ROOT/'artnem'/name).read_bytes());art[offset:offset+len(decoded)]=decoded
        blocks=(ROOT/f'map16/{zone}.bin').read_bytes()
        if zone=='GHZ':blocks=enigma(blocks)
        block_masks=[]
        for block in range(len(blocks)//8):
            rows=[0]*16
            for corner,tile in enumerate(struct.unpack_from('>4H',blocks,block*8)):
                if not tile&0x8000:continue
                # Native blocks store TL,TR,BL,BR words.
                tx=(corner&1)*8;ty=(corner>>1)*8
                for y in range(8):
                    for x in range(8):
                        sx=7-x if tile&0x800 else x;sy=7-y if tile&0x1000 else y
                        value=art[(tile&2047)*32+sy*4+sx//2]>>(0 if sx&1 else 4)&15
                        if value:rows[ty+y]|=1<<(15-tx-x)
            block_masks.append(rows)
        names={'TTZ':('ttz',),'GHZ':('ghz1','ghz2','ghz3'),'BBZ':('bbz1',)}[zone]
        last=max(max(row) for name in names for row in plane((ROOT/f'levels/{name}.bin').read_bytes()))
        source=(ROOT/f'map128/{zone}.bin').read_bytes()[:(last+1)*128];native=[]
        variants={}
        for (word,) in struct.iter_unpack('>H',source):
            key=word&0xfff
            if key not in variants:
                rows=block_masks[word&1023]
                if word&0x400:rows=[int(f'{row:016b}'[::-1],2) for row in rows]
                if word&0x800:rows=rows[::-1]
                mask=struct.pack('>16H',*rows)
                if mask not in mask_ids:
                    mask_ids[mask]=len(masks)
                    masks.append(mask)
                variants[key]=mask_ids[mask]
            native.append(variants[key])
        assert len(masks)<=1024, (zone, '32X terrain masks exceed ten bits')
        # Deduplicate chunk mask definitions, keeping direct word lookups fast.
        unique=[];seen={};remap={}
        for n in range(len(native)//64):
            key=tuple(native[n*64:(n+1)*64])
            if key not in seen:
                seen[key]=len(unique);unique.append(key)
            remap[n]=seen[key]
        chunks.append(b''.join(struct.pack('>64H',*chunk) for chunk in unique))
        chunk_remaps.append(remap)
        all_masks.extend(b''.join(masks))
    (OUT/'occlusion-masks.bin').write_bytes(all_masks)
    (OUT/'occlusion-ttz.bin').write_bytes(chunks[0])
    (OUT/'occlusion-ghz.bin').write_bytes(chunks[1])
    (OUT/'occlusion-bbz.bin').write_bytes(chunks[2])
    text='OcclusionLayouts:\n'
    for i,name in enumerate(('ttz','ghz1','ghz2','ghz3','bbz1')):text+=f'        dc.l MaskLayout{i}\n'
    for i,name in enumerate(('ttz','ghz1','ghz2','ghz3','bbz1')):
        rows=plane((ROOT/f'levels/{name}.bin').read_bytes())
        assert len(rows[0])<=128 and len(rows)<=32, 'Level exceeds the 32X camera packet range'
        data=b''.join(rows)
        text+=f'MaskLayout{i}:\n        dc.w {len(rows[0])},{len(rows)}\n'
        zone='TTZ' if i==0 else 'BBZ' if i==4 else 'GHZ'
        zone_index={'TTZ':0,'GHZ':1,'BBZ':2}[zone]
        offset=pattern_offsets[zone_index]
        data=bytes(chunk_remaps[zone_index][cell] for cell in data)
        text+=f'        dc.l MaskChunks{zone},MaskPatterns+{offset}\n'
        text+=asm_data(data)+'        cnop 0,4\n'
    (OUT/'occlusion-layouts.asm').write_text(text)
    print(f'32X Sonic: 64 upright frames, {len((OUT/"sonic-pixels.bin").read_bytes())} pixel bytes; {len(all_masks)//32} foreground masks')


if __name__=='__main__':main()
