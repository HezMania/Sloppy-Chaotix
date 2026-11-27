"""Source-derived staging, relocation and packing for the RV0 layout."""
import re,json,subprocess,struct,hashlib
from pathlib import Path
import build_32x_rv0_layout as fixed
ROOT=fixed.ROOT
# Native boss code lives in the fixed CPU window. The larger music bank
# needs another 1KiB of retired staging space for exact retail arena assets.
# The relocated-data allocator uses this same boundary below.
CB_HIGH_START=0x3B1780

def syms(text):
    result=fixed.listing_labels(text)
    for value,name in re.findall(r'^[0-9A-F]{8}\s+=([0-9A-F]+)\s+([A-Za-z_]\w*):?',text,re.M):result[name]=int(value,16)
    return result

def assemble(stem):
    rel=lambda p:str(p.relative_to(ROOT))
    r=subprocess.run([str(ROOT/'asm68k.exe'),'/k','/p','/o','ae-',f'{rel(stem.with_suffix(".asm"))},{rel(stem.with_suffix(".bin"))},,{rel(stem.with_suffix(".lst"))}'],cwd=ROOT,capture_output=True,text=True)
    log=r.stdout+r.stderr;stem.with_suffix('.log').write_text(log,encoding='utf-8')
    if r.returncode or not re.search(r'^0 error\(s\)',log,re.M):raise RuntimeError(log[-12000:])
    return stem.with_suffix('.bin').read_bytes(),stem.with_suffix('.lst').read_text(errors='replace')

def stage(discover=False):
    source=(ROOT/'sonic.asm').read_text();low=source[source.index('Art_Sonic:'):source.index('S3K_DriverImage:')]
    late=source[source.index('        if Hybrid32X\nMars_SH2Program:'):source.index("; end of 'ROM'")]
    # Native code/inline metadata is emitted once in the fixed window.
    for _,files in fixed.GROUPS:
        for name in files:late=re.sub(r'^\s*include\s+"'+re.escape(name)+r'"\s*$', '; moved to fixed code',late,flags=re.M|re.I)
    a=late.index('CB_NativeStart:');b=late.index('CB_PackedHighStart:',a)
    late=late[:a]+f' dcb.b ${CB_HIGH_START:X}-*,$FF\n'+late[b:]
    # Preserve existing large archive origins after extracting native groups.
    original_symbols=json.loads((ROOT/'32x/rv0-preserved-origins.json').read_text())
    for name,label in [('_inc/Island Archive.asm','Island_SharedArt'),('_inc/World Archive High.asm','World_RuntimeArt0'),('_inc/CTTZ Dictionary Archive.asm','CTTZ_SharedArt')]:
        needle='        include "'+name+'"'
        assert needle in late
        late=late.replace(needle,f' dcb.b ${original_symbols[label]:X}-*,$FF\n'+needle)
    # Reclaim old sound/code areas while preserving the transition-art island.
    lead=low+'\nRV0_LowAssetsEnd:\n dcb.b $88C00-*,$FF\n include "_inc/CTTZ Sound Padding.asm"\n dcb.b $9F0B8-*,$FF\nCB_PackedKnuxTailStart:\n include "_inc/CB Packed KnuxTail.asm"\n dcb.b $A0000-*,$FF\n'
    body=lead+late+'\nEndOfRom:\n'
    common='Hybrid32X: equ 1\nRevision: equ 1\nZoneCount: equ 9\nEnableSRAM: equ 0\nBackupSRAM: equ 1\nAddressSRAM: equ 3\n include "Constants.asm"\n include "Variables.asm"\n include "32x/generated/mm-bank-layout.asm"\n include "_inc/MM Oscillator Policy.asm"\n include "sound/s3k/generated/host-constants.asm"\n include "Macros.asm"\n'
    if discover:
        body=re.sub(r'^\s*include\s+"_inc/CB Packed (?:Low|High|MusicTail|MMTail|Mid|KnuxTail)\.asm"\s*$', '; omitted for RV0 origin discovery',body,flags=re.M|re.I)
    defined={n.lower()for n in fixed.labels(fixed.expand(common+body))}
    # Native labels are temporary staging externals. The final linker supplies
    # their actual mapped addresses; there is no old ROM/listing dependency.
    native_text=source[:source.index('Art_Sonic:')]+'\n'+''.join(' include "'+f+'"\n'for _,files in fixed.GROUPS for f in files)
    native_expanded=fixed.expand(native_text)
    native_names=fixed.labels(native_expanded)
    native_equates={m[1]:m[2]for m in re.finditer(r'^\s*([A-Za-z_]\w*):?\s+equ\s+([^\n;]+)',native_expanded,re.M|re.I)}
    aliases={n:0x880000 for n in native_names if n.lower()not in defined and n not in native_equates}
    if discover:
        for name in fixed.labels((ROOT/'_inc/Chaotix Boss Arena Data.asm').read_text())|{'CB_Bank_cttz','CB_Bank_final','CB_Bank_kai'}:
            if name.lower()not in defined:aliases[name]=0
    header=''.join(f'{n}: equ ${v:X}\n'for n,v in sorted(aliases.items()))
    header+=''.join(f'{n}: equ {e}\n'for n,e in native_equates.items()if n.lower()not in defined)
    stem=ROOT/('TEMPfolder/rv0-assets-discovery'if discover else'TEMPfolder/rv0-assets-stage');export_names=sorted(fixed.labels(fixed.expand(body)))
    export='\nRV0_AssetExportTable:\n'+''.join(f' ifd {n}\n dc.l {n}\n else\n dc.l $FFFFFFFF\n endc\n'for n in export_names)
    stem.with_suffix('.asm').write_text(common+header+' org 0\n'+body+export,encoding='utf-8')
    whole,listing=assemble(stem);symbols=syms(listing);labels=fixed.listing_labels(listing)
    for i,name in enumerate(export_names):
        value=struct.unpack_from('>I',whole,0x400000+i*4)[0]
        if value!=0xffffffff:symbols[name]=value
    declarations={m[1]:m[2]for m in re.finditer(r'^\s*([A-Za-z_]\w*):([^\n]*)',fixed.expand(body),re.M)}
    labels={n:symbols[n]for n,v in declarations.items()if n in symbols and not re.match(r'\s*equ\b',v,re.I)}
    source_equates={m[1]:m[2]for m in re.finditer(r'^\s*([A-Za-z_]\w*):?\s+equ\s+([^\n;]+)',fixed.expand(body),re.M|re.I)}
    (ROOT/'TEMPfolder/rv0-asset-equates.json').write_text(json.dumps(source_equates,indent=2),encoding='utf-8')
    assert len(whole)==0x400000+len(export_names)*4 and symbols['RV0_LowAssetsEnd']<0x80000
    return whole[:0x400000],listing,symbols,labels


def units(image,listing,labels):
    lowend=syms(listing)['RV0_LowAssetsEnd'];by={}
    for n,a in labels.items():
        if a<0x400000:by.setdefault(a,[]).append(n)
    positions=sorted(set(by)|{lowend,0x400000})
    records=[]
    for i,a in enumerate(positions[:-1]):
        end=positions[i+1];names=by.get(a,[])
        if not names or end<=a:continue
        # Only real emitted asset labels, excluding layout guard/end markers.
        if all(n.startswith(('RV0_','CB_Packed','Mars_SH2End'))or n=='EndOfRom'for n in names):continue
        records.append(dict(old=a,end=end,size=end-a,names=names,low=a<lowend))
    return records

def plan(image,listing,symbols,labels,codeend):
    records=units(image,listing,labels);lowend=symbols['RV0_LowAssetsEnd']
    mainhot=re.compile(r'^(AngleMap|CollArray|Col_|GHZ_Secondary|ObjPos_Index|Map_|SpinDynPLC|TailsDynPLC|DustDynPLC|Player_Palette|Level_Index)',re.I)
    special=re.compile(r'(?:FrameBounds|FrameCache|FrameDMA|Parallax|RingOffsets|SharedArtSets|TileDestinationSets|AnimationSets?|BBZ_AnimationLevel[1-5]$|AA_AnimationAtlasSets$|AtlasInfo|AtlasSource|PaletteRegionPointers|RasterFine|SceneryRecords|WaveSine|InitialAccumulators|LightDestinations|TransferPaletteProgram)',re.I)
    collision=re.compile(r'(?:^|_)(?:Primary|Secondary)(?:$|_)|^CB_(?:SSZ|CTTZ|Kai)_(?:ArenaPointers|Bounds|Start|Camera)',re.I)
    rawobjects=re.compile(r'_Objects[1-5]_[0-9]+$|_ObjectLists?$|_Headers?$',re.I)
    # Declaration text tells metadata tables apart from opaque source artwork.
    declarations={}
    for line in listing.splitlines():
        m=re.match(r'^([0-9A-F]{8})\s+(?:[0-9A-F]{4}\+?\s+)*([A-Za-z_]\w*):\s*(.*)',line)
        if m:declarations[m[2]]=m[3]
    hot=[];move=[]
    for r in records:
        r['hot']=any(mainhot.search(n)or special.search(n)or collision.search(n)for n in r['names'])
        if r['low']and r['size']<=2048 and any(re.match(r'dc\.[bwl]\b',declarations.get(n,''),re.I)for n in r['names']):r['hot']=True
        if r['names'][0]=='World_Secondary':
            r['size']=(ROOT/'collide/World Secondary.bin').stat().st_size
        if r['hot']:hot.append(r)
        elif r['low']or rawobjects.search(r['names'][0])or r['names'][0].startswith('ObjPos_'):move.append(r)
    # Follow metadata/program pointers, stopping at pixel/terrain/placement payloads.
    import bisect
    positions=[r['old']for r in records];edges={r['old']:set()for r in records}
    excluded=re.compile(r'PaletteProgram|PaletteSet|PaletteFrames|Pixels|_Bank_|_32XBank|(?:^|_)(?:Art|SharedArt|RuntimeArt|Tiles|Row|Chunks|Layout|Blocks|Objects)|SourceBlocks|SourceLayout|BlockRemap|ChunkRemap',re.I)
    incbin_at={int(m[1],16)for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\bincbin\b',listing,re.M|re.I)}
    binary_program=re.compile(r'Program|PaletteSet|PaletteRegion|PaletteThreshold|Waves|AnimationPose|Animation[0-9]|Anim[0-9]|Raster[0-9]|Scroll|Cycles|Light|ShipScript',re.I)
    for line in listing.splitlines():
        m=re.match(r'^([0-9A-F]{8})[ \t]+(?:[0-9A-F]{4}\+?[ \t]+)+.*?\bdc\.[wl][ \t]+(.+)',line,re.I)
        if not m:continue
        address=int(m[1],16);i=bisect.bisect_right(positions,address)-1
        if i<0 or address>=records[i]['end']:continue
        expression=re.sub(r'\$[0-9A-Fa-f]+','0',m[2].split(';')[0])
        for name in re.findall(r'\b[A-Za-z_]\w*\b',expression):
            if name not in symbols:continue
            at0=symbols[name];j=bisect.bisect_right(positions,at0)-1
            if j<0 or at0>=records[j]['end']:continue
            if excluded.search(name)or records[j]['size']>8192:continue
            if records[j]['old']in incbin_at and not binary_program.search(name):continue
            edges[records[i]['old']].add(records[j]['old'])
    hotset={r['old']for r in hot};changed=True
    while changed:
        new=hotset|set().union(*(edges[a]for a in hotset));changed=new!=hotset;hotset=new
    hot=[r for r in records if r['old']in hotset];move=[r for r in records if (r['low']or rawobjects.search(r['names'][0])or r['names'][0].startswith('ObjPos_'))and r['old']not in hotset]
    for r in hot:r['hot']=True
    at=(codeend+3)&~3;shared={};dedup_saved=0
    # Only opaque source bytes can alias. Symbol-bearing metadata is relinked.
    reloc_addresses=[]
    for line in listing.splitlines():
        m=re.match(r'^([0-9A-F]{8}).*?\bdc\.[wl]\s+(.+)',line,re.I)
        if m:
            expression=re.sub(r'\$[0-9A-Fa-f]+','0',m[2].split(';')[0])
            if re.search(r'[A-Za-z_]',expression):reloc_addresses.append(int(m[1],16))
    for r in sorted(hot,key=lambda x:x['old']):
        identity_sensitive=any(n.startswith('Map_')or '_Primary'in n or n.startswith('Col_')and not n.endswith('_Secondary')for n in r['names'])
        opaque=not any(r['old']<=p<r['end']for p in reloc_addresses)
        key=image[r['old']:r['end']] if opaque else None
        if not identity_sensitive and key is not None and key in shared:
            r['new']=shared[key];r['CPU']=0x880000+r['new'];r['deduplicated']=True;dedup_saved+=r['size'];continue
        r['new']=at;r['CPU']=0x880000+at;at=(at+r['size']+1)&~1
        if key is not None:shared.setdefault(key,r['new'])
    (ROOT/'TEMPfolder/rv0-hot-budget.json').write_text(json.dumps(dict(end=at,rows=hot),indent=2),encoding='utf-8')
    if at>0x57000:raise ValueError(('Fixed metadata exceeds diagnostic boundary',hex(at),[(r['names'][0],r['size'])for r in hot]))
    original=json.loads((ROOT/'32x/rv0-preserved-origins.json').read_text())
    holes=[(at,0x57000),(0x80000,0x88c00),(0x8f200,0x9f0b8),(0x1172aa,0x1181d6),(0x154700,0x15b100),(0x1bb58c,0x1bc486),(original['CTTZ_VariantOffsetImpl'],original['CTTZ_SharedArt']),(0x3a0000,CB_HIGH_START),(original['World_LaunchWaitImpl'],0x3d3b00),(0x3f8000,0x3f8000+((ROOT/'sound/s3k/generated/bossmusic.bin').stat().st_size+1&~1))]
    # Hot metadata reclaimed from otherwise preserved far regions becomes an extra hole.
    holes +=[(r['old'],r['end'])for r in hot+move if r['old']>=0x80000]
    # Archive repacking leaves explicit FF-filled tail padding. Those tails
    # are not owned by the preceding asset and can hold relocated low atoms.
    for match in re.finditer(r'^([0-9A-F]{8})[^\n]*?\bdcb\.b\s+\$([0-9A-F]+)-\*\s*,\s*\$FF\b',listing,re.M|re.I):
        start,end=(int(match[i],16)for i in (1,2))
        if 0x80000<=start<end<=0x400000:holes.append((start,end))
    holes=sorted((a,b)for a,b in holes if b>a);merged=[]
    for a,b in holes:
        if merged and a<=merged[-1][1]:merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
        else:merged.append((a,b))
    holes=[list(x)for x in merged]
    for r in move:r['prefix']=8 if r['names'][0].startswith('ObjPos_')or rawobjects.search(r['names'][0])else 0
    for r in sorted(move,key=lambda x:(-x['size']-x['prefix'],x['names'][0])):
        allocation=r['size']+r['prefix']
        choices=[]
        for i,(a,b)in enumerate(holes):
            pos=(a+3)&~3
            # Every moved low atom is within one MD DMA128KB page and one1MB bank.
            if pos//0x20000!=(pos+allocation-1)//0x20000:pos=(pos+0x1ffff)&~0x1ffff
            if pos+allocation<=b:choices.append((b-pos-allocation,i,pos))
        if not choices:raise ValueError(('No legal RV0 atom slot',r['names'],r['size'],sum(b-a for a,b in holes),holes))
        _,i,pos=min(choices);a,b=holes.pop(i)
        if pos>a:holes.append([a,pos])
        if pos+allocation<b:holes.append([pos+allocation,b])
        r['new']=pos+r['prefix'];r['CPU']=r['new']
    # A reclaimed interval must never extend into an asset retained in place.
    # In particular, the arena-art boundary can move when retail art grows.
    # Guard the complete allocation, including object-list prefix padding.
    relocated={r['old']for r in hot+move}
    # Record end markers can include intentional FF alignment/reservation gaps;
    # an incbin's protected extent is the actual file, not the next label.
    binaries={}
    for match in re.finditer(r'^([0-9A-F]{8})[^\n]*?\bincbin\s+"([^"]+)"',listing,re.M|re.I):
        source=ROOT/match[2].replace('\\','/')
        if source.exists():binaries[int(match[1],16)]=(source.stat().st_size,match[2])
    retained=[]
    padding=[int(m[1],16)for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\bdcb\.b\s+[^\n]*-\*\s*,\s*\$FF\b',listing,re.M|re.I)]
    for record in records:
        if record['old']in relocated or record['old']<0x80000:continue
        asset=dict(record)
        if asset['old']in binaries:
            size,name=binaries[asset['old']]
            if name=='sound/s3k/generated/bossmusic.bin':continue # moved to fixed sound bank
            asset['end']=min(asset['end'],asset['old']+size)
        gaps=[p for p in padding if asset['old']<=p<asset['end']]
        if gaps:asset['end']=min(gaps)
        if asset['end']>asset['old']:retained.append(asset)
    for allocation in hot+move:
        start=allocation['new']-allocation.get('prefix',0)
        end=allocation['new']+allocation['size']
        for asset in retained:
            if start<asset['end'] and asset['old']<end:
                raise ValueError(('RV0 allocation overlaps retained asset',allocation['names'],hex(start),hex(end),asset['names'],hex(asset['old']),hex(asset['end'])))
    return dict(records=records,hot=hot,moved=move,hot_end=at,hot_dedup_saved=dedup_saved,free_holes=holes,free_bytes=sum(b-a for a,b in holes),low_stage_bytes=lowend)


def eval_expr(expression,values,pc=0):
    expression=expression.strip().split(';')[0]
    expression=re.sub(r'\$([0-9A-Fa-f]+)',lambda m:str(int(m[1],16)),expression)
    expression=re.sub(r'(?<![\w)])\*(?![\w(])',str(pc),expression)
    def name(m):
        if m[0]in values:return str(values[m[0]])
        key=m[0].lower()
        for n,v in values.items():
            if n.lower()==key:return str(v)
        raise KeyError(key)
    expression=re.sub(r'\b[A-Za-z_]\w*\b',name,expression)
    if not re.fullmatch(r'[0-9+\-()<>|&~^/ %]+',expression):raise ValueError(expression)
    return int(eval(expression,{'__builtins__':{}},{}))

def linked_symbols(original,labels,plan,native=None):
    result=dict(original)
    if native:result.update(native)
    for r in plan['hot']+plan['moved']:
        for name,old in labels.items():
            if r['old']<=old<r['end']:result[name]=r['CPU']+old-r['old']
    # One-past asset markers belong to the preceding asset, not the next slot.
    for name,old in labels.items():
        base=name[:-4]if name.endswith('_End')else name[:-3]if name.endswith('End')else None
        if base and base in labels and base in result:
            result[name]=result[base]+old-labels[base]
    return result

def alias_expressions(listing):
    out={}
    for line in listing.splitlines():
        m=re.match(r'^[0-9A-F]{8}[^\n]*?\b([A-Za-z_]\w*):?[ \t]+equ[ \t]+(.+)',line,re.I)
        if m:out[m[1]]=m[2].split(';')[0]
    return out

def update_equates(values,expressions):
    for _ in range(16):
        changed=False
        for name,expression in expressions.items():
            try:value=eval_expr(expression,values)
            except (KeyError,ValueError,SyntaxError):continue
            if values.get(name)!=value:values[name]=value;changed=True
        if not changed:return

def relocate(image,listing,oldsymbols,newsymbols,plan):
    out=bytearray(image);changes=[]
    records=plan['hot']+plan['moved']
    def destination(address):
        for r in records:
            if r['old']<=address<r['end']:return r['new']+address-r['old']
        return address if address>=0x80000 else None
    seen=set()
    for line in listing.splitlines():
        m=re.match(r'^([0-9A-F]{8})[ \t]+(?:[0-9A-F]{4}\+?[ \t]+)+.*?\bdc\.([wl])[ \t]+(.+)',line,re.I)
        if not m:continue
        address=int(m[1],16);n=2 if m[2].lower()=='w'else 4
        if address>=0x400000:continue
        symbolic=re.sub(r'\$[0-9A-Fa-f]+','0',m[3].split(';')[0])
        if not re.search(r'[A-Za-z_]',symbolic):continue
        for i,expression in enumerate(m[3].split(';')[0].split(',')):
            at=address+i*n;newat=destination(at)
            if newat is None or (at,n)in seen:continue
            seen.add((at,n));expression=expression.strip()
            newpc=newat+0x880000 if any(r.get('hot')and r['old']<=at<r['end']for r in records)else newat
            try:old=eval_expr(expression,oldsymbols,at);new=eval_expr(expression,newsymbols,newpc)
            except (KeyError,ValueError,SyntaxError):continue
            mask=(1<<(n*8))-1
            if int.from_bytes(image[at:at+n],'big')!=old&mask:continue
            if old==new:continue
            if n==2 and not -32768<=new<=65535:raise ValueError(('16bit data relocation overflows',hex(at),expression,new))
            out[at:at+n]=(new&mask).to_bytes(n,'big');changes.append(dict(stage=at,final=newat,bytes=n,expression=expression))
    return bytes(out),changes
