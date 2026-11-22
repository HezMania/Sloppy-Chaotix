"""Export editable indexed Sonic sprite sheets without changing game assets."""
from pathlib import Path
import csv
import hashlib
import json
import math
import re
import struct
import subprocess
import zlib

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'exports/Sonic'
CELL=64
COLS=16
FONT={'0':['111','101','101','101','111'],'1':['010','110','010','010','111'],
'2':['111','001','111','100','111'],'3':['111','001','111','001','111'],
'4':['101','101','111','001','001'],'5':['111','100','111','001','111'],
'6':['111','100','111','101','111'],'7':['111','001','010','010','010'],
'8':['111','101','111','101','111'],'9':['111','101','111','001','111'],
'A':['010','101','111','101','101'],'B':['110','101','110','101','110'],
'C':['111','100','100','100','111'],'D':['110','101','101','101','110'],
'E':['111','100','111','100','111'],'F':['111','100','111','100','100'],
'S':['111','100','111','001','111']}


def chunk(tag,data):
    return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)


def png(path,width,height,pixels,palette=None):
    channels=1 if palette else 4
    assert len(pixels)==width*height*channels
    rows=b''.join(b'\0'+pixels[y*width*channels:(y+1)*width*channels] for y in range(height))
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',width,height,8,3 if palette else 6,0,0,0))
    if palette:
        assert len(palette)==16 and max(pixels)<16
        data+=chunk(b'PLTE',bytes(c for color in palette for c in color))
        data+=chunk(b'tRNS',bytes([0]+[255]*15))
    data+=chunk(b'IDAT',zlib.compress(rows,9))+chunk(b'IEND',b'')
    path.write_bytes(data)
    # Verify the saved PNG's compressed pixel stream and palette indices.
    offset=8;compressed=bytearray()
    while offset<len(data):
        n=struct.unpack_from('>I',data,offset)[0];tag=data[offset+4:offset+8];payload=data[offset+8:offset+8+n]
        assert zlib.crc32(tag+payload)&0xffffffff==struct.unpack_from('>I',data,offset+8+n)[0]
        if tag==b'IDAT':compressed.extend(payload)
        offset+=n+12
    assert zlib.decompress(compressed)==rows


def word(data,offset):return struct.unpack_from('>H',data,offset)[0]


def assemble(source,name):
    build=OUT/'.build';build.mkdir(exist_ok=True)
    wrapper=build/(name+'.asm');binary=build/(name+'.bin')
    wrapper.write_text(' org 0\n include "'+source+'"\n')
    arg=wrapper.relative_to(ROOT).as_posix()+','+binary.relative_to(ROOT).as_posix()
    result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',arg],cwd=ROOT,capture_output=True)
    assert result.returncode==0,result.stdout.decode(errors='replace')
    return binary.read_bytes()


def palette(path):
    raw=path.read_bytes();assert len(raw)==32
    words=struct.unpack('>16H',raw)
    colors=[tuple(((value>>shift)&7)*255//7 for shift in (1,5,9)) for value in words]
    return colors,words


def render(mapping,dplc,art,index,cell=CELL):
    d=word(dplc,index*2);count=dplc[d];loaded=[]
    for i in range(count):
        entry=word(dplc,d+1+i*2);start=entry&0xfff;length=(entry>>12)+1
        assert (start+length)*32<=len(art)
        loaded.extend(range(start,start+length))
    m=word(mapping,index*2);pieces=[];pixels=bytearray(cell*cell)
    refs=[None]*(cell*cell)
    for i in range(mapping[m]):
        y,size,tile,x=struct.unpack_from('>bBHb',mapping,m+1+i*5)
        width=((size>>2)&3)+1;height=(size&3)+1;base=tile&0x7ff
        assert (tile&0x6000)==0, 'Unexpected non-player palette line'
        assert base+width*height<=len(loaded),(index,base,width,height,len(loaded))
        pieces.append((x,y,width,height,tile,base))
    for x,y,width,height,flags,base in reversed(pieces):
        for py in range(height*8):
            for px in range(width*8):
                sx=width*8-1-px if flags&0x800 else px
                sy=height*8-1-py if flags&0x1000 else py
                source_tile=loaded[base+(sx//8)*height+sy//8]
                nibble=(sy%8)*8+sx%8
                value=(art[source_tile*32+nibble//2]>>(0 if nibble&1 else 4))&15
                dx=x+px+cell//2;dy=y+py+cell//2
                if not (0<=dx<cell and 0<=dy<cell):
                    assert value==0, "Nontransparent sprite pixel falls outside its cell"
                    continue
                if value:
                    pixels[dy*cell+dx]=value
                    refs[dy*cell+dx]=(source_tile,nibble)
    # A visible pixel must reproduce its original source-art palette index exactly.
    for offset,ref in enumerate(refs):
        if ref:
            tile,nibble=ref
            assert pixels[offset]==(art[tile*32+nibble//2]>>(0 if nibble&1 else 4))&15
    return pixels,loaded,[{'x':x,'y':y,'width_tiles':w,'height_tiles':h,'tile_word':f'{f:04X}'} for x,y,w,h,f,_ in pieces]


def raw_sheet(path,art,colors):
    count=len(art)//32;width=32*8;height=math.ceil(count/32)*8
    pixels=bytearray(width*height)
    for tile in range(count):
        for y in range(8):
            for x in range(8):
                value=art[tile*32+y*4+x//2]
                pixels[((tile//32)*8+y)*width+(tile%32)*8+x]=(value>>(0 if x&1 else 4))&15
    png(path,width,height,pixels,colors)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    mapping=assemble('_maps/Sonic.asm','sonic-map')
    dplc=assemble('_maps/Sonic - Dynamic Gfx Script.asm','sonic-dplc')
    names=re.findall(r'^ptr_MS_(\w+):', (ROOT/'_maps/Sonic.asm').read_text(),re.M)
    sources=[('base',mapping,dplc,(ROOT/'artunc/Sonic.bin').read_bytes(),names),
             ('spindash',(ROOT/'artunc/Players/Sonic Spindash Mappings.bin').read_bytes(),
              (ROOT/'artunc/Players/Sonic Spindash DPLC.bin').read_bytes(),
              (ROOT/'artunc/Players/Sonic Spindash Art.bin').read_bytes(),[f'Spindash_{i}' for i in range(6)])]
    count=sum(len(s[-1]) for s in sources);width=COLS*CELL;height=math.ceil(count/COLS)*CELL
    sheet=bytearray(width*height);frames=[]
    for group,m,d,art,labels in sources:
        for index,name in enumerate(labels):
            pixels,tiles,pieces=render(m,d,art,index)
            cell=len(frames);cx=(cell%COLS)*CELL;cy=(cell//COLS)*CELL
            for y in range(CELL):sheet[(cy+y)*width+cx:(cy+y)*width+cx+CELL]=pixels[y*CELL:(y+1)*CELL]
            frames.append(dict(cell=cell,label=f'{index:02X}' if group=='base' else f'SD{index}',name=name,
                               group=group,runtime_frame=f'{index:02X}',x=cx,y=cy,width=CELL,height=CELL,
                               origin=[cx+32,cy+32],source_tiles=tiles,pieces=pieces))
    colors,words=palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')
    solo,solo_words=palette(ROOT/'palette/Sonic.bin')
    png(OUT/'Sonic Sprite Sheet.png',width,height,sheet,colors)
    png(OUT/'Sonic Sprite Sheet - Sonic Only Palette.png',width,height,sheet,solo)
    raw_sheet(OUT/'Sonic Source Tiles.png',sources[0][3],colors)
    raw_sheet(OUT/'Sonic Spindash Source Tiles.png',sources[1][3],colors)
    gw=width;gh=math.ceil(count/COLS)*80;guide=bytearray(gw*gh*4)
    def put(x,y,color):guide[(y*gw+x)*4:(y*gw+x)*4+4]=bytes((*color,255))
    for y in range(gh):
        for x in range(gw):put(x,y,(64,64,64) if (x//8+y//8)&1 else (48,48,48))
    for frame in frames:
        x=frame['x'];y=(frame['cell']//COLS)*80
        for yy in range(80):put(x,y+yy,(110,110,110))
        for xx in range(CELL):put(x+xx,y,(110,110,110))
        for n,char in enumerate(frame['label']):
            for yy,row in enumerate(FONT[char]):
                for xx,bit in enumerate(row):
                    if bit=='1':
                        for dy in range(2):
                            for dx in range(2):put(x+4+n*8+xx*2+dx,y+2+yy*2+dy,(240,240,240))
        for yy in range(CELL):
            for xx in range(CELL):
                value=sheet[(frame['y']+yy)*width+x+xx]
                if value:put(x+xx,y+14+yy,colors[value])
    png(OUT/'Sonic Sprite Sheet Guide.png',gw,gh,guide)
    palettes={}
    for name,cols,md in [('Current',colors,words),('Sonic Only',solo,solo_words)]:
        (OUT/f'Sonic Palette - {name}.gpl').write_text('GIMP Palette\nName: Sonic '+name+'\nColumns: 16\n# Index 0 is transparent\n'+''.join(f'{r:3} {g:3} {b:3} Index {i:02X} MD {md[i]:04X}\n' for i,(r,g,b) in enumerate(cols)))
        palettes[name]=[dict(index=i,cram=f'{md[i]:04X}',rgb=list(color),transparent=i==0) for i,color in enumerate(cols)]
    (OUT/'Sonic Sprite Sheet.json').write_text(json.dumps(dict(columns=COLS,cell_size=CELL,frame_count=count,
        palette_note='3-bit CRAM channels expanded linearly to 0-255; palette index 0 is transparent.',
        palettes=palettes,frames=frames),indent=2)+'\n')
    with (OUT/'Sonic Frame Index.csv').open('w',newline='') as file:
        writer=csv.writer(file);writer.writerow(['Cell','Label','Name','Group','Runtime frame hex','X','Y','Width','Height'])
        writer.writerows([f[k] for k in ['cell','label','name','group','runtime_frame','x','y','width','height']] for f in frames)
    (OUT/'README.txt').write_text('''SONIC SPRITE EXPORT

Sonic Sprite Sheet.png is the editable sheet using the current default Sonic & Tails palette.
Sonic Sprite Sheet - Sonic Only Palette.png uses the Sonic-only palette with identical pixel indices.
Both are indexed PNGs with 16 palette entries, transparency at index 0, and no scaling or filtering.
The labeled guide is for reference; edit the clean sheet, not the guide.

Layout: 16 columns, 64 by 64 pixel cells, origin at (32,32) in every cell.
Frames 00-57 are the 88 base frames, including the intentionally empty frame 00.
The last six occupied cells, SD0-SD5, are the Sonic 2 spindash frames.
The remaining cells on the last row are blank. Frame names and source mappings are in CSV/JSON.
All frames face the source direction; the engine mirrors them at runtime.

Keep the original dimensions, cell positions and pixel scale when editing.
Preserve palette index 0 for transparency and use nearest-neighbor scaling for previews.
To change shared palette colors, use an indexed-color editor's palette-edit mode.
The .gpl files list the 16 palette indices and original Mega Drive CRAM values.
A Mega Drive palette line has 16 entries, including the transparent entry.

Source tile sheets are also included. Multiple animation frames can share source tiles;
changing one frame in isolation can require splitting shared tiles when importing later.
Exporting does not modify the ROM, art, mappings or palette files.
Edited sheets are not automatically imported by the current build process.

Regenerate with: python tools/export_sonic_sprites.py
''')
    print(f'Exported {count} frames ({len(names)} base + 6 spindash) to {OUT}')
    print(f'Editable indexed PNG: {width} x {height}; 16 colors; transparent index 0')


if __name__=='__main__':main()
