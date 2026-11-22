"""Build native BBZ object art from the original extracted Chaotix sprites."""
from pathlib import Path
from functools import lru_cache
import json,struct
from export_sonic_sprites import png
ROOT=Path(__file__).resolve().parents[1]

def original_frames(zone=False):
    source=json.loads((ROOT/'artunc/BBZ Chaotix/sprites.json').read_text())
    palette=source['palette'];banks=source['banks'];compounds=source['compounds']
    def compose(pieces):
        result={}
        for bank,index,dx,dy,flags in pieces:
            frame=banks[str(bank)][index];pixels=bytes.fromhex(frame['pixels'])
            for y in range(frame['height']):
                for x in range(frame['width']):
                    color=pixels[y*frame['width']+x]
                    if color:
                        sx,sy=frame['x']+x,frame['y']+y
                        if flags&1:sx=-1-sx
                        if flags&2:sy=-1-sy
                        if flags&4:color|=128
                        result[dx+sx,dy+sy]=color
        return result
    def components(pieces):
        return [(compose([[bank,index,0,0,flags]]),dx,dy) for bank,index,dx,dy,flags in pieces]
    frames=[];names={}
    def add(name,pixels):
        names[name]=len(frames);frames.append([(pixels,0,0)] if isinstance(pixels,dict) else pixels)
    gate=compose(compounds['gate'])
    for n,scale in enumerate((0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)):
        # The source scaler uses inverse scale. Sample destination rows back
        # into the original graphic to preserve the top-anchored opening.
        result={}
        for y in range(0,73*256//scale+1):
            for x in range(-16,17):
                color=gate.get((x,y*scale//256),0)
                if color:result[x,y]=color
        add(f'Gate{n}',result)
    platform=compose([(37,20,0,0,0)]);add('Platform',platform)
    # Keep the old frame ID as an alias. Breakup uses actual pieces of the
    # source sprite, not the previous alternating-column approximation.
    add('PlatformFade',platform)
    add('Wall',compose(compounds['wall']));add('WallFade',compose(compounds['wall_fade']))
    for i in range(4):add(f'Ball{i}',compose([(27,i,0,0,0)]))
    for face in range(4):
        for leaf in range(3):
            add(f'Fly{face*3+leaf}',components(compounds[f'fly{leaf}']+[[20,face,0,0,0]]))
    for i in range(25):add(f'Punch{i}',components(compounds[f'punch{i}']))
    if zone:
        add('PressureSwitch',compose([(36,23,0,0,0)]))
        add('PressureSwitchPressed',compose([(36,24,0,0,0)]))
        for title,key in [('Door','door'),('RingGate','ring_gate')]:
            image=compose(compounds[key])
            top=min(y for x,y in image);bottom=max(y for x,y in image)
            for n,scale in enumerate((0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)):
                result={(x,y):image[x,top+(y-top)*scale//256]
                        for y in range(top,top+(bottom-top)*256//scale+1)
                        for x in range(-32,33) if (x,top+(y-top)*scale//256) in image}
                add(f'{title}{n}',result)
        for title,key in [('Marker0','marker0'),('Marker1','marker1'),('Lift','lift'),('Pincer','pincer')]:
            add(title,components(compounds[key]))
        for n in range(6):add(f'Bee{n}',components(compounds[f'bee{n}']))
        add('TallDoorSource',compose([(37,0,0,0,0)]))
        add('FloorButton0',compose([(36,21,0,0,2)]))
        add('FloorButton1',compose([(36,22,0,0,2)]))
        for n in range(6):add(f'Bumper{n}',components(compounds[f'bumper{n}']))
        for n in range(5):add(f'Spider{n}',components(compounds[f'spider{n}']))
        gate=compose([(37,17,0,0,0)])
        shell=components(compounds['lift']+[[37,14,0,-74,0],[37,14,0,-74,1]])
        for n,scale in enumerate(source['lift_scales']):
            height=64*256//scale
            pixels={(x,y):gate[x,y*scale//256] for y in range(-height,0)
                    for x in range(-46,0) if (x,y*scale//256) in gate}
            flipped={(-1-x,y):v for (x,y),v in pixels.items()}
            add(f'LiftPose{n}',shell+[(pixels,0,-7),(flipped,0,-7)])
        add('LiftGateSource',gate)
        for n in range(12):add(f'Control{n}',components(compounds[f'control{n}']))
        for row in range(2):
            for column in range(8):
                left,top=-64+column*16,-18+row*18
                add(f'PlatformPiece{row*8+column}',
                    {(x-left-8,y-top-9):v for (x,y),v in platform.items()
                     if left<=x<left+16 and top<=y<top+18})
        return source,frames,names
    # Original monitor icons, added to the existing S1 monitor body/effects.
    for name,index in [('Combine',7),('Swap',11),('Partner',14),('Grow',15)]:
        add(name,compose([(18,index,0,0,0)]))
    return source,frames,names


def build():
    source,frames,names=original_frames()
    palette=source['palette']
    wall_masks=bytearray()
    for title in ('Wall','WallFade'):
        pixels=frames[names[title]][0][0]
        for y in range(-32,32):
            for left in range(-64,64,16):
                row=sum((1<<(15-x)) for x in range(16) if pixels.get((left+x,y),0))
                wall_masks.extend(struct.pack('>H',row))
    (ROOT/'32x/generated/bbz-wall-masks.bin').write_bytes(wall_masks)
    md=[tuple(((word>>shift)&7)*255//7 for shift in (1,5,9)) for (word,) in struct.iter_unpack('>H',(ROOT/'palette/Botanic Base Day.bin').read_bytes())]
    @lru_cache(None)
    def nearest(color,bank):
        rgb=palette[color]
        return min(range(1,16),key=lambda n:sum((a-b)**2 for a,b in zip(rgb,md[bank*16+n])))
    @lru_cache(None)
    def error(color,bank):
        return sum((a-b)**2 for a,b in zip(palette[color],md[bank*16+nearest(color,bank)]))
    # Fixed terrain/common-object VRAM remains intact. The hybrid target's
    # unused native player/HUD slots provide the remaining static object tiles.
    caches=[(0x400,32),(0x420,68),(0x464,48),(0x494,48)]
    static_pool=list(range(0x4c4,0x518,4))+list(range(0x5c0,0x5f0,4))+list(range(0x6c0,0x700,4))
    art={};groups={};maps=[];dynamic=bytearray();dma=[];cache_ids=[];bounds=[]
    frame_names=list(names)
    for number,components_in_frame in enumerate(frames):
        name=frame_names[number]
        cache=0 if name.startswith('Gate') else 1 if name.startswith('Platform') else 2 if name.startswith('Fly') else 3 if name.startswith('Punch') else -1
        cache_ids.append(cache&255);local={};frame_art=bytearray();pieces=[];all_points=[]
        for pixels,dx,dy in reversed(components_in_frame):
            if not pixels:continue
            all_points.extend((x+dx,y+dy) for x,y in pixels)
            left=min(x for x,y in pixels);top=min(y for x,y in pixels)
            right=left+((max(x for x,y in pixels)-left+16)//16)*16;bottom=top+((max(y for x,y in pixels)-top+16)//16)*16
            for y in range(top,bottom,16):
                for x in range(left,right,16):
                    colors=[pixels.get((x+px,y+py),0) for py in range(16) for px in range(16)]
                    if not any(colors):continue
                    bank=min(range(4),key=lambda b:sum(error(c,b) for c in colors if c))
                    indexed=[nearest(c,bank) if c else 0 for c in colors]
                    raw=bytes((indexed[(ty+py)*16+tx+px]<<4)|indexed[(ty+py)*16+tx+px+1]
                              for tx in (0,8) for ty in (0,8) for py in range(8) for px in range(0,8,2))
                    if cache>=0:
                        if raw not in local:local[raw]=len(frame_art)//32;frame_art.extend(raw)
                        tile=caches[cache][0]+local[raw]
                    else:
                        if raw not in groups:
                            assert len(groups)<len(static_pool), ('Static BBZ object VRAM exhausted',name,len(groups)*4)
                            groups[raw]=static_pool[len(groups)];art[groups[raw]]=raw
                        tile=groups[raw]
                    pieces.append(struct.pack('>bBHb',y+dy,5,0x8000|bank<<13|tile,x+dx))
        maps.append(bytes([len(pieces)])+b''.join(pieces))
        if all_points:bounds.append((min(x for x,y in all_points),min(y for x,y in all_points),max(x for x,y in all_points)+1,max(y for x,y in all_points)+1))
        else:bounds.append((0,0,0,0))
        if cache>=0:
            assert len(frame_art)<=caches[cache][1]*32,(name,len(frame_art),caches[cache])
            dma.append((len(dynamic),len(frame_art),caches[cache][0]*32));dynamic.extend(frame_art)
        else:dma.append((0,0,0))
    segments=[]
    for start,end in ((0x4c4,0x518),(0x5c0,0x5f0),(0x6c0,0x700)):
        segment=bytearray((end-start)*32)
        for tile,raw in art.items():
            if start<=tile<end:segment[(tile-start)*32:(tile-start)*32+128]=raw
        segments.append((start*32,segment))
    # SonLVL previews share the same absolute tile IDs as the running game.
    preview=bytearray(65536)
    from build_32x_sonic import nemesis
    monitors=nemesis((ROOT/'artnem/Monitors.bin').read_bytes())
    preview[0xd000:0xd000+len(monitors)]=monitors
    for destination,segment in segments:preview[destination:destination+len(segment)]=segment
    for frame in ('Gate0','Platform','Fly0','Punch0'):
        offset,length,destination=dma[names[frame]]
        preview[destination:destination+length]=dynamic[offset:offset+length]
    (ROOT/'artunc/BBZ Editor.bin').write_bytes(preview)
    offsets=[];cursor=2*len(maps)
    for frame in maps:offsets.append(cursor);cursor+=len(frame)
    mappings=struct.pack('>'+str(len(offsets))+'H',*offsets)+b''.join(maps)
    constants='; Generated by tools/build_bbz_objects.py\n'+''.join(f'BBZ_Frame_{name}: equ {number}\n' for name,number in names.items())
    editor='Map_BBZObjects:\n'+''.join(f'        dc.w frame{i}-Map_BBZObjects\n' for i in range(len(maps)))
    for i,frame in enumerate(maps):
        editor+=f'frame{i}: dc.b {frame[0]}\n'+''.join('        dc.b '+','.join(f'${v:02X}' for v in frame[n:n+5])+'\n' for n in range(1,len(frame),5))
    monitor='; Original Chaotix icons on the existing Sonic 1 monitor body.\n'
    for title,name in [('Combine','Combine'),('Partner','Partner'),('Grow','Grow'),('Swap','Swap')]:
        frame=maps[names[name]]
        monitor+=f'BBZMon{title}: dc.b {frame[0]+1}\n'
        for n in range(frame[0]):
            y,size,tile,x=struct.unpack_from('>bBHb',frame,1+n*5)
            piece=struct.pack('>bBHb',y-3,size,(tile-0x680)&65535,x)
            monitor+='        dc.b '+','.join(f'${v:02X}' for v in piece)+'\n'
        monitor+='        dc.b $EF,$0F,0,0,$F0\n'
    (ROOT/'_maps/BBZ Monitor Icons.asm').write_text(monitor+'        even\n')
    editor_mon='Map_BBZEditorMonitors:\n'+''.join(f'        dc.w mon{i}-Map_BBZEditorMonitors\n' for i in range(4))
    for i,title in enumerate(('Combine','Partner','Grow','Swap')):
        frame=maps[names[title]]
        editor_mon+=f'mon{i}: dc.b {frame[0]+1}\n'
        for n in range(frame[0]):
            y,size,tile,x=struct.unpack_from('>bBHb',frame,1+n*5)
            piece=struct.pack('>bBHb',y-3,size,tile,x)
            editor_mon+='        dc.b '+','.join(f'${v:02X}' for v in piece)+'\n'
        editor_mon+='        dc.b $EF,$0F,$06,$80,$F0\n'
    (ROOT/'_maps/BBZ Editor Monitors.asm').write_text(editor_mon+'        even\n')

    report=dict(frames=names,static_tiles=len(art)*4,static_budget=len(static_pool)*4,
                dynamic_bytes=len(dynamic),max_pieces=max(frame[0] for frame in maps),
                cache_sizes=[size for base,size in caches])
    constants+='BBZ_FrameCount: equ '+str(len(maps))+'\n'
    upload='BBZ_FrameCache: dc.b '+','.join(str(value) for value in cache_ids)+'\n        even\nBBZ_FrameBounds:\n'
    upload+=''.join('        dc.w '+','.join(map(str,box))+'\n' for box in bounds)
    upload+='BBZ_FrameDMA:\n'
    for offset,length,destination in dma:
        upload+=f'        dc.l BBZ_DynamicData+{offset}\n        dc.w {length},{destination}\n'
    
    print(f'BBZ objects: {len(maps)} frames, {len(art)*4} static tiles, {len(dynamic)} dynamic bytes')
    return segments,mappings,constants,editor,report,dynamic,upload

if __name__=='__main__':
    from import_botanic import nemesis_encode
    segments,mappings,constants,editor,report,dynamic,upload=build()
    for index,(destination,art) in enumerate(segments):
        (ROOT/f'artnem/BBZ Objects {index}.bin').write_bytes(nemesis_encode(art))
    (ROOT/'artunc/BBZ Object Dynamic.bin').write_bytes(dynamic)
    (ROOT/'artunc/BBZ Object Mappings.bin').write_bytes(mappings)
    (ROOT/'_inc/BBZ Art Frames.asm').write_text(constants)
    (ROOT/'_inc/BBZ Object DMA.asm').write_text(upload)
    (ROOT/'_maps/BBZ Objects.asm').write_text(editor+'        even\n')
    (ROOT/'artunc/BBZ Chaotix/native-art-report.json').write_text(json.dumps(report,indent=2)+'\n')
