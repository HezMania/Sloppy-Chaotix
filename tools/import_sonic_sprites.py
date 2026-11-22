"""Import the 94-cell Sonic sheet, preserving palette indices and edited pixels.

Usage: python tools/import_sonic_sprites.py [PATH_TO_INDEXED_PNG]
Default master: artunc/Players/SonicSprite.png. Does not modify Tails artwork.
"""
from pathlib import Path
import hashlib
import json
import math
import re
import struct
import sys
import png_indexed
import export_sonic_sprites as exporter

ROOT=Path(__file__).resolve().parents[1]
MASTER=ROOT/'artunc/Players/SonicSprite.png'


def pack_frame(pixels):
    points=[(x,y) for y in range(64) for x in range(64) if pixels[y*64+x]]
    _,ox,oy=min((len({((x-ox)//8,(y-oy)//8) for x,y in points}),ox,oy)
               for oy in range(8) for ox in range(8))
    occupied={((x-ox)//8,(y-oy)//8) for x,y in points}
    pieces=[];tiles=bytearray();tile_count=0
    while occupied:
        tx,ty=min(occupied,key=lambda point:(point[1],point[0]))
        choices=[]
        for width in range(1,5):
            for height in range(1,5):
                area={(tx+x,ty+y) for y in range(height) for x in range(width)}
                if area<=occupied:choices.append((width*height,width,height,area))
        _,width,height,area=max(choices,key=lambda item:(item[0],item[1],item[2]))
        x=ox+tx*8;y=oy+ty*8
        pieces.append((y-32,((width-1)<<2)|(height-1),tile_count,x-32))
        for xx in range(width):
            for yy in range(height):
                indices=[]
                for py in range(8):
                    for px in range(8):
                        sx=x+xx*8+px;sy=y+yy*8+py
                        indices.append(pixels[sy*64+sx] if 0<=sx<64 and 0<=sy<64 else 0)
                tiles.extend((indices[i]<<4)|indices[i+1] for i in range(0,64,2))
                tile_count+=1
        occupied-=area
    assert tile_count<=23, f'Frame exceeds the 23-tile player buffer: {tile_count}'
    assert len(pieces)<=16
    mapping=bytes([len(pieces)])+b''.join(struct.pack('>bBHb',*piece) for piece in pieces)
    return mapping,bytes(tiles),dict(tiles=tile_count,pieces=len(pieces),grid_offset=[ox,oy])


def table(frames):
    offsets=[];body=bytearray()
    for frame in frames:
        offsets.append(len(frames)*2+len(body));body.extend(frame)
        if len(body)&1:body.append(0)
    return struct.pack('>'+str(len(offsets))+'H',*offsets)+body


def native_group(frames):
    art=bytearray();maps=[];scripts=[];stats=[]
    for pixels in frames:
        mapping,tiles,info=pack_frame(pixels)
        start=len(art)//32
        # Reuse identical contiguous frame art when possible.
        match=bytes(art).find(tiles) if tiles else 0
        while match>=0 and match%32:match=bytes(art).find(tiles,match+1)
        if tiles and match>=0:start=match//32
        elif tiles:art.extend(tiles)
        entries=[];remaining=len(tiles)//32;tile=start
        while remaining:
            count=min(16,remaining)
            assert tile<4096
            entries.append(struct.pack('>H',((count-1)<<12)|tile))
            tile+=count;remaining-=count
        maps.append(mapping);scripts.append(bytes([len(entries)])+b''.join(entries));stats.append(info)
    assert len(art)<=0x10000, "Sonic dynamic-art offsets must fit the loader's 64 KB range"
    return table(maps),table(scripts),bytes(art),maps,scripts,stats


def asm_data(data):
    return ''.join('        dc.b '+','.join(f'${v:02X}' for v in data[i:i+16])+'\n' for i in range(0,len(data),16))


def main():
    source=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else MASTER
    width,height,pixels,colors=png_indexed.read(source)
    assert (width,height)==(1024,384) and len(colors)==16
    names=re.findall(r'^ptr_MS_(\w+):',(ROOT/'_maps/Sonic.asm').read_text(),re.M)
    assert len(names)==88
    frames=[]
    for cell in range(96):
        cx=cell%16*64;cy=cell//16*64
        frame=b''.join(pixels[(cy+y)*width+cx:(cy+y)*width+cx+64] for y in range(64))
        if cell<94:frames.append(frame)
        else:assert not any(frame), 'Unused trailing cells must remain blank'
    assert not any(frames[0]), 'Frame 00 must remain empty'
    base=native_group(frames[:88]);spin=native_group(frames[88:])
    for group,expected in [(base,frames[:88]),(spin,frames[88:])]:
        m,d,a,_,_,_=group
        for i,frame in enumerate(expected):
            actual,_,_=exporter.render(m,d,a,i)
            assert actual==frame, f'Frame {i}: import did not reproduce the edited pixels'
    # Convert each RGB channel to its nearest 3-bit hardware level, without reordering indices.
    channels=[tuple((value*7+127)//255 for value in color) for color in colors]
    cram=[(r<<1)|(g<<5)|(b<<9) for r,g,b in channels]
    palette=struct.pack('>16H',*cram)
    map_text='; Generated from artunc/Players/SonicSprite.png by tools/import_sonic_sprites.py\nMap_Sonic_internal:\n'
    map_text+=''.join(f'ptr_MS_{name}: dc.w MS_{name}-Map_Sonic_internal\n' for name in names)
    for name,data in zip(names,base[3]):map_text+=f'MS_{name}:\n'+asm_data(data)+'        even\n'
    plc_text='; Generated from artunc/Players/SonicSprite.png by tools/import_sonic_sprites.py\nSonicDynPLC_internal:\n'
    plc_text+=''.join(f'        dc.w SonPLC_{name}-SonicDynPLC_internal\n' for name in names)
    for name,data in zip(names,base[4]):plc_text+=f'SonPLC_{name}:\n'+asm_data(data)+'        even\n'
    outputs={ROOT/'artunc/Sonic.bin':base[2],ROOT/'artunc/Players/Sonic Spindash Art.bin':spin[2],
             ROOT/'artunc/Players/Sonic Spindash Mappings.bin':spin[0],
             ROOT/'artunc/Players/Sonic Spindash DPLC.bin':spin[1],
             ROOT/'palette/Sonic.bin':palette,ROOT/'artunc/Players/Sonic and Tails Palette.bin':palette}
    # All validation completes before replacing any engine assets.
    (ROOT/'_maps/Sonic.asm').write_text(map_text)
    (ROOT/'_maps/Sonic - Dynamic Gfx Script.asm').write_text(plc_text)
    for path,data in outputs.items():path.write_bytes(data)
    if source!=MASTER:MASTER.write_bytes(source.read_bytes())
    report=dict(source='artunc/Players/SonicSprite.png',source_sha256=hashlib.sha256(MASTER.read_bytes()).hexdigest(),
                frames=94,pixel_roundtrip=True,max_frame_tiles=max(s['tiles'] for s in base[5]+spin[5]),
                max_frame_pieces=max(s['pieces'] for s in base[5]+spin[5]),
                source_rgb=colors,cram=[f'{value:04X}' for value in cram],
                frame_info=base[5]+spin[5],
                asset_sha256={str(path.relative_to(ROOT)):hashlib.sha256(data).hexdigest() for path,data in outputs.items()})
    (ROOT/'artunc/Players/SonicSprite-import.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'Imported 94 frames; all edited pixel indices reproduced exactly; maximum {report["max_frame_tiles"]} tiles / {report["max_frame_pieces"]} pieces per frame')
    print('Embedded 16-entry palette installed for Sonic-only and Sonic & Tails modes')


if __name__=='__main__':main()
