"""Build shared 32X ring, monitor and spike graphics from the supplied sheets."""
import json, math, struct
from build_title_art import png_pixels


def build_objects(root, out, extra_slots=(), shared_palette=None):
    sheets={name:png_pixels(root/f'artunc/Objects32X/{name}.png',alpha=True)
            for name in ('Rings','Monitors','Spikes','Shield','Explosions','Checkpoint','Signpost Spin','Signpost Characters','Spindash Dust','Recoverable Ring')}
    colors={}
    # SSZ retains original RGB555 colors in 0-95. Common artwork keeps the
    # same immutable palette in every stage, above that resident bank's range.
    slots=(*range(96,100),*extra_slots)
    assert len(slots)==len(set(slots)) and all(n>=96 for n in slots)
    fixed={int(k):v for k,v in json.loads((root/'artunc/Objects32X/Common Palette Slots.json').read_text()).items()}
    free_slots=iter(n for n in slots if n not in set(fixed.values()))
    def index(pixel):
        r,g,b,a=pixel
        assert a in (0,255)
        if not a:return 0
        color=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
        if color not in colors:
            if color in fixed:colors[color]=fixed[color]
            elif color in (shared_palette or {}):colors[color]=shared_palette[color]
            else:colors[color]=next(free_slots)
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
    from signpost_art import encode_common as encode_stream,build_signpost
    packed_start=None
    rle_limit=2304
    def rle_primitive(image):
        nonlocal packed_start
        data.extend(bytes((-len(data))%4));offset=len(data)
        if packed_start is None:packed_start=offset
        n=len(primitives);h=len(image);w=len(image[0]);assert w*h<=rle_limit;data.extend(encode_stream(bytes(p for row in image for p in row)))
        primitives.append((offset,w,h));common_overrides[n]=f'ObjectPixels+{offset}+2';return n
    recoverable=[]
    for frame,(x,w) in enumerate(((0,24),(24,24),(48,24),(72,24),(96,12),(108,12))):
        if frame==3:
            # Supplied fourth view is exactly the second view mirrored.
            px,py,prim,flags=models[47][0]
            models[49]=[(-px-primitives[prim][1],py,prim,flags^1)]
            recoverable.append(49)
            continue
        image=crop('Recoverable Ring',x,0,w,24)
        points=[(u,v) for v,row in enumerate(image)for u,p in enumerate(row)if p]
        left=min(u for u,v in points)&~1;right=(max(u for u,v in points)+2)&~1
        top=min(v for u,v in points);bottom=max(v for u,v in points)+1
        model=46+frame if frame<4 else 77+frame-4
        models[model]=[(left-w//2,top-12,rle_primitive([row[left:right]for row in image[top:bottom]]),0)]
        recoverable.append(model)
    shield_start=len(data)
    for frame in range(6):models[136+frame]=[(-24,-24,rle_primitive(crop('Shield',frame*48,0,48,48)),0)]
    shield_end=len(data)
    rle_limit=1920 # largest non-shield image; CommonRLEPixels owns this bound
    spike=crop('Spikes',0,0,8,32)
    up=rle_primitive(spike);side=rle_primitive([list(row) for row in zip(*spike)][::-1])
    for frame,positions in enumerate(((-20,-4,12),(-20,-4,12),(-4,),(-28,-4,20),(-64,-40,-16,8,32,56),(-4,))):
        models[70+frame]=[(x,-16,up,0) if frame not in (1,5) else (-16,x,side,0) for x in positions]
    strip=crop('Spikes',0,0,32,32)
    pair=[row[:16] for row in strip]
    pair_up=rle_primitive(pair)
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
    models[82]=[(-12,-12,rle_primitive(diagonal),0)]
    # Exact Sonic 1 giant-ring frames. Narrow strips share the existing
    # bounded common-RLE decoder, avoiding a larger resident decode buffer.
    source=json.loads((root/'artunc/Objects32X/Giant Ring/Source.json').read_text())
    pal=struct.unpack('>16H',(root/'artunc/Objects32X/Giant Ring/Palette.bin').read_bytes())
    # Use the existing shared ring palette rather than reserving new colors.
    ring_indices=set(data[:1280])-{0};by_index={i:c for c,i in colors.items()}
    def distance(a,b):return sum((((a>>shift)&31)-((b>>shift)&31))**2 for shift in(0,5,10))
    used={v for record in source['frames']for v in bytes.fromhex(record['pixels'])}
    giant_colors={0:0}
    for i in used-{0}:
        value=0x8000|sum((((pal[i]>>shift)&14)*31+7)//14<<dest for shift,dest in((0,0),(4,5),(8,10)))
        giant_colors[i]=min(ring_indices,key=lambda n:(distance(value,by_index[n]),n))
    giant_primitives=[]
    for record in source['primitives']:
        raw=bytes.fromhex(record['pixels']);w=record['width']
        giant_primitives.append(rle_primitive([[giant_colors[v]for v in raw[y*w:(y+1)*w]]for y in range(record['height'])]))
    for frame,parts in enumerate(source['models']):
        models[18+frame]=[(x,y,giant_primitives[n],flags)for x,y,n,flags in parts]
    explosion_cells=((0,16),(16,24),(40,32),(88,32),(120,48),(168,48),(216,48),(264,48))
    for frame,(x,w) in enumerate(explosion_cells):
        image=crop('Explosions',x,0,w,40)
        points=[(u,v) for v,row in enumerate(image) for u,p in enumerate(row) if p]
        left=min(u for u,v in points)&~1;right=(max(u for u,v in points)+2)&~1
        top=min(v for u,v in points);bottom=max(v for u,v in points)+1
        models[142+frame]=[(-((right-left)//2),-((bottom-top)//2),rle_primitive([row[left:right] for row in image[top:bottom]]),0)]
    pole=crop('Checkpoint',0,0,16,48);blue=crop('Checkpoint',16,0,16,16)
    fullblue=rle_primitive(blue+pole)
    checkpoint={'blue_full':fullblue,'pole':len(primitives)}
    rle_primitive(pole)
    checkpoint.update({name:rle_primitive(crop('Checkpoint',16,y,16,16)) for name,y in (('yellow',16),('red',32))})
    models[13]=[(-8,-44,checkpoint['blue_full'],0)]
    models[14]=[(-8,-28,checkpoint['pole'],0)]
    models[15]=[(-8,-8,checkpoint['red'],0)]
    models[16]=[(-8,-28,checkpoint['pole'],0),(-8,-44,checkpoint['red'],0)]
    models[17]=[(-8,-8,checkpoint['yellow'],0)]
    # Supplied seven-frame dust. Transparent canvas margins are omitted only
    # from storage; source coordinates and the original foot anchor are kept.
    dust_models=[64,65,66,67,68,69,76]
    for frame,model in enumerate(dust_models):
        models[model]=[(-32,-5,rle_primitive(crop('Spindash Dust',frame*48,24,34,24)),0)]
    before_sign_slots=set(colors.values())
    sign_overrides,sign_palette,sign_report=build_signpost(root,out,sheets,index,rle_primitive,primitives,models,colors,free_slots)
    sign_report['dry_only_palette_slots']=sorted((set(colors.values())-before_sign_slots)-set(range(160,240))-set(range(116,124))-set(range(240,256))|set(sign_palette))
    common_overrides.update(sign_overrides)
    packed_end=len(data)
    alpha_patterns=[];alpha_frames=[]
    for frame in range(6):
        alpha=tuple(tuple(p[3]!=0 for p in row[frame*48:frame*48+48]) for row in sheets['Shield'][2])
        if alpha not in alpha_patterns:alpha_patterns.append(alpha)
        alpha_frames.append(alpha_patterns.index(alpha))
    alpha_runs=[];runs_valid=True
    for alpha in alpha_patterns:
        bounds=[]
        for row in alpha:
            opaque=[x for x,p in enumerate(row) if p]
            left,right=(opaque[0],opaque[-1]+1) if opaque else (0,0)
            runs_valid &= all(bool(row[x]) == (left<=x<right and (x-left)%2==0) for x in range(48))
            bounds.extend((left,right))
        alpha_runs.append(bytes(bounds))
    alpha_text='ShieldAlphaFrames: dc.l '+','.join(f'ShieldAlpha{n}' for n in alpha_frames)+'\n'
    for n,alpha in enumerate(alpha_patterns):
        alpha_text+=f'ShieldAlpha{n}:\n'
        for row in alpha:
            words=[0]+[sum((1<<(15-x)) for x in range(16) if row[left+x]) for left in (0,16,32)]+[0]
            alpha_text+='        dc.w '+','.join(map(str,words))+'\n'
        if runs_valid:
            alpha_text+=f'ShieldRunAlpha{n}:\n'
            for y in range(48):alpha_text+='        dc.b '+','.join(map(str,alpha_runs[n][y*2:y*2+2]))+'\n'
    alpha_text+='ShieldShiftPowers: dc.w '+','.join(str(1<<n) for n in range(16))+'\n        cnop 0,4\n'
    (out/'shield-alpha.asm').write_text(alpha_text)
    assert len(shield_indices)<=16
    shield_palette={value:key for key,value in shield_indices.items()}
    (out/'shield-pairs.bin').write_bytes(struct.pack('>256H',*(shield_palette.get(n>>4,0)<<8|shield_palette.get(n&15,0) for n in range(256))))
    from build_32x_bbz import build_bbz
    overrides,bank_tables,bbz_report=build_bbz(out,primitives,models,{slot:rgb for rgb,slot in colors.items()})
    overrides.update(common_overrides)
    # Super star descriptors are patched only while the resident Super bank owns
    # its actor allocation. Art and multipart headers live in that bank.
    super_star_primitives=list(range(len(primitives),len(primitives)+3))
    primitives.extend([(0,n,n) for n in (8,16,24)])
    count=max(models)+1
    (out/'object-ids.asm').write_text(f'ShieldRunRowsValid: equ {int(runs_valid)}\n'+'Object_GiantRingBase: equ 18\nObject_SignpostBase: equ 22\nObject_SignpostPortrait: equ 26\nObject_CheckpointBase: equ 13\nObject_CheckpointYellow: equ 17\nObject_BBZBase: equ 83\nObject_ShieldBase: equ 136\nObject_ExplosionBase: equ 142\nObject_TallDoor: equ 178\nObject_ModelCount: equ '+str(count)+'\n')
    text=f'ShieldRLEStart: equ ObjectPixels+{shield_start}\nShieldRLEEnd: equ ObjectPixels+{shield_end}\nCommonRLEStart: equ ObjectPixels+{packed_start}\nCommonRLEEnd: equ ObjectPixels+{packed_end}\nObjectPrimitives:\n'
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
        primitives=primitives,super_star_primitives=super_star_primitives,models=models,common_rle_range=[packed_start,packed_end],checkpoint_primitives=checkpoint,empty_model_aliases=empty_models,model_header_bytes_saved=(len(empty_models)-1)*12,icon_positions=icon_positions,recoverable_ring_models=recoverable,dust_models=dust_models,signpost=sign_report,giant_ring_palette={str(i):by_index[n]for i,n in giant_colors.items()if i},bbz=bbz_report),indent=2)+'\n')
    print(f'32X common objects: {len(data)} pixel bytes, {len(colors)} colors')
    return {**{slot:color for color,slot in colors.items()},**sign_palette}
