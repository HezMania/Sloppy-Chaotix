"""Original Sonic 2 poses in the existing resident player-bank ABI."""
import json,re,struct,hashlib,subprocess
from pathlib import Path
from import_players import frame,table,word
from export_sonic_sprites import render
from build_32x_sonic import pack_sprite_pairs,nemesis
from build_32x_cttz import lz4_encode
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
SOURCE=ROOT.parent/'Sonic 2'

def build():
    result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/super-trim.asm,32x/generated/super-trim.bin,,32x/generated/super-trim.lst'],cwd=ROOT,capture_output=True)
    assert result.returncode==0,(result.stdout+result.stderr).decode(errors='replace')
    helper=(OUT/'super-trim.bin').read_bytes();assert len(helper)<=250 and len(helper)%4==0
    listing=(OUT/'sh2.lst').read_text()
    def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
    m=(SOURCE/'mappings/sprite/Sonic.bin').read_bytes()
    d=(SOURCE/'mappings/spriteDPLC/Sonic.bin').read_bytes()
    art=(SOURCE/"art/uncompressed/Sonic's art.bin").read_bytes()
    ids=sorted(set([0,*range(0x6d,0x7d),0xb5,0xb9,*range(0xbd,0xc8),
                   *range(0x3d,0x48),0x5b,0x50,0x51,0xb,0xc,*range(0xd2,0xd6),0x5a]))
    maps=table([frame(m,i)for i in range(word(d,0)//2)])
    cues=[]
    for i in range(word(d,0)//2):
        at=word(d,i*2);n=word(d,at)
        cues.append(bytes([n])+d[at+2:at+2+n*2])
    cues=table(cues);streams=bytearray();poses={};used=set();images={}
    for code,original in enumerate(ids):
        pixels,_,_=render(maps,cues,art,original,cell=128)
        points=[(i%128,i//128)for i,v in enumerate(pixels)if v]
        if not points:poses[original]=(code,len(streams),0,0,0,0);continue
        xs,ys=zip(*points);x=min(xs);y=min(ys);w=max(xs)+1-x;h=max(ys)+1-y
        raw=bytes(pixels[yy*128+xx]for yy in range(y,y+h)for xx in range(x,x+w));used.update(raw)
        images[original]=(w,h,raw)
        raw+=bytes(len(raw)&1)
        packed=bytes(raw[i]<<4|raw[i+1]for i in range(0,len(raw),2))
        poses[original]=(code,len(streams),x-64,y-64,w,h)
        streams.extend(pack_sprite_pairs(packed))
    streams.extend(bytes(-len(streams)%4))
    assert len(ids)<=94 and len(streams)<=len((OUT/'sonic-pixels.bin').read_bytes())
    data=bytearray(struct.pack('>I',len(streams))+lz4_encode(bytes(streams)));data.extend(bytes(-len(data)%4));defs={}
    def add(n,b):
        defs[n]=len(data);data.extend(b);data.extend(bytes(-len(data)%4));return defs[n]
    # Cache capacities are retained. Reassign dense IDs so each residue bucket
    # can hold the original pose without growing either player's cache.
    native=(OUT/'sh2.bin').read_bytes()
    def cache_offsets(name):
        a=lab(name)-0x6000000;return struct.unpack_from('>4H',native,a)
    offsets0=cache_offsets('SonicCacheOffsets');offsets1=cache_offsets('TailsCacheOffsets')
    total0=6760;total1=int(re.search(r'TailsCacheBytes: equ (\d+)',(OUT/'tails-frames.asm').read_text())[1])
    caps0=[b-a for a,b in zip(offsets0,(*offsets0[1:],total0))]
    caps1=[b-a for a,b in zip(offsets1,(*offsets1[1:],total1))]
    slots=[list(range(i,94,4))for i in range(4)];assigned={0:0};slots[0].remove(0)
    sizes=[4]*4;bucket=0
    for original in sorted(set(ids)-{0},key=lambda i:-poses[i][4]*poses[i][5]):
        while not slots[bucket]:bucket+=1
        _,off,x,y,w,h=poses[original]
        assigned[original]=slots[bucket].pop(0);sizes[bucket]=max(sizes[bucket],(w*h+11)&~3)
    capacities=sizes;offsets=[];total=0
    for size in sizes:offsets.append(total);total+=size
    assert total<=min(total0,total1),('Super cache bank',sizes,total,total0,total1)
    add('CacheOffsets',struct.pack('>4H',*offsets))
    add('TrimCode',helper)
    alpha=bytearray();alpha_offsets={}
    for original in (0x75,0x76,0x79,0x7a):
        w,h,raw=images[original];alpha_offsets[original]=len(alpha)
        for flip in(0,1):
            for y in range(h):
                ink=[x for x,v in enumerate(raw[y*w:(y+1)*w])if v]
                left,count=(min(ink),max(ink)-min(ink)+1)if ink else(0,w)
                right=w-left-count
                alpha.extend((right,(-right)&255,count)if flip else(left,left,count))
    assert total+len(alpha)<=min(total0,total1),('Resident alpha view budget',total,len(alpha))
    add('Alpha',struct.pack('>I',len(alpha))+lz4_encode(bytes(alpha)))
    for channel in (0,1):
        descriptors=bytearray((94 if not channel else 139)*16)
        for original in ids:
            _,off,x,y,w,h=poses[original]
            struct.pack_into('>IhhhhI',descriptors,assigned[original]*16,
                             lab('TailsPixels'if channel else'SonicPixels')+off,x,y,w,h,(lab('TailsCache'if channel else'SonicCache')+total+alpha_offsets[original])if original in alpha_offsets else 0)
        add('Frames'+str(channel),struct.pack('>I',len(descriptors))+lz4_encode(bytes(descriptors)))
    lookup=bytes(assigned.get(i,0)for i in range(256))
    gait_orig=[*range(0x75,0x7d),0xb5,0xb9,*range(0xbd,0xc1)]
    gait=bytes(assigned[i]for i in gait_orig);phase=bytearray([255]*256)
    for i,n in enumerate(gait):phase[n]=i
    nativepal=(SOURCE/'art/palettes/Super Sonic transformation.bin').read_bytes()
    def rgb(v):return 0x8000|sum((((v>>shift)&14)*31+7)//14<<out for shift,out in [(0,0),(4,5),(8,10)])
    colors=bytearray()
    for f in range(15):
        vals=[rgb(v)for v in struct.unpack_from('>4H',nativepal,f*8)]
        colors.extend(struct.pack('>8H',*(vals+[v-((v>>2)&0x1ce7)for v in vals])))
    # Party-specific dry mappings and private wet fur entries. All data is
    # transferred once into the existing actor allocation, never per frame.
    original=list(struct.unpack('>256H',native[lab('BGPalette')-0x6000000:lab('BGPalette')-0x6000000+512]))
    pairs=native[lab('SpritePairTables')-0x6000000:lab('SpritePairTables')-0x6000000+1024]
    clone=json.loads((OUT/'clone-palettes.json').read_text())['profiles']
    mm=json.loads((OUT/'mm-render-source.json').read_text());bank=(OUT/'mm-object-bank.bin').read_bytes()
    ca=(OUT/'combi-bank.asm').read_text();cb=(OUT/'combi-bank.bin').read_bytes()
    def comb(n,size):
        off=int(re.search('Combi_'+n+r': equ CombiBankData\+(\d+)',ca)[1]);return cb[off:off+size]
    from build_32x_water import plans
    from signpost_art import encode_common
    starart=nemesis((SOURCE/'art/nemesis/Super Sonic stars.bin').read_bytes())
    starraw=[]
    for size,start in ((8,0),(16,1),(24,5)):
        starraw.append(bytes((starart[((x//8)*(size//8)+y//8+start)*32+(y%8)*4+x%8//2]>>(4 if x%2==0 else 0))&15 for y in range(size)for x in range(size)))
    starprims=json.loads((OUT/'object-frame-report.json').read_text())['super_star_primitives']
    assert len(streams)<=21792 and total+len(alpha)<=4936
    profiles=[];intern={}
    def unique(n,b):
        b=bytes(b)
        if b not in intern:intern[b]=add(n,b)
        return intern[b]
    def mapping(raw):return [raw[i*34]for i in range(16)]
    choices=[(0,c)for c in range(7)]+[(l,7)for l in range(1,7)]
    hud=set((OUT/'hud-labels.bin').read_bytes())|set((OUT/'hud-glyphs.bin').read_bytes())
    for leader,choice in choices:
        follower=1 if not choice else (0 if choice==7 else choice)
        channel=1 if 2 in (leader,follower) else (0 if leader in (0,1) else 1)
        # Tails remains on renderer channel1 even when it is the leader.
        if leader==1:channel=0
        cp=next((p for p in clone if p['leader']==leader and p['choice']==choice),None)
        if cp:
            pal=cp['palette_values'][:];maps=cp['pair_maps'];hudfixed=set(cp['hud_fixed_indices']);overrides={int(k):v for k,v in cp['wet_overrides'].items()}
        elif 2 in(leader,follower):
            pal=list(struct.unpack('>256H',comb('CloneKnucklesPalette',512)))
            maps=[mapping(pairs[:512]),mapping(comb('CloneKnucklesPairs',512))]
            # Primary Knuckles mappings are taken from the live bank builder.
            ka=(OUT/'knuckles-bank.asm').read_text();at=int(re.search(r'KnucklesBankList: equ \$([0-9A-F]+)',ka)[1],16)-0xa0000
            while True:
                dest,src,count=struct.unpack_from('>III',native,at);at+=12
                if not dest:break
                if dest==lab('SpritePairTables'):maps[0]=mapping(native[src-0x20a0000:src-0x20a0000+512])
            hudfixed=hud;overrides={}
        else:
            pal=original[:];maps=[mapping(pairs[:512]),mapping(pairs[512:])];hudfixed=hud;overrides={}
        maps=[list(m)for m in maps]
        # The other actor and HUD keep every slot they already own.
        protected=set(maps[channel^1])|hudfixed|set(json.loads((OUT/'object-frame-report.json').read_text())['palette_slots'])
        source_colors=[original[mapping(pairs[:512])[i]]for i in range(16)]
        for i in (14,15):
            if pal[maps[channel][i]]==source_colors[i]:continue
            match=next((j for j in range(1,256)if pal[j]==source_colors[i]),None)
            if match is None:raise AssertionError(('Super source color unavailable',leader,choice,i))
            maps[channel][i]=match
        fur=maps[channel][2:6]
        assert len(set(fur))==4 and not set(fur)&protected,('Shared dry Super fur',leader,choice,fur,sorted(set(fur)&protected))
        for slot,value in zip(fur,struct.unpack_from('>4H',colors,6*16)):pal[slot]=value
        actor=[set(m)-{0}for m in maps]
        other=follower if leader==0 else leader
        if other>=3:actor[channel^1]={maps[channel^1][i]for i in json.loads((OUT/"sonic-used-colors.json").read_text())if i}
        for attempt in range(65):
            try:
                wet=plans(bank,mm,base=pal,actor_indices=actor[0],tail_indices=actor[1],hud_fixed_indices=hudfixed,relocatable_indices=(set(range(1,64))|set(range(96,256)))-set.union(*actor),compact=True,tint_overrides=overrides,exclusive_wet_indices=fur,report_name='super-water-working.json');break
            except AssertionError as error:
                if not any(k in str(error)for k in('CLUT exceeds','CLUT exhausted')):raise
                # Reuse the authorized approximate submerged placeholder shades.
                candidates=[]
                for slot in actor[channel^1]:
                    if slot in overrides or slot in fur:continue
                    target=pal[slot]-((pal[slot]>>2)&0x1ce7)
                    for j in range(1,256):
                        alt=pal[j]-((pal[j]>>2)&0x1ce7)
                        if alt==target or (alt&0x8000)!=(target&0x8000):continue
                        if any(overrides.get(k,pal[k]-((pal[k]>>2)&0x1ce7))==alt and pal[k]!=pal[slot]for k in actor[channel^1]-{slot}):continue
                        distance=sum((((alt>>q)&31)-((target>>q)&31))**2 for q in(0,5,10));candidates.append((distance,slot,alt))
                if not candidates:raise
                _,slot,alt=min(candidates);overrides[slot]=alt
        else:raise AssertionError(('Super water allocation failed',leader,choice))
        plan_report=json.loads((OUT/'super-water-working.json').read_text())['plans']
        wateroff=unique('Water'+str(len(profiles)),struct.pack('>I',4096)+lz4_encode(bytes(wet)))
        pairoff=unique('Pairs'+str(len(profiles)),maps[channel])
        # Original three mirrored quadrants fit unused bytes of the existing
        # resident actor pixels. No additional SDRAM or cartridge reads per frame.
        actorbase=lab('TailsPixels'if channel else'SonicPixels')
        starstreams=[encode_common(bytes(maps[channel][n]if n else 0 for n in raw))for raw in starraw]
        assert all(len(b)<=n for b,n in zip(starstreams,(52,112,184)))
        starheaders=bytearray()
        for size,primitive in zip((8,16,24),starprims):
            starheaders.extend(struct.pack('>6h',4,-size,-size,size*2,size*2,0))
            for x,y,flags in ((-size,-size,0),(0,-size,1),(-size,0,2),(0,0,3)):
                starheaders.extend(struct.pack('>4h',x,y,primitive,flags))
        assert len(starheaders)==132
        startail=bytearray(1944)
        for off,block in ((0,starheaders+starstreams[0]),(1232,starstreams[1]),(1760,starstreams[2])):
            startail[off:off+len(block)]=block
        startailoff=unique('StarsTail'+str(len(profiles)),struct.pack('>I',len(startail))+lz4_encode(bytes(startail)))
        assert lab('ObjectModels')==lab('ObjectPrimitives')+(starprims[0]+3)*8
        globals_patch=bytearray(b''.join(struct.pack('>IHH',actorbase+off+2,size,size)for off,size in ((21924,8),(23024,16),(23552,24))))
        globals_patch.extend(native[lab('ObjectModels')-0x6000000:lab('ObjectModels')-0x6000000+320])
        for i,model in enumerate((28,29,79)):
            struct.pack_into('>I',globals_patch,24+model*4,actorbase+21792+i*44)
        assert len(globals_patch)==344
        starglobalsoff=unique('StarGlobals'+str(channel),struct.pack('>I',len(globals_patch))+lz4_encode(bytes(globals_patch)))
        metaoff=[]
        actorbase=lab('TailsPixels'if channel else'SonicPixels')
        for time in range(5):
            wetslots=[0]*4 if time==4 else [plan_report[time]['wet_map'][i]for i in fur]
            pointers=struct.pack('>5I',*([actorbase+22000]*4),0x80000000|actorbase+23200+264)
            meta=bytes(fur+wetslots)+colors+gait+bytes(2)+pointers
            assert len(meta)==284
            metaoff.append(unique('Meta'+str(len(profiles))+'_'+str(time),struct.pack('>I',len(meta))+lz4_encode(bytes(meta))))
        profiles.append(dict(leader=leader,choice=choice,channel=channel,fur=fur,wet=[p['wet_map']for p in plan_report],metas=metaoff,pairs=pairoff,water=wateroff,star_tail=startailoff,star_globals=starglobalsoff))
    asm='        cnop 0,4\n'
    asm+=' if SuperData>=$880000\nSuperPhysical: equ SuperData-$880000\n else\nSuperPhysical: equ SuperData\n endc\n'
    asm+=''.join(f'Super_{n}: equ SuperData+{off}\n'for n,off in defs.items()if n!='FrameMap')
    def byte_lines(name,b):return name+':\n'+''.join(' dc.b '+','.join(map(str,b[i:i+16]))+'\n'for i in range(0,len(b),16))+' even\n'
    asm+=byte_lines('Super_GaitPhase',phase[:94])
    asm+='SuperMeta0: equ $'+format(lab('SonicPixels')+23200,'X')+'\nSuperMeta1: equ $'+format(lab('TailsPixels')+23200,'X')+'\n'
    asm+=byte_lines('Super_FrameMap',lookup)
    for number,p in enumerate(profiles):
        channel=p['channel'];actorbase=lab('TailsPixels'if channel else'SonicPixels');p['lists']=[]
        for time in range(5):
            rows=[(actorbase,0,-3),(actorbase+21792,p['star_tail'],-3),(lab('TailsCacheOffsets'if channel else'SonicCacheOffsets'),defs['CacheOffsets'],2),(lab('TailsFrames'if channel else'SonicFrames'),defs['Frames'+str(channel)],-3),(lab('SpritePairTables')+channel*512,p['pairs'],-2),(actorbase+23200,p['metas'][time],-3)]
            if time!=4:
                rows.extend([(lab('TailsCache'),p['water'],-3),(actorbase+22000,lab('TailsCache')+time*1024,256),(lab('PlayerWaterPlans'),actorbase+23480,1)])
            rows.append((lab('TailsCache'if channel else'SonicCache')+total,defs['Alpha'],-3))
            rows.append((actorbase+23488,defs['TrimCode'],len(helper)//4))
            rows.append((lab('ObjectPrimitives')+starprims[0]*8,p['star_globals'],-3))
            start=len(data);p['lists'].append(start)
            for dest,src,count in rows:
                # Negative source values are relative to the row end in ROM.
                value=src if src>=0x6000000 else (src-(len(data)+12))&0xffffffff
                data.extend(struct.pack('>III',dest,value,count&0xffffffff))
            data.extend(bytes(12))
    asm+='SuperProfileTable:\n'
    for leader in range(7):
        for choice in range(8):
            profile=next((p for p in profiles if p['leader']==leader and p['choice']==choice),profiles[0])
            asm+=' dc.l '+','.join(f'SuperPhysical+{off}'for off in profile['lists'])+'\n'
    (OUT/'super-sonic.bin').write_bytes(data)
    (OUT/'super-sonic.asm').write_text(asm)
    report=dict(original_source=str(SOURCE),source_art_sha256=hashlib.sha256(art).hexdigest(),
                compressed_bytes=len(streams),total_bytes=len(data),frame_ids=assigned,
                poses={i:list(poses[i][2:])for i in ids},cache_capacities=capacities,
                star_source_sha256=hashlib.sha256(starart).hexdigest(),star_model_ids=[28,29,79],star_primitives=starprims,used_colors=sorted(used),additional_actor_SDRAM_bytes=0,alpha_bytes=len(alpha),profiles=profiles)
    (OUT/'super-sonic.json').write_text(json.dumps(report,indent=2)+'\n');print('Super Sonic',len(ids),'poses',len(streams),'packed bytes',len(data),'total')
if __name__=='__main__':build()

