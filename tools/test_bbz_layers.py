"""Compare BBZ scroll against original Chaotix scripts and test player layer order."""
import json,os,struct,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address,pixels
from png_indexed import read
from build_32x_sonic import nemesis,tails_art_sources
from export_sonic_sprites import render,palette
from test_terrain import plane
from build_bbz_objects import original_frames
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master/out/chaotix.32x'

def source_origin(rom,level):
    entry=0x2b4b74+level*8+2
    ptr=entry+struct.unpack_from('>h',rom,entry)[0]
    fg=struct.unpack_from('>I',rom,ptr)[0]-0x700000
    return struct.unpack_from('>H',rom,fg)[0]

def source_raster(rom,level,cx,by):
    # InitStageCamera zeros all fractional scroll registers. sub_888254 then
    # integrates previous-camera minus current-camera at 1/64 through 1/2.
    origin=source_origin(rom,level)
    registers={0xffffc262+i*4:((origin-cx)*(1024<<i))>>16 for i in range(6)}
    index=0x2bc6a8;script_base=0x2bc6f4
    table=index+struct.unpack_from('>h',rom,index+(level*4+1)*2)[0]
    result=[]
    for line in range(224):
        row,within=divmod(by+line,128)
        script_index=struct.unpack_from('>H',rom,table+row*2)[0]
        script=script_base+struct.unpack_from('>h',rom,script_base+script_index)[0]
        while True:
            length,mode,pointer=struct.unpack_from('>HHI',rom,script)
            if within<length:break
            within-=length;script+=8
        if mode==0:value=0
        else:
            assert mode==4,mode
            address=pointer-0x700000+(within//8)*4
            register=struct.unpack_from('>I',rom,address)[0]
            value=registers[register]
        result.append(value&65535)
    return result

def scenario(region):
    rom=REF.read_bytes()
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    display=address('DisplaySprite');sonic=0xd000;tails=0xd4a0;tail=0xd4ea
    w,h,sheet,colors=read(ROOT/'artunc/Players/Sonic32X.png')
    sonic_frame=bytes(sheet[y*w+64+x] for y in range(64) for x in range(64))
    sonic_colors=[(r*31//255)<<11|((g*31//255)*2+1)<<5|b*31//255 for r,g,b in colors]
    art,maps,dplc,_=tails_art_sources();tail_frame=render(maps,dplc,art,1,cell=128)[0]
    colors,_=palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')
    tail_colors=[(r*31//255)<<11|((g*31//255)*2+1)<<5|b*31//255 for r,g,b in colors]
    scroll_lines=visible_pixels=foreground_pixels=0
    for level in range(1,6):
        core.word(0xfe10,0x200+level-1);core.word(0xfe02,1);core.run(480)
        long(sonic,display);long(tails,0);long(tail,0)
        for x,y in ((80,1536),(528,1136),(1232,2112),(80,512)):
            core.byte(0xf744,0)
            core.word(sonic+16,x+160);core.word(sonic+20,y+96);core.run(90)
            # A video boundary can cut through the RAM scroll-table build.
            # Stop the next update and inspect a completed table, not that work in progress.
            core.byte(0xf744,1);core.run(3)
            cx,cy=core.word(0xf700),core.word(0xf704);by=core.word(0xf70c)
            expected=source_raster(rom,level,cx,by)
            for line,value in enumerate(expected):
                actual=core.word(0xcc02+line*4)
                assert actual==value,('Original source parallax',level,cx,by,line,hex(actual),hex(value))
                scroll_lines+=1
        core.byte(0xf744,1);core.byte(0xfe2c,0);core.byte(0xfe2d,0)
        for slot in range(32,128):blank(0xd000+slot*0x4a)
        core.run(3)
        for slot in range(32,128):blank(0xd000+slot*0x4a)
        for a in (sonic,tails):
            long(a,display);core.byte(a+4,4);core.byte(a+0x20,0);core.byte(a+0x26,0);core.byte(a+0x2a,0)
            core.byte(a+0x22,0);core.byte(a+0x2d,0)
        core.word(sonic+10,0x780);core.word(tails+10,0x5c0)
        zone='BBZ'+(str(level) if level>1 else '')
        chunks=(ROOT/f'map128/{zone}.bin').read_bytes();blocks=(ROOT/f'map16/{zone}.bin').read_bytes()
        art=nemesis((ROOT/f'artnem/{zone} Terrain.bin').read_bytes());layout=plane((ROOT/f'levels/bbz{level}.bin').read_bytes())
        def high(x,y):
            wx,wy=cx+x,cy+y
            chunk=layout[wy//128][wx//128]
            block=struct.unpack_from('>H',chunks,chunk*128+((wy//16&7)*8+(wx//16&7))*2)[0]
            bx,by=wx&15,wy&15
            if block&0x400:bx=15-bx
            if block&0x800:by=15-by
            word=struct.unpack_from('>H',blocks,(block&1023)*8+(by//8*2+bx//8)*2)[0]
            if not word&0x8000:return False
            tx,ty=bx&7,by&7
            if word&0x800:tx=7-tx
            if word&0x1000:ty=7-ty
            return bool(art[(word&2047)*32+ty*4+tx//2]>>(0 if tx&1 else 4)&15)
        candidates=[]
        for y in range(48,192,8):
            for x in range(48,272,8):
                score=sum(high(x+dx,y+dy) for dx,dy in ((0,0),(-8,0),(8,0),(0,8),(0,-8)))
                candidates.append((score,x,y))
        points=sorted(candidates,reverse=True)[:4]
        assert points[0][0]>0,('No high-priority terrain fixture',level,cx,cy)
        for _,x,y in points:
            for actor,source,side,colors in ((sonic,sonic_frame,64,sonic_colors),(tails,tail_frame,128,tail_colors)):
                core.byte(sonic+0x22,0);core.byte(tails+0x22,0)
                core.word(actor+16,cx+x);core.word(actor+20,cy+y);core.byte(actor+0x22,1)
                core.run(6);actual=pixels(core)
                for i,color in enumerate(source):
                    if not color:continue
                    px,py=x+i%side-side//2,y+i//side-side//2
                    if not (0<=px<320 and 0<=py<224):continue
                    assert actual[py][px]==colors[color],('Terrain covered player',level,hex(actor),px,py,hex(actual[py][px]),hex(colors[color]))
                    visible_pixels+=1;foreground_pixels+=high(px,py)
        core.save_frame(f'bbz-layers-{region}-{level}.png')
    # The source's 32X foreground wall still covers low-priority players;
    # its checkerboard fade must leave their pixels visible through the holes.
    reference,wall_frames,_=original_frames()
    from test_bbz_times import apply_source_colors
    apply_source_colors(reference,level=5)
    wall=0xd000+60*0x4a
    low_colors={}
    for frame in (10,11):
        blank(wall);long(wall,display);long(wall+12,address('Map_BBZObjects'))
        core.byte(wall+4,0x44);core.byte(wall+7,64);core.word(wall+8,3*0x80)
        core.word(wall+16,cx+160);core.word(wall+20,cy+120);core.byte(wall+0x22,frame)
        expected={}
        for values,dx,dy in wall_frames[frame]:
            for (x,y),color in values.items():
                r,g,b=reference['palette'][color]
                expected[x+dx+160,y+dy+120]=((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
        for actor,source,side,colors in ((sonic,sonic_frame,64,sonic_colors),(tails,tail_frame,128,tail_colors)):
            core.byte(sonic+0x22,0);core.byte(tails+0x22,0)
            core.word(actor+16,cx+160);core.word(actor+20,cy+120);core.byte(actor+0x22,1)
            core.run(6);actual=pixels(core);covered=holes=0
            for i,color in enumerate(source):
                if not color:continue
                px,py=160+i%side-side//2,120+i//side-side//2
                if (px,py) in expected:
                    assert actual[py][px]==expected[px,py],('Foreground wall lost priority',frame,hex(actor),px,py,hex(actual[py][px]),hex(expected[px,py]),hex(colors[color]))
                    covered+=1
                else:
                    assert actual[py][px]==colors[color],('Wall fade hid a player pixel',frame,hex(actor),px,py)
                    holes+=1
            assert covered and (frame==10 or holes),('Wall fixture coverage',frame,covered,holes)
    assert foreground_pixels>100
    return dict(levels=5,source_scroll_lines=scroll_lines,player_pixels=visible_pixels,player_pixels_over_high_terrain=foreground_pixels,both_characters=True,foreground_wall_and_fade=True)

if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
