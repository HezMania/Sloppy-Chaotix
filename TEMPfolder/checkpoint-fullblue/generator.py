"""Build shared 32X ring, monitor and spike graphics from the supplied sheets."""
import json, math, struct
from build_title_art import png_pixels


def build_objects(root, out, extra_slots=()):
    sheets={name:png_pixels(root/f'artunc/Objects32X/{name}.png',alpha=True)
            for name in ('Rings','Monitors','Spikes','Shield','Explosions','Checkpoint')}
    colors={}
    # SSZ retains original RGB555 colors in 0-95. Common artwork keeps the
    # same immutable palette in every stage, above that resident bank's range.
    slots=(*range(96,100),*extra_slots)
    assert len(slots)==len(set(slots)) and all(n>=96 for n in slots)
    def index(pixel):
        r,g,b,a=pixel
        assert a in (0,255)
        if not a:return 0
        color=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
        if color not in colors:
            assert len(colors)<len(slots), 'Common object palette exceeds available 32X colors'
            colors[color]=slots[len(colors)]
        return colors[color]
    primitives=[];data=bytearray();common_overrides={};shield_indices={0:0}
    def crop(name,x,y,w,h):
        sw,sh,im=sheets[name];assert 0<=x<x+w<=sw and 0<=y<y+h<=sh
        return [[index(p) for p in row[x:x+w]] for row in im[y:y+h]]
    def primitive(image,packed=False):
        data.extend(bytes((-len(data))%4))
        n=len(primitives);h=len(image);w=len(image[0]);offset=len(data)
        if packed:
            for row in image:
                for pixel in row:
                    if pixel not in shield_indices:shield_indices[pixel]=len(shield_indices)
                data.extend(shield_indices[row[x]]<<4|shield_indices[row[x+1]] for x in range(0,w,2))
            common_overrides[n]=f'ObjectPixels+{offset}+2'
        else:data.extend(p for row in image for p in row)
        primitives.append((offset,w,h));return n
    def transpose(image):return [list(row) for row in zip(*image[::-1])]
    models={0:[]}
    # Eight turning poses use all five supplied views; the return arc mirrors.
    poses=[(48,16),(32,16),(16,16),(8,8),(0,8)]
    ring=[primitive(crop('Rings',x,0,w,16)) for x,w in poses]
    for i,(view,flip) in enumerate(((0,0),(1,0),(2,0),(3,0),(4,0),(3,1),(2,1),(1,1))):
        models[1+i]=[(-primitives[ring[view]][1]//2,-8,ring[view],flip)]
    sparks=[primitive(crop('Rings',x,0,8,16)) for x in (64,72)]
    for i in range(4):models[9+i]=[(-4,-8,sparks[i&1],(i>>1)*3)]
    body=primitive(crop('Monitors',0,0,32,32));broken=primitive(crop('Monitors',32,16,32,16))
    static=[primitive(crop('Monitors',x,32,16,16)) for x in (0,16,32)]
    icon_positions={1:(0,96),2:(48,48),3:(0,48),4:(16,48),5:(32,48),6:(48,32),
                    7:(48,80),8:(0,80),10:(16,64),11:(16,80),12:(32,64),13:(0,64)}
    icons={n:primitive(crop('Monitors',x,y,16,16)) for n,(x,y) in icon_positions.items()}
    # Native animation IDs, including the four adapted Chaotix monitors.
    native_icons={3:1,4:2,5:3,6:4,7:5,8:6,9:7,10:8,12:10,13:11,14:12,15:13}
    for frame in range(16):
        if frame==11:models[30+frame]=[(-16,-1,broken,0)]
        else:
            screen=static[frame] if frame<3 else icons[native_icons[frame]]
            models[30+frame]=[(-16,-17,body,0),(-8,-11,screen,0)]
    for kind in range(14):models[50+kind]=[(-8,-11,icons.get(kind,static[0]),0)]
    spike=crop('Spikes',0,0,8,32)
    up=primitive(spike);side=primitive([list(row) for row in zip(*spike)][::-1])
    for frame,positions in enumerate(((-20,-4,12),(-20,-4,12),(-4,),(-28,-4,20),(-64,-40,-16,8,32,56),(-4,))):
        models[70+frame]=[(x,-16,up,0) if frame not in (1,5) else (-16,x,side,0) for x in positions]
    strip=crop('Spikes',0,0,32,32)
    pair=[row[:16] for row in strip]
    pair_up=primitive(pair)
    models[80]=[(-16,-16,pair_up,0),(0,-16,pair_up,0)]
    models[81]=[(-16,-16,pair_up,2),(0,-16,pair_up,2)]
    # Diagonal TTZ traps retain their existing 32-pixel footprint.
    diagonal=[]
    for y in range(32):
        row=[]
        for x in range(32):
            u=round((x-15.5+y-15.5)*math.sqrt(.5)+15.5)
            v=round((y-15.5-(x-15.5))*math.sqrt(.5)+15.5)
            row.append(strip[v][u] if 0<=u<32 and 0<=v<32 else 0)
        diagonal.append(row)
    models[82]=[(-12,-12,primitive(diagonal),0)]
    for frame in range(6):models[136+frame]=[(-24,-24,primitive(crop('Shield',frame*48,0,48,48),packed=True),0)]
    from build_32x_ssz import encode_stream
    packed_start=None
    def rle_primitive(image):
        nonlocal packed_start
        data.extend(bytes((-len(data))%4));offset=len(data)
        if packed_start is None:packed_start=offset
        n=len(primitives);h=len(image);w=len(image[0]);data.extend(encode_stream(bytes(p for row in image for p in row)))
        primitives.append((offset,w,h));common_overrides[n]=f'ObjectPixels+{offset}+2';return n
    explosion_cells=((0,16),(16,24),(40,32),(88,32),(120,48),(168,48),(216,48),(264,48))
    for frame,(x,w) in enumerate(explosion_cells):
        image=crop('Explosions',x,0,w,40)
        points=[(u,v) for v,row in enumerate(image) for u,p in enumerate(row) if p]
        left=min(u for u,v in points)&~1;right=(max(u for u,v in points)+2)&~1
        top=min(v for u,v in points);bottom=max(v for u,v in points)+1
        models[142+frame]=[(-((right-left)//2),-((bottom-top)//2),(rle_primitive if frame>=6 else primitive)([row[left:right] for row in image[top:bottom]]),0)]
    packed_end=len(data)
    pole=crop('Checkpoint',0,0,16,48);blue=crop('Checkpoint',16,0,16,16)
    fullblue=primitive(blue+pole)
    checkpoint={'blue_full':fullblue,'pole':len(primitives)}
    primitives.append((primitives[fullblue][0]+256,16,48))
    checkpoint.update({name:primitive(crop('Checkpoint',16,y,16,16)) for name,y in (('yellow',16),('red',32))})
    models[13]=[(-8,-44,checkpoint['blue_full'],0)]
    models[14]=[(-8,-28,checkpoint['pole'],0)]
    models[15]=[(-8,-8,checkpoint['red'],0)]
    models[16]=[(-8,-28,checkpoint['pole'],0),(-8,-44,checkpoint['red'],0)]
    models[17]=[(-8,-8,checkpoint['yellow'],0)]
    alpha_patterns=[];alpha_frames=[]
    for frame in range(6):
        alpha=tuple(tuple(p[3]!=0 for p in row[frame*48:frame*48+48]) for row in sheets['Shield'][2])
        if alpha not in alpha_patterns:alpha_patterns.append(alpha)
        alpha_frames.append(alpha_patterns.index(alpha))
    alpha_text='ShieldAlphaFrames: dc.l '+','.join(f'ShieldAlpha{n}' for n in alpha_frames)+'\n'
    for n,alpha in enumerate(alpha_patterns):
        alpha_text+=f'ShieldAlpha{n}:\n'
        for row in alpha:
            words=[0]+[sum((1<<(15-x)) for x in range(16) if row[left+x]) for left in (0,16,32)]+[0]
            alpha_text+='        dc.w '+','.join(map(str,words))+'\n'
    alpha_text+='ShieldShiftPowers: dc.w '+','.join(str(1<<n) for n in range(16))+'\n        cnop 0,4\n'
    (out/'shield-alpha.asm').write_text(alpha_text)
    assert len(shield_indices)<=16
    shield_palette={value:key for key,value in shield_indices.items()}
    (out/'shield-pairs.bin').write_bytes(struct.pack('>256H',*(shield_palette.get(n>>4,0)<<8|shield_palette.get(n&15,0) for n in range(256))))
    from build_32x_bbz import build_bbz
    overrides,bank_tables,bbz_report=build_bbz(out,primitives,models)
    overrides.update(common_overrides)
    count=max(models)+1
    (out/'object-ids.asm').write_text('Object_CheckpointBase: equ 13\nObject_CheckpointYellow: equ 17\nObject_BBZBase: equ 83\nObject_ShieldBase: equ 136\nObject_ExplosionBase: equ 142\nObject_TallDoor: equ 178\nObject_ModelCount: equ '+str(count)+'\n')
    text=f'CommonRLEStart: equ ObjectPixels+{packed_start}\nCommonRLEEnd: equ ObjectPixels+{packed_end}\nObjectPrimitives:\n'
    for n,(offset,w,h) in enumerate(primitives):text+=f'        dc.l {overrides.get(n,"ObjectPixels+"+str(offset))}\n        dc.w {w},{h}\n'
    text+='ObjectModels:\n'
    for n in range(count):text+=f'        dc.l ObjectModel{n}\n'
    empty_models=[n for n in range(count) if not models.get(n,[]) and n!=178]
    for n in range(count):
        if n in empty_models:
            if n!=empty_models[0]:continue
            text+=''.join(f'ObjectModel{k}:\n' for k in empty_models[:-1])
            text+=f'ObjectModel{empty_models[-1]}: dc.w 0,0,0,0,0,0\n'
            continue
        parts=models.get(n,[])
        if parts:
            x=min(p[0] for p in parts);y=min(p[1] for p in parts)
            w=max(p[0]+primitives[p[2]][1] for p in parts)-x
            h=max(p[1]+primitives[p[2]][2] for p in parts)-y
        else:x=y=w=h=0
        if n==178:x,y,w,h=0,-128,128,128
        text+=f'ObjectModel{n}: dc.w {len(parts)},{x},{y},{w},{h},0\n'
        for part in parts:text+='        dc.w '+','.join(map(str,part))+'\n'
    (out/'object-frames.asm').write_text(text+'        cnop 0,4\n'+bank_tables+'        cnop 0,4\n')
    (out/'object-pixels.bin').write_bytes(data)
    (out/'object-frame-report.json').write_text(json.dumps(dict(colors=len(colors),palette_slots=sorted(colors.values()),pixel_bytes=len(data),
        primitives=primitives,models=models,common_rle_range=[packed_start,packed_end],checkpoint_primitives=checkpoint,empty_model_aliases=empty_models,model_header_bytes_saved=(len(empty_models)-1)*12,icon_positions=icon_positions,bbz=bbz_report),indent=2)+'\n')
    print(f'32X common objects: {len(data)} pixel bytes, {len(colors)} colors')
    return {slot:color for color,slot in colors.items()}
