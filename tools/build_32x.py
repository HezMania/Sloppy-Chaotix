"""Generate the first 32X Techno Tower backdrop and assemble its SDRAM payload."""
from pathlib import Path
import json
import math
import random
import re
import struct
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'
sys.path.insert(0,str(ROOT/'tools'))
from export_sonic_sprites import png
from build_32x_sonic import main as build_sonic, build_tails
from build_32x_hud import build_hud
from build_32x_objects import build_objects


def main():
    OUT.mkdir(exist_ok=True)
    from build_32x_ssz import main as build_ssz
    build_ssz()
    from build_32x_aa import main as build_aa
    from build_32x_mm import main as build_mm
    from build_32x_cttz import main as build_cttz
    from build_32x_island import main as build_island
    sonic_colors=build_sonic()
    tails_colors=build_tails()
    shared={}
    for i in (6,7,8):
        matches=[160+j for j,c in enumerate(sonic_colors) if j and tuple(v*31//255 for v in c)==tuple(v*31//255 for v in tails_colors[i])]
        if matches:shared[224+i]=matches[0]
    (OUT/'water-shared-colors.json').write_text(json.dumps(shared))
    pairs=[]
    for base in (160,224):
        for byte in range(256):
            hi,lo=byte>>4,byte&15
            a=(base|hi) if hi else 0;b=(base|lo) if lo else 0
            pairs.append(shared.get(a,a)<<8|shared.get(b,b))
    (OUT/'sprite-pair-tables.bin').write_bytes(struct.pack('>512H',*pairs))
    hud_colors=build_hud(ROOT, OUT)
    reserved=set(range(0,106))|set(range(128,136))|{146}|set(range(160,160+len(sonic_colors)))|set(range(224,240))|set(hud_colors)
    shared_palette=dict((value,index) for index,value in hud_colors.items())
    for offset,bank in ((160,sonic_colors),(224,tails_colors)):
        for i,(r,g,b) in enumerate(bank):
            if not i:continue
            value=0x8000|((b*31//255)<<10)|((g*31//255)<<5)|(r*31//255)
            shared_palette.setdefault(value,shared.get(offset+i,offset+i))
    shared_palette={color:slot for color,slot in shared_palette.items() if slot not in (162,163,164,165,170,171,225,233,236,238)}
    object_colors=build_objects(ROOT, OUT,[n for n in range(100,256) if n not in reserved],shared_palette)
    # Exact RGB555 aliases reclaim duplicate actor CLUT entries for supplied art.
    # The sprite pair tables already provide per-color indirection in SDRAM.
    dynamic_slots=set(__import__('json').loads((OUT/'signpost-palettes.json').read_text())['pool'])
    immutable={value:index for index,value in {**hud_colors,**object_colors}.items() if index not in dynamic_slots}
    for offset,bank in ((160,sonic_colors),(224,tails_colors)):
        for i,(r,g,b) in enumerate(bank):
            if not i:continue
            value=0x8000|((b*31//255)<<10)|((g*31//255)<<5)|(r*31//255)
            shared[offset+i]=immutable.get(value,shared.get(offset+i,offset+i))
    (OUT/'water-shared-colors.json').write_text(json.dumps(shared))
    pairs=[]
    for base in (160,224):
        for byte in range(256):
            hi,lo=byte>>4,byte&15
            a=(base|hi) if hi else 0;b=(base|lo) if lo else 0
            pairs.append(shared.get(a,a)<<8|shared.get(b,b))
    (OUT/'sprite-pair-tables.bin').write_bytes(struct.pack('>512H',*pairs))
    colors=[(0,0,0)]*256
    for i in range(1,64):
        t=(i-1)/62
        colors[i]=(int(30+65*t),int(27+43*t),int(70+75*t))
    for i in range(16):colors[100+i]=(18+i*2,18+i*2,42+i*3)
    for i in range(16):colors[128+i]=(40+i*7,95+i*7,min(255,140+i*7))
    for i in range(8):colors[144+i]=(100+i*15,100+i*15,170+i*10)
    colors[160:160+len(sonic_colors)]=sonic_colors
    colors[224:240]=tails_colors
    width,height=512,240
    pixels=bytearray(width*height)
    rng=random.Random(0x54545A)
    towers=[(x,rng.randrange(8,24),rng.randrange(82,188)) for x in range(0,192,24)]
    for y in range(height):
        for x in range(width):
            px=x%192
            band=max(0,min(62,int(y/239*62+2*math.sin(px/32+y/25))))
            value=band+1
            for bx,bw,bh in towers:
                if bx<=px<bx+bw and y>=228-bh:
                    value=100+(bx//24)%6
                    if (px-bx)%6 in (2,3) and y%9 in (2,3):value=128+((px//6+y//9)%8)
            if y<100 and (px*17+y*53)%1543==17:value=146
            pixels[y*width+x]=value
    cram=[((b*31//255)<<10)|((g*31//255)<<5)|(r*31//255) for r,g,b in colors]
    for i in range(161,160+len(sonic_colors)):cram[i]|=0x8000
    for i in range(225,240):cram[i]|=0x8000
    for index,color in hud_colors.items():cram[index]=color
    for index,color in object_colors.items():cram[index]=color
    from build_water_art import assign_colors
    assign_colors(cram,set(object_colors)|set(hud_colors))
    (OUT/'ttz-palette.bin').write_bytes(struct.pack('>256H',*cram))
    build_aa()
    build_cttz()
    build_island()
    build_mm()
    from build_32x_world import main as build_world
    build_world()
    (OUT/'ttz-texture.bin').write_bytes(b''.join(pixels[y*width:y*width+192] for y in range(height)))
    rgba=bytes(c for index in pixels for c in (*colors[index],255))
    png(OUT/'ttz-background-preview.png',width,height,rgba)
    result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',
        '32x/sh2.asm,32x/generated/sh2.bin,,32x/generated/sh2.lst'],cwd=ROOT,capture_output=True)
    (OUT/'sh2-errors.txt').write_bytes(result.stdout+result.stderr)
    if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
    data=(OUT/'sh2.bin').read_bytes()
    assert 0x1000<len(data)<=0x3f200 and len(data)%4==0,len(data)
    listing=(OUT/'sh2.lst').read_text()
    for label in ('Command','DrawWork','SonicFrames','OcclusionLayouts','BGTexture','BGPalette','ObjectFrame','ObjectCommitted','ObjectRects','ObjectWork','ObjectMaskCache','ActorMaskCache','ObjectFrameOrigin','ObjectModels','ObjectPrimitives','ObjectPixels'):
        match=re.search(r'^([0-9A-F]+)[^\n]*\b'+label+':',listing,re.M)
        assert match and int(match[1],16)%4==0, 'Unaligned SH-2 data: '+label
    def resident_label(name):
        return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
    assert resident_label('HudBootDataEnd')<=0x06000800
    assert resident_label('PlayerBankBootEnd')<=0x06000500
    assert resident_label('PlayerBankCodeEnd')+4<=0x06000800
    assert resident_label('WaterRingHookEnd')+4<=0x06000800
    assert resident_label('SSZCacheCapacity')==resident_label('SSZCacheTailOffset')+4
    assert resident_label('BBZLiftPaletteState')==resident_label('BBZTimePaletteState')+4
    # Private boss kernels embed shared renderer addresses; build them only
    # after the final shared assembly has established its symbol locations.
    from build_32x_egg import main as build_egg
    build_egg()
    from build_32x_bosses import main as build_bosses
    build_bosses([])
    from build_32x_knuckles import build as build_knuckles
    build_knuckles()
    from build_combi_banks import build as build_combi
    build_combi()
    from build_clone_palettes import build as build_clone_palettes
    build_clone_palettes()
    from build_super_sonic import build as build_super
    build_super()
    print('32X renderer payload:',len(data),'bytes')


if __name__=='__main__':main()
