"""Verify actual SH-2 sprite output, rotation, mirroring, clipping and visibility."""
from pathlib import Path
import json
import math
import os
import re
import struct
import subprocess
import sys
import traceback
from collections import Counter
import test_sound as emulator
from png_indexed import read
from build_32x_sonic import REMOVED, tails_art_sources, nemesis
from import_ttz import enigma
from export_sonic_sprites import render, palette as native_palette
from test_terrain import plane

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'


def address(label):
    match=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',Path(os.environ.get('ENGINE_TEST_LISTING',str(ROOT/'sonic32x.lst'))).read_text(),re.M)
    assert match,label
    equate=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',match[0])
    return int(equate[1] if equate else match[1],16)


def physical_rom_offset(cpu_address, *, image=None, size=0):
    """Resolve a fixed 68000 code/data address to its cartridge file offset.

    Listing addresses remain runtime addresses for JSR/PC/object callbacks.
    The enabled32X fixed mirror880000..8FFFFF aliases physical0..7FFFF.
    A900000 bank-window pointer cannot identify a file offset without selector
    ownership and is deliberately rejected. Legacy physical labels remain valid.
    """
    value=address(cpu_address) if isinstance(cpu_address,str) else cpu_address
    assert isinstance(value,int) and 0<=value<=0xFFFFFF,('Invalid ROM address',value)
    assert isinstance(size,int) and size>=0,('Invalid ROM size',size)
    if 0x880000<=value<0x900000:
        offset=value-0x880000
        assert offset+size<=0x80000,('Fixed mirror span crosses bank window',hex(value),size)
    else:
        assert value<0x400000,('Ambiguous banked or non-ROM address',hex(value))
        offset=value
        assert offset+size<=0x400000,('Cartridge span out of bounds',hex(value),size)
    if image is not None:assert offset+size<=len(image),('ROM file span out of bounds',hex(value),size,len(image))
    return offset


def rom_bytes(image,cpu_address,size):
    offset=physical_rom_offset(cpu_address,image=image,size=size)
    return bytes(image[offset:offset+size])


def patch_rom(image,cpu_address,payload):
    payload=bytes(payload);offset=physical_rom_offset(cpu_address,image=image,size=len(payload))
    before=len(image);image[offset:offset+len(payload)]=payload
    assert len(image)==before,'ROM patch changed the cartridge size'


def pack_rom(fmt,image,cpu_address,*values):
    patch_rom(image,cpu_address,struct.pack(fmt,*values))


def diagnostic_rom_address(*,offset=0,size=512,legacy=0x95000,override_env=None,symbol_lookup=None):
    """Use only the allocator-exported fixed diagnostic reservation on RV0."""
    lookup=symbol_lookup or address
    mapped=0x880000<=lookup('Mars_VBlank')<0x900000
    override=os.environ.get(override_env) if override_env else None
    if not mapped:return int(override,0) if override else legacy
    start=lookup('RuntimeDiagnosticStart');end=lookup('RuntimeDiagnosticEnd')
    # Allocators may explicitly export physical boundaries or CPU aliases.
    if 0<=start<end<=0x80000:start+=0x880000;end+=0x880000
    assert 0x880000<=start<end<=0x900000,('Invalid fixed diagnostic reservation',hex(start),hex(end))
    result=int(override,0) if override else start+offset
    assert offset>=0 and size>0 and start<=result and result+size<=end,('Diagnostic span outside owned reservation',hex(result),size,hex(start),hex(end))
    return result


def wait_mapped_title(core,limit=1800):
    """Wait for actual title readiness after the RV0 full-cartridge checksum."""
    if not 0x880000<=address('Mars_VBlank')<0x900000:return 0
    for frame in range(limit+1):
        if core.byte(0xf600)==4:
            # Mode is assigned before title art/fade/input setup completes.
            # This boot-only settle precedes every measurement window.
            core.run(120)
            assert core.byte(0xf600)==4,'Title exited before test input'
            return frame+120
        if frame<limit:core.run(1)
    raise AssertionError(('Mapped ROM did not reach title',limit,core.byte(0xf600)))


def pixels(core):
    data,w,h,pitch,fmt=core.frame
    assert (w,h,fmt)==(320,224,2)
    return [[struct.unpack_from('<H',data,y*pitch+x*2)[0] for x in range(w)] for y in range(h)]


def verify_motion_sync(core,display,palette,sonic_source,sonic_anchor):
    sonic, tails = 0xd000, 0xd000 + 16*0x4a
    marker=0xd000+20*0x4a
    for actor in (sonic,tails,marker):
        core.word(actor,display>>16)
        core.word(actor+2,display)
    # A native points marker in an otherwise unused slot marks the same physics frame.
    ring_map=address('Map_Poi')
    core.word(marker+0xc,ring_map>>16)
    core.word(marker+0xe,ring_map)
    core.word(marker+0xa,0xa797)
    core.byte(marker+4,4)
    core.byte(marker+7,16)
    core.run(6)
    core.byte(0xf744,1)
    core.word(sonic+10,0x8780)
    core.word(tails+10,core.word(tails+10)|0x8000)
    core.byte(tails+0x22,0x10)
    core.byte(tails+0x20,0)
    core.byte(tails+0x26,32)
    core.byte(tails+0x2a,0)
    core.byte(sonic+0x22,8)
    core.byte(sonic+0x20,0)
    core.byte(sonic+0x26,32)
    core.byte(sonic+0x2a,0)

    def bands():
        image=pixels(core)
        return image[38:88],image[90:132],image[13:36]

    templates=[]
    for x in (128,240):
        for actor,y in ((sonic,64),(tails,113),(marker,24)):
            core.word(actor+16,core.word(0xf700)+x)
            core.word(actor+20,core.word(0xf704)+y)
        core.run(8)
        templates.append(bands())
    samples=[[(x,y) for y,row in enumerate(band) for x,value in enumerate(row)
              if templates[1][actor][y][x]!=value and
              (actor or value in palette or templates[1][actor][y][x] in palette) and
              (actor!=2 or abs(x-128)<12 or abs(x-240)<12)]
             for actor,band in enumerate(templates[0])]
    # Map_Poi frame0 is the supplied two-tile100-point glyph at(-8,-4).
    # Vote only on its nontransparent source pixels: animated scenery inside
    # a template-difference rectangle can otherwise outvote this small marker.
    point_art=nemesis((ROOT/'artnem/Points.bin').read_bytes())
    marker_indices=[];marker_color_samples={}
    for tile in range(2):
        for sy in range(8):
            for sx in range(8):
                byte=point_art[tile*32+sy*4+sx//2]
                index=(byte>>(0 if sx&1 else 4))&15
                if not index:continue
                dx,dy=tile*8+sx-8,sy-4
                # The second reference follows16 settling frames; the first
                # may precede completion of the original Points PLC upload.
                values=[templates[1][2][24+dy-13][240+dx]]
                marker_color_samples.setdefault(index,[]).extend(values)
                marker_indices.append((dx,dy,index))
    # A native priority sprite can be partially covered by an original32X
    # object. Infer each source palette index from its modal reference color,
    # retaining ALL opaque source pixels in the live vote and visibility test.
    marker_colors={index:Counter(values).most_common(1)[0][0]for index,values in marker_color_samples.items()}
    marker_support=[(dx,dy,marker_colors[index])for dx,dy,index in marker_indices]
    assert len(marker_support)>=64,'Motion fixture has insufficient original native marker support'
    for i,x in ((1,240),):
        errors=sum(templates[i][2][24+dy-13][x+dx]!=color for dx,dy,color in marker_support)
        assert errors<len(marker_support)//3,('Native marker reference lacks original glyph support',hex(core.word(0xfe10)),i,errors,len(marker_support),core.byte(marker+0x22),marker_colors)

    # Alternate positions from Sonic's object callback so both actors move in
    # the same native update, independent of where retro_run stops the CPUs.
    code=struct.pack('>17HI',
        0x3038,0xfe04,        # move.w (v_framecount).w,d0
        0x0240,1,             # andi.w #1,d0
        0xc0fc,112,           # mulu.w #112,d0
        0x0640,128,           # addi.w #128,d0
        0xd078,0xf700,        # add.w (v_screenposx).w,d0
        0x3140,0x10,          # move.w d0,obX(a0)
        0x31c0,tails+16,      # move.w d0,(Tails+obX).w
        0x31c0,marker+16,     # move.w d0,(marker+obX).w
        0x4ef9,display)       # jmp DisplaySprite
    if os.environ.get('PLAYER_SYNC_PHASE_NEGATIVE')=='1':
        needle=struct.pack('>HH',0x31c0,marker+16)
        assert code.count(needle)==1
        opposite=struct.pack('>6H',0x9078,0xf700,0x0a40,112,0xd078,0xf700)
        code=code.replace(needle,opposite+needle)
        assert len(code)<=64,'Negative marker callback exceeds fixture scratch'
    for offset,value in enumerate(code):core.byte(0xf5c0+offset,value)
    core.word(sonic,0xff)
    core.word(sonic+2,0xf5c0)
    core.run(4)
    # Classify Tails only on independently reconstructed sprite pixels. Native
    # palette/tile animation can change thousands of background pixels between
    # the two templates; those pixels must not vote on the actor's frame.
    art,maps,dplc,_=tails_art_sources()
    source=render(maps,dplc,art,0x10,cell=128)[0]
    tail_colors,_=native_palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')
    tail_rgb=[((r*31//255)<<11)|(((g*31//255)*2+1)<<5)|(b*31//255) for r,g,b in tail_colors]
    sin=round(math.sin(32*math.tau/256)*256)
    cos=round(math.cos(32*math.tau/256)*256)
    tail_support=[]
    for dy in range(-23,19):
        for dx in range(-36,36):
            sx=64+((cos*dx+sin*dy)>>8)
            sy=64+((-sin*dx+cos*dy)>>8)
            index=source[sy*128+sx]
            if index:tail_support.append((dx,dy,tail_rgb[index]))
    assert len(tail_support)>100,'Motion fixture has no meaningful Tails sprite support'
    # Sonic must also vote only on independently reconstructed actor pixels.
    # Matching palette colors in animated scenery are not actor evidence.
    sonic_support=[]
    for dy in range(-26,24):
        for dx in range(-36,36):
            sx=32+((cos*dx+sin*dy)>>8)
            sy=sonic_anchor+((-sin*dx+cos*dy)>>8)
            index=sonic_source[sy*64+sx] if 0<=sx<64 and 0<=sy<64 else 0
            if index:sonic_support.append((dx,dy,palette[index-1]))
    assert len(sonic_support)>100,'Motion fixture has no meaningful Sonic sprite support'
    previous=None
    max_tail_error=0
    phase_trace=[]
    for _ in range(24):
        core.run(1)
        image=bands()
        pair=[]
        pair_errors=[]
        for actor,points in enumerate(samples):
            if actor==0:
                errors=[sum(image[0][64+dy-38][x+dx]!=color for dx,dy,color in sonic_support)
                        for x in (128,240)]
                if min(errors)>=len(sonic_support)//3:
                    core.save_frame(str(ROOT/'TEMPfolder/player-source-failure.png'))
                    (ROOT/'TEMPfolder/player-source-failure-ram.bin').write_bytes(bytes(core.byte(i)for i in range(65536)))
                    core.dll.retro_serialize_size.restype=emulator.C.c_size_t
                    failure_size=core.dll.retro_serialize_size()
                    failure_state=emulator.C.create_string_buffer(failure_size)
                    assert core.dll.retro_serialize(failure_state,failure_size)
                    (ROOT/'TEMPfolder/player-source-failure.state').write_bytes(failure_state.raw)
                assert min(errors)<len(sonic_support)//3, ('Sonic trails or missing source pixels',hex(core.word(0xfe10)),errors)
            elif actor==1:
                errors=[sum(image[1][113+dy-90][x+dx]!=color for dx,dy,color in tail_support)
                        for x in (128,240)]
                assert min(errors)<len(tail_support)//3, ('Tails trails or missing pixels',errors)
                max_tail_error=max(max_tail_error,min(errors))
            else:
                if os.environ.get('PLAYER_SYNC_LEGACY_MARKER')=='1':
                    errors=[sum(image[actor][y][x]!=template[actor][y][x]for x,y in points)for template in templates]
                else:
                    errors=[sum(image[2][24+dy-13][x+dx]!=color for dx,dy,color in marker_support)for x in(128,240)]
                    assert min(errors)<len(marker_support)//3,('Native marker trails or missing source pixels',errors)
                    assert max(errors)>=len(marker_support)//3,('Native marker duplicated across both frames',errors)
            pair.append(errors.index(min(errors)))
            pair_errors.append(errors)
        if not pair[0]==pair[1]==pair[2]:
            core.save_frame(str(ROOT/'TEMPfolder/player-sync-failure.png'))
            (ROOT/'TEMPfolder/player-sync-failure-ram.bin').write_bytes(bytes(core.byte(i)for i in range(65536)))
        if os.environ.get('PLAYER_SYNC_TRACE'):
            phase_trace.append(dict(pair=pair,classification_errors=pair_errors,native_frame=core.word(0xfe04),native_vblank=core.word(0xfe0e),
                sequence=core.word(0xf58e),last_native_ACK=core.word(0xf584),earlypublished=core.word(0xf598),
                actorX=[core.word(a+16)for a in(sonic,tails,marker)],stage=core.word(0xfe10),
                wait_entry_HV_seq_ACK=[core.word(marker+0x30+i*2)for i in range(3)],
                wait_exit_HV_seq_ACK=[core.word(marker+0x36+i*2)for i in range(3)],
                consume_HV_frame_seq_ACK=[core.word(marker+0x3c+i*2)for i in range(4)],
                sprite_upload_HV_frame=[core.word(marker+0x44+i*2)for i in range(2)]))
            Path(os.environ['PLAYER_SYNC_TRACE']).write_text(json.dumps(phase_trace,indent=2)+'\n')
            Path(os.environ['PLAYER_SYNC_TRACE']).with_name(Path(os.environ['PLAYER_SYNC_TRACE']).stem+f'-{core.word(0xfe10):04x}.json').write_text(json.dumps(phase_trace,indent=2)+'\n')
            if not pair[0]==pair[1]==pair[2]:
                core.dll.retro_serialize_size.restype=emulator.C.c_size_t
                size=core.dll.retro_serialize_size();saved=emulator.C.create_string_buffer(size)
                assert core.dll.retro_serialize(saved,size)
                Path(os.environ['PLAYER_SYNC_TRACE']).with_suffix('.state').write_bytes(saved.raw)
        assert pair[0]==pair[1]==pair[2], ('Player sprites and native marker presented different frames',hex(core.word(0xfe10)),pair)
        assert pair[0]!=previous, 'Motion fixture repeated a displayed frame'
        previous=pair[0]
    core.word(marker,0)
    core.word(marker+2,0)
    return dict(zone=core.word(0xfe10),frames=24,sonic_sprite_support=len(sonic_support),tails_sprite_support=len(tail_support),
                native_marker_source_support=len(marker_support),legacy_marker_classifier=os.environ.get('PLAYER_SYNC_LEGACY_MARKER')=='1',
                tails_max_pixel_error=max_tail_error,exact_phase_and_alternation=True)


def verify_tails_pixels(core,display,gait_only=False,body_slot=16):
    art,maps,dplc,_=tails_art_sources()
    colors,_=native_palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')
    rgb565=[((r*31//255)<<11)|(((g*31//255)*2+1)<<5)|(b*31//255) for r,g,b in colors]
    body,tail=(0xd000+slot*0x4a for slot in (body_slot,17))
    sonic=0xd000+(16 if body_slot==0 else 0)*0x4a
    for actor in (sonic,body,tail):
        core.word(actor,display>>16)
        core.word(actor+2,display)
    core.run(6)
    core.byte(sonic+0x22,0);core.byte(sonic+0x26,0)
    for actor in (body,tail):core.byte(actor+0x26,0);core.byte(actor+0x2a,0)
    cx,cy=core.word(0xf700),core.word(0xf704)
    x,y=192,64
    for actor in (body,tail):
        core.word(actor+0x10,cx+x)
        core.word(actor+0x14,cy+y)
        core.word(actor+0xa,0x85c0)
    test_frames={i:render(maps,dplc,art,i,cell=128)[0] for i in (1,9,0x49,0x81)}
    for body_frame,tail_frame in (() if gait_only else ((1,0),(0,9),(0,0x49),(1,0x81))):
        for flip in range(4):
            core.byte(body+0x22,body_frame)
            core.byte(tail+0x22,tail_frame)
            for actor in (body,tail):core.byte(actor+4,4|flip)
            core.run(6)
            actual=pixels(core)
            expected={}
            for frame in (tail_frame,body_frame):
                if not frame:continue
                for i,color in enumerate(test_frames[frame]):
                    if not color:continue
                    dx,dy=i%128-64,i//128-64
                    if flip&1:dx=-dx-1
                    if flip&2:dy=-dy-1
                    expected[x+dx,y+dy]=rgb565[color]
            assert expected
            for (px,py),color in expected.items():
                assert actual[py][px]==color,(body_frame,tail_frame,flip,px,py,hex(actual[py][px]),hex(color),hex(core.byte(0xfe2c)),hex(core.byte(body+0x26)),hex(core.word(body+0xa)),hex(core.word(tail+0xa)))

    core.byte(tail+0x22,0)
    core.byte(body+0x20,0)
    core.word(body+0xa,0x85c0)
    for frame in (0x10,0x33):
        source=render(maps,dplc,art,frame,cell=128)[0]
        core.byte(body+0x22,frame)
        for angle in (1,0x20,0x40,0x80,0xc0,0xff):
            core.byte(body+0x26,angle)
            sin=round(math.sin(angle*math.tau/256)*256)
            cos=round(math.cos(angle*math.tau/256)*256)
            for flip in (0,1):
                core.byte(body+0x2a,flip)
                core.byte(body+4,4|flip)
                core.run(6)
                actual=pixels(core)
                for dy in range(-36,36):
                    for dx in range(-36,36):
                        u=cos*dx+sin*dy
                        if flip:u=-u-256
                        sx=64+(u>>8)
                        sy=64+((-sin*dx+cos*dy)>>8)
                        index=source[sy*128+sx]
                        if index:
                            assert actual[y+dy][x+dx]==rgb565[index],(frame,angle,flip,dx,dy)


def scenario(region):
    emulator.test_rom=lambda:Path(os.environ.get('ENGINE_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    # This two-player rendering fixture must explicitly select Sonic and Tails;
    # the normal title-screen default is now Sonic alone.
    core.run(720);__import__("test_32x_sonic").wait_mapped_title(core);core.word(0xff84,1);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480); __import__("test_level_entry").enter_stage(core,0)
    w,h,sheet,colors=read(ROOT/'artunc/Players/Sonic32X.png')
    frames=[bytes(4096) for _ in range(94)]
    for cell,i in enumerate(i for i in range(94) if i not in REMOVED):
        frames[i]=b''.join(sheet[(cell//16*64+y)*w+cell%16*64:(cell//16*64+y)*w+cell%16*64+64] for y in range(64))
    anchors=[32]*94
    for frame in (*range(6,12),*range(30,34)):
        feet=max((i//64 for i,color in enumerate(frames[frame]) if color),default=32)
        anchors[frame]=max(32,feet-19)
    # PicoDrive's packed-pixel conversion uses RGB555 -> RGB565 with green bit 0 set.
    palette=[((r*31//255)<<11)|(((g*31//255)*2+1)<<5)|(b*31//255) for r,g,b in colors]
    display=address('DisplaySprite')
    motion_reports=[verify_motion_sync(core,display,palette[1:],frames[8],anchors[8])]
    verify_tails_pixels(core,display)
    for slot in (16,17):
        core.word(0xd000+slot*0x4a,0);core.word(0xd002+slot*0x4a,0)
    core.word(0xd000,display>>16);core.word(0xd002,display)
    core.run(6) # Let any already-running native object call finish before forcing frames.
    core.word(0xd010,core.word(0xf700)+160);core.word(0xd014,core.word(0xf704)+96)
    core.word(0xd00a,0x8780);core.byte(0xd004,4)
    core.byte(0xd020,0);core.byte(0xd02a,0)
    core.run(12);core.byte(0xf744,1) # Freeze scrolling for the controlled raster fixtures.
    counts=dict(frames=0,rotations=0,mirrors=0,checked_pixels=0)
    def verify(frame,angle=0,flip=0,spin=False):
        core.byte(0xd022,frame-88 if spin else frame)
        core.byte(0xd02d,int(spin));core.byte(0xd026,angle);core.byte(0xd02a,flip)
        core.run(6)
        actual=pixels(core)
        ox=core.word(0xf58a)-128;oy=core.word(0xf58c)-128
        sin=round(math.sin(angle*math.tau/256)*256);cos=round(math.cos(angle*math.tau/256)*256)
        seen=0
        for dy in range(-36,36):
            for dx in range(-36,36):
                u=cos*dx+sin*dy
                if flip:u=-u-256
                v=-sin*dx+cos*dy
                sx=(u>>8)+32;sy=(v>>8)+anchors[frame]
                index=frames[frame][sy*64+sx] if 0<=sx<64 and 0<=sy<64 else 0
                x,y=ox+dx,oy+dy
                if index and 0<=x<320 and 0<=y<224:
                    assert actual[y][x]==palette[index],(region,frame,angle,flip,x,y,hex(actual[y][x]),hex(palette[index]))
                    seen+=1
        assert seen>0,(frame,angle,ox,oy)
        counts['checked_pixels']+=seen
    for frame in range(1,94):
        if frame in REMOVED:continue
        verify(frame,spin=frame>=88);counts['frames']+=1
    for angle in range(0,256,8):
        verify(8,angle);counts['rotations']+=1
        verify(8,angle,1);counts['mirrors']+=1
    core.save_frame(f'32x-sonic-{region}-rotated.png')
    (OUT/f'sonic-{region}-rotation.png').write_bytes((emulator.OUT/f'32x-sonic-{region}-rotated.png').read_bytes())
    # A blank frame must clear both banks rather than leaving the old rotated image.
    core.byte(0xd022,0);core.byte(0xd02d,0);core.run(6)
    blank=pixels(core)
    verify(8,32)
    core.byte(0xd022,0);core.run(6)
    restored=pixels(core)
    ox=core.word(0xf58a)-128;oy=core.word(0xf58c)-128
    differences=[(x,y) for y in range(max(0,oy-36),min(224,oy+36)) for x in range(max(0,ox-36),min(320,ox+36)) if restored[y][x]!=blank[y][x]]
    assert not differences,('Sprite trails remain after hiding Sonic',differences[:12])
    counts['restoration']=True
    # Native SAT must contain no sprite pieces in Sonic's reserved tile range.
    # Use the actual named buffer, independent of project RAM layout.
    variables=(ROOT/'Variables.asm').read_text()
    m=re.search(r'v_spritetablebuffer:\s*equ\s*\$FFFF([0-9A-Fa-f]{4})',variables)
    assert m
    base=int(m[1],16)
    for i in range(80):
        y=core.word(base+i*8)
        if not y:break
        tile=core.word(base+i*8+4)&2047
        assert not 0x780<=tile<0x797,'Sonic still has native sprite pieces'
        if not core.byte(base+i*8+3):break
    counts['native_sonic_removed']=True
    for x,y in ((0,96),(319,96),(160,0),(160,223),(0,0),(319,223)):
        core.word(0xd010,core.word(0xf700)+x);core.word(0xd014,core.word(0xf704)+y)
        verify(8,32)
    counts['screen_edge_clipping']=True
    # Compare scenery overlap against an actual native-only background capture.
    terrain_fixtures={}
    for zone,name in enumerate(('TTZ','GHZ','BBZ','SSZ1-MD Full','AA1-MD Full')):
        stage=('ttz','ghz1','bbz1','ssz1-md','aa1-md')[zone]
        art=bytearray(65536)
        sources={'TTZ':(('TTZ FG.bin',0),('TTZ BG.bin',0x25e0)),
                 'GHZ':(('8x8 - GHZ1.bin',0),('8x8 - GHZ2.bin',0x39a0)),
                 'BBZ':(('BBZ Terrain.bin',0),),
                 'SSZ1-MD Full':(('SSZ1-MD Terrain.bin',0),),
                 'AA1-MD Full':(('AA1-MD Terrain.bin',0),)}[name]
        for filename,offset in sources:
            decoded=nemesis((ROOT/'artnem'/filename).read_bytes())
            art[offset:offset+len(decoded)]=decoded
        blocks=(ROOT/f'map16/{name}.bin').read_bytes()
        if zone==1:blocks=enigma(blocks)
        terrain_fixtures[zone]=(plane((ROOT/f'levels/{stage}.bin').read_bytes()),
                                (ROOT/f'map128/{name}.bin').read_bytes(),blocks,art)
    def hidden(zone,wx,wy):
        rows,chunks,blocks,art=terrain_fixtures[zone]
        if not (0<=wy//128<len(rows) and 0<=wx//128<len(rows[0])):return False
        chunk=rows[wy//128][wx//128]
        word=struct.unpack_from('>H',chunks,chunk*128+((wy//16)&7)*16+((wx//16)&7)*2)[0]
        x,y=wx&15,wy&15
        if word&0x400:x=15-x
        if word&0x800:y=15-y
        tile=struct.unpack_from('>H',blocks,(word&1023)*8+(y//8*2+x//8)*2)[0]
        if not tile&0x8000:return False
        x,y=x&7,y&7
        if tile&0x800:x=7-x
        if tile&0x1000:y=7-y
        return bool(art[(tile&2047)*32+y*4+x//2]>>(0 if x&1 else 4)&15)
    for zone in (0,1,2,3,4):
        if zone:
            __import__('test_level_entry').enter_stage(core,zone<<8)
            motion_reports.append(verify_motion_sync(core,display,palette[1:],frames[8],anchors[8]))
            for slot in (16,17):core.word(0xd000+slot*0x4a,0);core.word(0xd002+slot*0x4a,0)
            core.word(0xd000,display>>16);core.word(0xd002,display);core.run(6)
            core.byte(0xf744,1)
        if zone>=2:
            core.word(0xd010,core.word(0xf700)+160);core.word(0xd014,core.word(0xf704)+96)
            core.word(0xd00a,0x8780)
            for angle in range(0,256,8):
                verify(8,angle);verify(8,angle,1)
            for frame in range(6,12):verify(frame,248)
            verify_tails_pixels(core,display,gait_only=True)
            for slot in (16,17):core.word(0xd000+slot*0x4a,0);core.word(0xd002+slot*0x4a,0)
            counts['bbz_rotated_pose_cache_pixels']=True
        cx,cy=core.word(0xf700),core.word(0xf704)
        candidates=[(sum(hidden(zone,cx+x+dx,cy+y+dy) for dx,dy in ((0,0),(8,0),(-8,0),(0,8),(0,-8))),x,y)
                    for y in range(48,192,8) for x in range(48,272,8)]
        score,x,y=max(candidates);assert score>0,'No foreground occlusion fixture found'
        core.word(0xd010,cx+x);core.word(0xd014,cy+y)
        core.byte(0xd02d,0);core.byte(0xd020,0);core.byte(0xd026,0);core.byte(0xd02a,0)
        core.word(0xd00a,0x780);core.byte(0xd022,0);core.run(6)
        # Native scenery can animate while Sonic is absent. Compare both
        # branches at the same animation phase, rather than treating an older
        # background capture as immutable foreground artwork.
        import ctypes as C
        state_size=core.dll.retro_serialize_size()
        state=C.create_string_buffer(state_size)
        core.dll.retro_serialize.argtypes=[C.c_void_p,C.c_size_t]
        core.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t]
        assert core.dll.retro_serialize(state,state_size)
        before_update=core.word(0xfe04)
        core.run(6);baseline=pixels(core)
        blank_updates=(core.word(0xfe04)-before_update)&65535
        assert core.dll.retro_unserialize(state,state_size)
        core.byte(0xd022,8);core.run(6);actual=pixels(core)
        assert (core.word(0xfe04)-before_update)&65535==blank_updates,'Occlusion branches advanced different native updates'
        ox,oy=core.word(0xf58a)-128,core.word(0xf58c)-128
        covered=visible=0
        for sy in range(64):
            for sx in range(64):
                index=frames[8][sy*64+sx];px,py=ox+sx-32,oy+sy-32
                if not index or not(0<=px<320 and 0<=py<224):continue
                if zone<2 and hidden(zone,cx+px,cy+py):
                    assert actual[py][px]==baseline[py][px],('Scenery did not occlude Sonic',zone,px,py,hex(actual[py][px]),hex(baseline[py][px]),hex(palette[index]),cx,cy,ox,oy)
                    covered+=1
                else:
                    assert actual[py][px]==palette[index],('Visible Sonic pixel missing',zone,px,py)
                    visible+=1
        assert visible>0 and (zone>=2 or covered>0),(zone,covered,visible)
        core.word(0xd00a,0x8780);verify(8)
    counts['native_foreground_occlusion_ttz_ghz']=True
    counts['chaotix_players_over_native_terrain']=True
    counts['sonic_tails_sync_all_five_zones']=True
    counts['tails_body_and_tail_pixels']=True
    counts['tails_gait_rotation']=True
    # Let the real damage-flashing routine decide whether Sonic is submitted.
    core.word(0xd034,64)
    flash=address('Sonic_Display');core.word(0xd000,flash>>16);core.word(0xd002,flash)
    core.run(6);states=set()
    for _ in range(40):core.run(1);states.add(bool(core.word(0xf586)&2))
    assert states=={False,True},'Damage flashing stopped working'
    counts['damage_flashing']=True
    # Real gameplay reload: debug placement must use its native selected-object art.
    # Opt this fixture into debug; normal level entry now leaves it disabled.
    core.byte(0xffe2,1)
    __import__('test_level_entry').enter_stage(core,0)
    core.buttons.add(0);core.run(1);core.buttons.clear();core.run(8)
    assert core.word(0xfe08) and not core.word(0xf586)&6,'Debug left a duplicate 32X player'
    counts['debug_native_preview']=True
    core.word(0xff84,2);__import__('test_level_entry').enter_stage(core,core.word(0xfe10))
    assert core.byte(0xd02c) and not core.word(0xf586)&2,'Tails-only mode drew Sonic'
    assert core.word(0xf586)&4, 'Tails-only mode did not submit a 32X player'
    counts['tails_only']=True
    assert core.word(0xf584)>0
    counts['motion_sync_source_support']=motion_reports
    return counts


def main():
    if len(sys.argv)>1:
        try:
            print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        except BaseException:
            traceback.print_exc();sys.stderr.flush();os._exit(1)
    report={}
    for region in ('auto','pal'):
        result=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        assert result.returncode==0,result.stdout+result.stderr
        report[region]=json.loads(next(line[7:] for line in result.stdout.splitlines() if line.startswith('REPORT ')))
        print(region,report[region],flush=True)
    (OUT/'test-sonic-report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':main()

