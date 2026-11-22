"""Original-color Botanic Base atlas, resident in the inactive TTZ texture RAM."""
import struct,re
from pathlib import Path
from build_bbz_objects import original_frames


def build_bbz(out, primitives, models, common_palette=None):
    source,frames,names=original_frames(zone=True)
    from button_art import frames as button_frames
    buttons=button_frames(common_palette)
    for title,image,flip in [('PressureSwitch',2,0),('PressureSwitchPressed',3,0),('FloorButton0',0,2),('FloorButton1',1,2)]:
        f=buttons[image];pixels={}
        for k,v in enumerate(bytes.fromhex(f['pixels'])):
            if not v:continue
            x=f['x']+k%f['width'];y=f['y']+k//f['width']
            if flip&2:y=-1-y
            pixels[x,y]=256+v # Existing immutable common palette; not BBZ CLUT.
        frames[names[title]]=[(pixels,0,0)]
    def color(n):
        r,g,b=source['palette'][n]
        return 0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    root=Path(__file__).resolve().parents[1]
    time_names=('Morning','Day','Evening','Night','Evening 4-5','Morning 5')
    time_colors=[struct.unpack('>32H',(root/f'palette/BBZ 32X {name}.bin').read_bytes()) for name in time_names]
    def color_key(n):
        index=n&127
        return tuple(0x8000|p[index-96] if 96<=index<128 else color(n) for p in time_colors)
    # Merge colors only when they match in EVERY time palette. Equal morning
    # colors must not accidentally become linked in a later variant.
    used=sorted({color_key(v) for frame in frames for pixels,dx,dy in frame for v in pixels.values() if v and v<256})
    assert len(used)<=63, ('BBZ palette exceeds its stage bank',len(used))
    palette={rgb:i+1 for i,rgb in enumerate(used)}
    assert len(used)<63
    lift_red=len(used)+1
    def pixel_index(value):return value-256 if value>=256 else lift_red if value&127==112 else palette[color_key(value)]

    data=bytearray();lookup={};overrides={};tables='';raw_records=[]
    def raw(pixels):
        left=min(x for x,y in pixels);top=min(y for x,y in pixels)
        width=(max(x for x,y in pixels)-left+2)&~1
        height=max(y for x,y in pixels)-top+1
        image=bytes(pixel_index(pixels[x,y]) if pixels.get((x,y)) else 0
                    for y in range(top,top+height) for x in range(left,left+width))
        key=(width,height,image)
        if key not in lookup:
            data.extend(bytes((-len(data))%4));offset=len(data);data.extend(image)
            n=len(primitives);primitives.append((offset,width,height));lookup[key]=n
            overrides[n]=f'BGTexture+{offset}'
            raw_records.append((n,offset,width,height,image))
        return lookup[key],left,top
    def component(pixels):
        left=min(x for x,y in pixels);top=min(y for x,y in pixels)
        width=(max(x for x,y in pixels)-left+2)&~1;height=max(y for x,y in pixels)-top+1
        rows=[bytes(pixel_index(pixels[x,y]) if pixels.get((x,y)) else 0 for x in range(left,left+width))
              for y in range(top,top+height)]
        for flags in (1,2,3):
            transformed=rows[::-1] if flags&2 else rows
            image=b''.join(row[::-1] if flags&1 else row for row in transformed)
            if (width,height,image) in lookup:return lookup[width,height,image],left,top,flags
        index,x,y=raw(pixels)
        return index,x,y,0
    gate_id,gx,gy=raw(frames[0][0][0]);gate_offset,gw,gh=primitives[gate_id]
    zone_names=list(names)[53:]
    (out/'bbz-zone-ids.asm').write_text(''.join(f'BBZZ_{name}: equ {i}\n' for i,name in enumerate(zone_names)))
    (out/'bbz-bank-size.asm').write_text('')
    for n,frame in enumerate(frames):
        title=list(names)[n]
        scale_step=next((int(title[len(prefix):]) for prefix in ('Door','RingGate') if title.startswith(prefix)),0)
        if title.startswith('PlatformPiece'):
            # The sixteen fragments are views into the intact resident sprite.
            # A source-row descriptor supplies its 128-byte stride; no second
            # copy of the platform pixels is needed in SDRAM.
            piece=int(title[len('PlatformPiece'):])
            parent_id,_,_=raw(frames[names['Platform']][0][0])
            offset,width,_=primitives[parent_id]
            index=len(primitives);primitives.append((0,16,18))
            overrides[index]=f'BBZPlatformRows{piece}+1'
            tables+=f'BBZPlatformRows{piece}: dc.l BGTexture+{offset+(piece//8)*18*width+(piece%8)*16}\n        dc.w {width},256\n        dc.l 0\n'
            models[150+n-53]=[(-8,-9,index,0)]
        elif title.startswith('LiftPose'):
            parts=[]
            for pixels,dx,dy in frame[:4]:
                index,x,y,flags=component(pixels);parts.append((dx+x,dy+y,index,flags))
            scale=source['lift_scales'][int(title[8:])]
            parent_id,gx,gy=raw(frames[names['LiftGateSource']][0][0])
            parent_offset,gw,gh=primitives[parent_id]
            height=64*256//scale
            index=len(primitives);primitives.append((0,gw,height))
            overrides[index]=f'BBZLiftScale{n}+1'
            tables+=f'BBZLiftScale{n}: dc.l BGTexture+{parent_offset}\n        dc.w {gw},{scale}\n        dc.l {-height*scale-gy*256}\n'
            parts.extend(((gx,-height-7,index,0),(-gx-gw,-height-7,index,1)))
            models[150+n-53]=parts
        elif scale_step:
            scale=(0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)[scale_step]
            parent_id,gx,gy=raw(frames[n-scale_step][0][0])
            parent_offset,gw,gh=primitives[parent_id]
            height=max(y for x,y in frame[0][0])-gy+1
            index=len(primitives);primitives.append((0,gw,height))
            overrides[index]=f'BBZZRows{n}+1'
            tables+=f'BBZZRows{n}: dc.l BGTexture+{parent_offset}\n        dc.w {gw},{scale}\n        dc.l 0\n'
            models[150+n-53]=[(gx,gy,index,0)]
        elif n in range(1,8):
            scale=(0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)[n]
            pixels=frame[0][0];height=max(y for x,y in pixels)+1
            assert gy==0
            for (x,y),value in pixels.items():
                assert frames[0][0][0].get((x,y*scale//256))==value
            index=len(primitives);primitives.append((0,gw,height))
            overrides[index]=f'BBZGateRows{n}+1'
            tables+=f'BBZGateRows{n}: dc.l BGTexture+{gate_offset}\n        dc.w {gw},{scale}\n        dc.l 0\n'
            models[83+n if n<53 else 150+n-53]=[(gx,0,index,0)]
        else:
            parts=[]
            for pixels,dx,dy in frame:
                if not pixels:continue
                images=[pixels]
                if n in (10,11):
                    images=[{(x-left,y):v for (x,y),v in pixels.items() if left<=x<left+16}
                            for left in range(-64,64,16)]
                    for left,image in zip(range(-64,64,16),images):
                        if not image:continue
                        index,x,y=raw(image);parts.append((dx+left+x,dy+y,index,0))
                    continue
                if n>=53:index,x,y,flags=component(pixels)
                else:index,x,y=raw(pixels);flags=0
                if title=='TallDoorSource':overrides[index]=f'BGTexture+{primitives[index][0]}+3'
                parts.append((dx+x,dy+y,index,flags))
            models[83+n if n<53 else 150+n-53]=parts
    # Keep descriptor-backed strided/scaled parents raw. Other images use
    # the existing multi-pose decoder in the free tail of this same bank.
    from build_32x_ssz import encode_stream
    direct=[int(v)for v in re.findall(r'BGTexture\+(\d+)',tables)]
    repacked=bytearray();regions=[];compressed=[]
    for n,old,w,h,image in raw_records:
        repacked.extend(bytes((-len(repacked))%4));new=len(repacked)
        protect=any(old<=ptr<old+len(image)for ptr in direct)or overrides[n].endswith('+3')
        repacked.extend(image if protect else encode_stream(image))
        overrides[n]=f'BGTexture+{new}'+('+3'if overrides[n].endswith('+3')else''if protect else'+2')
        primitives[n]=(new,w,h);regions.append((old,old+len(image),new))
        if not protect:compressed.append(n)
    def relocate(match):
        old=int(match[1]);return 'BGTexture+'+str(next(new+old-start for start,end,new in regions if start<=old<end))
    tables=re.sub(r'BGTexture\+(\d+)',relocate,tables)
    data=repacked
    data.extend(bytes((-len(data))%4))
    packed_bytes=len(data);assert packed_bytes+12288<=64576,packed_bytes
    bank_bytes=70720
    (out/'bbz-bank-size.asm').write_text(f'BBZPixelBytes equ 64576\nBBZPackedBytes equ {packed_bytes}\nBBZResidentBytes equ {bank_bytes}\nBossArtCapacity equ 72768\nRenderResidentBytes equ 78912\n')
    (out/'bbz-32x-pixels.bin').write_bytes(data+bytes(bank_bytes-len(data)))
    palettes=[[0]+[key[t] for key in used]+[color_key(112)[t]]+[0]*(62-len(used)) for t in range(6)]
    words=palettes[1]
    cycle_data=(Path(__file__).resolve().parents[1]/'artunc/BBZ Scenery/Lift Colors.bin').read_bytes()
    cycles=list(struct.iter_unpack('>7H',cycle_data))
    tables+='BBZLiftColorIndices: dc.w '+','.join(str(pixel_index(n)*2) for n in range(112,116))+'\n'
    tables+='BBZLiftColors: dc.w '+','.join(f'${v:04X}' for pose in range(8) for v in ([color_key(n)[1] for n in range(112,116)] if not pose else [0x8000|cycle[pose-1] for cycle in cycles]))+'\n'

    tables+=f'BBZLineColor equ {pixel_index(5)}\n'
    # The historical label remains the daytime palette for existing callers.
    tables+='BBZBankPalette: dc.w '+','.join(f'${v:04X}' for v in words)+'\n'
    tables+='BBZTimePaletteIDs: dc.b '+','.join(map(str,[0,1,2,3]*3+[0,1,4,3]+[5,1,4,3]))+'\n'
    tables+='BBZTimePalettes:\n'
    for p in palettes:tables+='        dc.w '+','.join(f'${v:04X}' for v in p)+'\n'
    print(f'32X BBZ: {len(data)} banked pixel bytes, {len(used)} original colors')
    return overrides,tables,dict(pixel_bytes=len(data),decoded_cache_bytes=64576-packed_bytes,compressed_primitives=compressed,colors=len(used),palette=words,time_palettes=palettes,
                                  source_color_indices={n:pixel_index(n) for n in range(1,128) if color_key(n) in palette})
