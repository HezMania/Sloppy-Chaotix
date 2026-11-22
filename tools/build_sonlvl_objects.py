"""Editor-only previews and definitions; never writes runtime assets or ROMs."""
import configparser, collections, hashlib, json, math, re, struct
from pathlib import Path
from build_title_art import png_pixels
from build_bbz_objects import original_frames

ROOT=Path(__file__).resolve().parents[1]
EDITOR=ROOT/'SonLVL INI Files'
OUT=EDITOR/'Engine/Previews'
ALIASES={}
def ini(path):
    c=configparser.ConfigParser(interpolation=None,strict=False);c.read(path);return c
def rgb(r,g,b):return 0x8000|((r*31+127)//255)|((g*31+127)//255)<<5|((b*31+127)//255)<<10
def marker(w=16,h=16):
    return {(x-w//2,y-h//2):0xffff for y in range(h)for x in range(w)if x in(0,w-1)or y in(0,h-1)or (w==h and (x==y or x+y==w-1))}
def save(name,pixels):
    pixels={p:c for p,c in pixels.items()if c}
    if not pixels:pixels=marker()
    x=min(p[0]for p in pixels);y=min(p[1]for p in pixels)
    w=max(p[0]for p in pixels)-x+1;h=max(p[1]for p in pixels)-y+1
    assert w<=1024 and h<=1024,(name,w,h)
    path=OUT/(name+'.spr');path.parent.mkdir(parents=True,exist_ok=True)
    data=struct.pack('<hhHH',x,y,w,h)+struct.pack('<'+'H'*(w*h),*(pixels.get((x+a,y+b),0)for b in range(h)for a in range(w)))
    if not path.exists()or path.read_bytes()!=data:path.write_bytes(data)
    return 'Engine/Previews/'+name+'.spr'
def contract_model(contract,index):
    source=contract['source'];parts,scale=contract['models'][index];result={}
    def color(n):
        if 96<=n&127<128 and contract['palettes']:
            return 0x8000|contract['palettes'][min(1,len(contract['palettes'])-1)][(n&127)-96]
        return rgb(*source['palette'][n])
    for bank,frame,dx,dy,flags in parts:
        if frame==255:continue
        f=source['banks'][str(bank)][frame];data=bytes.fromhex(f['pixels']);w,h=f['width'],f['height']
        left=dx+(-f['x']-w if flags&1 else f['x']);top=dy+(-f['y']-h if flags&2 else f['y'])
        first=math.ceil(top*256/scale);last=math.ceil((top+h)*256/scale)
        for y in range(first,last):
            sy=min(h-1,max(0,y*scale//256-top));sy=h-1-sy if flags&2 else sy
            for x in range(w):
                v=data[sy*w+(w-1-x if flags&1 else x)]
                if v:result[left+x,y]=color(v|128 if flags&4 else v)
    return result
def body(asm,label):
    m=re.search(r'^'+re.escape(label)+r':',asm,re.M)
    if not m:return ''
    rest=asm[m.end():];end=re.search(r'^\w[^\n]*:',rest,re.M)
    return rest[:end.start()]if end else rest
def md_world(key,palette=0):
    source=json.loads((ROOT/'artunc/World Scenery/native-decoration-source.json').read_text())
    m=next(v for v in source['maps']if v['source']=='unk_'+key)
    raw=(ROOT/'artunc/World Scenery/Native Decoration Pixels.bin').read_bytes()
    pal=struct.unpack('>64H',(ROOT/'palette/World Entrance Day.bin').read_bytes());result={}
    for p in m['pieces']:
        size=p['y']>>12;w=((size>>2)+1)*8;h=((size&3)+1)*8
        ox=p['x']&0x7fff;ox=ox-32768 if ox&0x4000 else ox
        oy=p['y']&4095;oy=oy-4096 if oy&2048 else oy
        for y in range(h):
            for x in range(w):
                sx=w-1-x if p['tile']&0x800 else x;sy=h-1-y if p['tile']&0x1000 else y
                at=(p['source_tile']-source['first_source_tile']+(sx//8)*(h//8)+sy//8)*32+(sy&7)*4+(sx&7)//2
                v=raw[at]>>(4 if not sx&1 else 0)&15
                if v:
                    c=pal[palette*16+v];result[ox+x,oy+y]=rgb((c&14)*255//14,((c>>4)&14)*255//14,((c>>8)&14)*255//14)
    return result
def write_defs(path,definitions):
    text=['; Generated editor-only previews. Regenerate with tools/build_sonlvl_objects.py.']
    for object_id,d in sorted(definitions.items()):
        text+=['','[%02X]'%object_id]
        for key,value in d.items():text.append(str(key)+'='+str(value))
    path.write_text('\n'.join(text)+'\n')
def definition(name,image,subtypes=None,**extra):
    d=dict(name=name,codefile='Engine/Objects.cs',codetype='SonicEngine.SonLVL.RenderedObject',image=image,rememberstate='true')
    if subtypes:
        for n,(path,title)in sorted(subtypes.items()):d['preview%02X'%n]=path;d['label%02X'%n]=title
        d['defaultsubtype']='%02X'%min(subtypes)
    d.update(extra)
    # SonLVL compiles object definitions in parallel. A distinct type/cache
    # filename per definition prevents concurrent writers sharing one PDB.
    alias='Editor_'+re.sub(r'[^A-Za-z0-9]+','_',name).strip('_')
    parent=d['codetype'].rsplit('.',1)[-1]
    assert alias not in ALIASES or ALIASES[alias]==parent
    ALIASES[alias]=parent;d['codetype']='SonicEngine.SonLVL.'+alias
    return d
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    sheets={n:png_pixels(ROOT/f'artunc/Objects32X/{n}.png',alpha=True)[2]for n in('Rings','Monitors','Spikes','Checkpoint','Signpost Spin')}
    def crop(n,x,y,w,h,ox,oy):return {(ox+a,oy+b):rgb(*sheets[n][y+b][x+a][:3])for b in range(h)for a in range(w)if sheets[n][y+b][x+a][3]}
    ring=save('common/ring',crop('Rings',48,0,16,16,-8,-8))
    common=ini(EDITOR/'obj.ini');base={}
    for section in common.sections():
        if re.fullmatch('[0-9A-Fa-f]{2}',section):base[int(section,16)]=dict(common[section])
    # Canonical spring ID, with a Legacy Tower override in its own list.
    base.pop(2,None);base.pop(0x41,None)
    base[4]=dict(xmlfile='Common/Spring.xml')
    base[0x0d]=definition('Signpost (32X; face follows leader)',save('common/signpost',crop('Signpost Spin',0,0,48,56,-24,-24)))
    write_defs(EDITOR/'objTTZ.ini',{4:dict(xmlfile='TTZ/Springs.xml')})
    giant=json.loads((ROOT/'artunc/Objects32X/Giant Ring/Source.json').read_text())['frames'][0]
    giant_colors=json.loads((ROOT/'32x/generated/object-frame-report.json').read_text())['giant_ring_palette']
    base[0x7a]=definition('Giant bonus ring (+50 rings)',save('common/giant-ring',{(i%64-32,i//64-32):giant_colors[str(v)]for i,v in enumerate(bytes.fromhex(giant['pixels']))if v}),rememberstate='true')
    base[0x25]=definition('Ring',ring,codetype='SonicEngine.SonLVL.Ring',rememberstate='true')
    base[0x0e]=definition('Chaotix ring formation (patterns 0-15)',ring,codetype='SonicEngine.SonLVL.RingFormation',formationbank='0',rememberstate='true',defaultsubtype='F0')
    base[0x0f]=definition('Chaotix ring formation (patterns 16-31)',ring,codetype='SonicEngine.SonLVL.RingFormation',formationbank='16',rememberstate='true',defaultsubtype='F0')
    iconpos={1:(0,96),2:(48,48),3:(0,48),4:(16,48),5:(32,48),6:(48,32),7:(48,80),8:(0,80),10:(16,64),11:(16,80),12:(32,64),13:(0,64)}
    labels=['Static','Robotnik','Extra life','Speed shoes','Shield','Invincibility','Rings','Super','Goggles','Broken','Blue ring (recover full loss)','Swap players','Partner life','Growth']
    monitors={}
    for n,title in enumerate(labels):
        pixels=crop('Monitors',0,0,32,32,-16,-17)
        if n==9:pixels=crop('Monitors',32,16,32,16,-16,-1)
        else:
            x,y=iconpos.get(n,(0,32));pixels.update(crop('Monitors',x,y,16,16,-8,-11))
        monitors[n]=(save('common/monitor-%02X'%n,pixels),title)
    base[0x26]=definition('Monitor',monitors[0][0],monitors,rememberstate='true')
    pole=crop('Checkpoint',0,0,16,48,-8,-28)
    checkpoint=dict(pole);checkpoint.update(crop('Checkpoint',16,0,16,16,-8,-44))
    base[0x79]=definition('Checkpoint',save('common/checkpoint',checkpoint),rememberstate='false',defaultsubtype='01')
    # Spike subtypes encode shape in bits4..6 and motion in bits0..1.
    spikes={}
    positions=[(-20,-4,12),(-20,-4,12),(-4,),(-28,-4,20),(-64,-40,-16,8,32,56),(-4,)]
    spike=crop('Spikes',0,0,8,32,0,0)
    for shape,places in enumerate(positions):
        pixels={}
        for at in places:
            for (x,y),c in spike.items():pixels[(y-16,at+x)if shape in(1,5)else(at+x,y-16)]=c
        path=save('common/spikes-%d'%shape,pixels)
        for motion in range(4):spikes[shape*16+motion]=(path,('Horizontal'if shape in(1,5)else'Vertical')+' spikes; motion '+str(motion))
    base[0x36]=definition('Spikes',spikes[0][0],spikes,rememberstate='false')
    # Preserve player start previews, which use SonLVL's native DPLC support.
    header='[Sonic]\n'+'\n'.join(k+'='+v for k,v in common['Sonic'].items())+'\n'
    write_defs(EDITOR/'obj.ini',base);p=EDITOR/'obj.ini';p.write_text(header+p.read_text())
    write_defs(EDITOR/'obj.rev01.ini',{0x25:base[0x25]})
    contracts={}
    folders={'ssz':'SSZ','aa':'AA','mm':'MM','cttz':'CTTZ','island':'Island','world':'World Entrance'}
    for bank,folder in folders.items():contracts[bank]=json.loads((ROOT/f'artunc/{folder} Chaotix/Source.json').read_text())
    rendered={}
    def frame(bank,name):
        key=bank,name
        if key not in rendered:
            d=contracts[bank];index=name if isinstance(name,int)else d['names'][name];rendered[key]=save(bank+'/'+str(name),contract_model(d,index))
        return rendered[key]
    ptrs=re.findall(r'^ptr_\w+:\s*dc.l\s+(\w+)',(ROOT/'_inc/Object Pointers.asm').read_text(),re.M)
    source_bbz,bbz_frames,bbz_names=original_frames(zone=True)
    bbz_images={}
    for name,n in bbz_names.items():
        pixels={}
        for part,dx,dy in bbz_frames[n]:
            for (x,y),v in part.items():pixels[x+dx,y+dy]=rgb(*source_bbz['palette'][v])
        bbz_images[name]=save('bbz/'+name,pixels)
    bbz={}
    names={5:'Shrinking gate',6:'Collapsing platform',7:'Fading wall',8:'Spiked botanical ball',9:'Flower machine',10:'Boxing robot',0x12:'Wall switch',0x13:'Floor switch',0x14:'Linked shutter',0x16:'Pincer enemy',0x1b:'Ring gate',0x1d:'Tall linked door',0x1e:'Spider enemy',0x20:'Bumper',0x2a:'Transport lift',0x2c:'Stage controller',0x2d:'Route marker',0x2f:'Level exit',0x30:'Bee enemy',0x31:'Remote door'}
    select={5:'Gate0',6:'Platform',7:'Wall',8:'Ball0',9:'Fly0',10:'Punch0',0x12:'PressureSwitch',0x13:'FloorButton0',0x14:'Door0',0x16:'Pincer',0x1b:'RingGate0',0x1d:'TallDoorSource',0x1e:'Spider0',0x20:'Bumper0',0x2a:'Lift',0x2d:'Marker0',0x30:'Bee0',0x31:'Door0'}
    control=save('common/controller',marker())
    ghz=ini(EDITOR/'objGHZ.ini');ghzdefs={int(s,16):dict(ghz[s])for s in ghz.sections()}
    ghzdefs.pop(2,None);ghzdefs.pop(0x41,None)
    ghzdefs[4]=dict(xmlfile='Common/Spring.xml')
    ghzdefs[0x4b]=definition('Legacy bonus-ring placement (bonus stages disabled)',control,debug='true',rememberstate='false')
    ghzdefs[0x49]=definition('Waterfall sound emitter',control,debug='true',rememberstate='false')
    write_defs(EDITOR/'objGHZ.ini',ghzdefs)
    for n,title in names.items():bbz[n]=definition('Botanic Base '+title,bbz_images[select[n]]if n in select else control,debug='true'if n in(0x2c,0x2f)else'false')
    write_defs(EDITOR/'objChaotix.ini',{n:d for n,d in bbz.items()if n>=0x12})
    for bank,filename in [('bbz','objBBZ.ini'),('ssz','objSSZ.ini'),('aa','objAA.ini'),('mm','objMM.ini'),('cttz','objCTTZ.ini'),('island','objIsland.ini')]:
        old=ini(EDITOR/filename);defs={}
        for section in old.sections():
            n=int(section,16)
            if n==4:continue
            if bank=='bbz':defs[n]=bbz[n]if n in bbz else base[n];continue
            prefix=bank.upper()if bank!='island'else'ISL'
            if bank in('cttz','island'):
                routines=re.findall(r'dc.l\s+(\w+)',(ROOT/f'_inc/{prefix if bank=="cttz"else"Island"} Object Pointers.asm').read_text())
                routine=routines[n-0x60]
            else:routine=ptrs[n-1]
            source_id=routine.split('Obj')[-1]
            if bank=='island':source_id='%X'%int(source_id,16)
            key=prefix+'_Frame_'+source_id+'_0'
            if key not in contracts[bank]['names']:
                asm=(ROOT/f'_inc/{prefix if bank!="island"else"Island"} Objects.asm').read_text()
                candidates=re.findall(r'#('+prefix+r'_Frame_\w+)',body(asm,routine))
                key=next((v for v in candidates if v in contracts[bank]['names']),next(iter(contracts[bank]['names'])))
            variants={}
            if n==0x4b and bank=='ssz':
                seq=[0,0,1,1,2,3,0,4,5]
                variants={s:(frame(bank,'SSZ_Frame_178_'+str(v)),'Decoration / platform '+str(s))for s,v in enumerate(seq)}
            defs[n]=definition(old[section].get('name',routine),frame(bank,key),variants)
            if bank=='mm'and n in(0x6b,0x6d):
                text=(ROOT/'_inc/MM Object Data.asm').read_text();table='MM_Sizes220'if n==0x6b else'MM_Sizes254'
                values=[int(v,16)for v in re.findall(r'\$([0-9A-Fa-f]{4})',body(text,table))]
                choices={s:(save('mm/'+table+'-'+str(s),marker((v>>8)*2,(v&255)*2)),'Hull solid region '+str(s))for s,v in enumerate(values)}
                defs[n]=definition(old[section]['name'],choices[0][0],choices,debug='true')
        if bank in contracts:
            table=contracts[bank]['spring_table'];choices={int(n):(frame(bank,ids[0]),'Source spring $%02X'%int(n))for n,ids in table.items()}
            defs[4]=definition(folders[bank]+' spring',next(iter(choices.values()))[0],choices)
        else:defs[4]=dict(xmlfile='BBZ/Springs.xml')
        write_defs(EDITOR/filename,defs)
    # Original World programs select MD as well as 32X artwork by subtype.
    worldasm=(ROOT/'_inc/World Objects.asm').read_text();programs=re.search(r'World_Programs:\n(.*?)World_Hidden:',worldasm,re.S)[1]
    programs=re.findall(r'World_\w+',programs);world={}
    titles={int(v['subtype'],16):v['meaning']for v in json.loads((ROOT/'exports/World Entrance/object-audit.json').read_text())['programs']}
    for n,routine in enumerate(programs):
        subtype=n*4;b=body(worldasm,routine);art=control
        m=re.search(r'#(WORLD_Frame_\w+)',b)
        if m and m[1]in contracts['world']['names']:art=frame('world',m[1])
        md=re.search(r'#World_MD_([A-Fa-f0-9]+)',b)
        if md:
            pal=re.search(r'move.w\s+#\$([A-Fa-f0-9]+),d1',b);pal=(int(pal[1],16)>>13)&3 if pal else 0
            if routine=='World_Sun':pal=2
            art=save('world/md-'+md[1],md_world(md[1],pal))
        if routine.startswith('World_Attraction')and routine[-1].isdigit():art=frame('world','WORLD_Frame_Attraction'+routine[-1])
        world[subtype]=(art,titles.get(subtype,routine.replace('World_','').replace('_',' ')))
    panel32=save('world/panel32',marker(32,224));panel48=save('world/panel48',marker(48,224))
    write_defs(EDITOR/'objWorld.ini',{4:dict(xmlfile='BBZ/Springs.xml'),0x60:definition('World Entrance aperture panel',panel32,{0x20:(panel32,'32px aperture'),0x30:(panel48,'48px aperture')},debug='true'),0x61:definition('World Entrance original program',world[0][0],world)})
    # Keep the unused legacy Ring.cs independently valid, too.
    for name in('Rings.asm','Rings (JP1).asm'):
        text=(ROOT/'_maps'/name).read_text();text=text.split('        else\n',1)[1].rsplit('        endc',1)[0]
        (EDITOR/'Common'/name).write_text(text)
    path=EDITOR/'Common/Ring.cs';s=path.read_text().replace('../_maps/Rings (JP1).asm','Common/Rings (JP1).asm').replace('../_maps/Rings.asm','Common/Rings.asm');path.write_text(s)
    for filename in('SonLVL.ini','SonLVL.rev00.ini'):
        p=EDITOR/filename;s=p.read_text()
        section='[Legacy Tower]'
        start=s.index(section)+len(section);end=s.find('\n[',start)
        if end<0:end=len(s)
        body_text=s[start:end]
        import_list='objlst=obj.ini'+('|obj.rev01.ini' if filename=='SonLVL.ini' else '')+'|objTTZ.ini'
        if re.search(r'^objlst=',body_text,re.M):body_text=re.sub(r'^objlst=.*$',import_list,body_text,flags=re.M)
        else:body_text='\n'+import_list+body_text
        s=s[:start]+body_text+s[end:]
        s=s.replace('layoutfmt=S3K','layoutfmt=Custom\nlayoutcodefile=Engine/Formats.cs\nlayoutcodetype=SonicEngine.SonLVL.EngineLayout',1)
        if 'objcodefile='not in s:s=s.replace('version=S1','version=S1\nobjfmt=Custom\nobjcodefile=Engine/Formats.cs\nobjcodetype=SonicEngine.SonLVL.EngineObjects',1)
        s=s.replace('levelwidthmax=200','levelwidthmax=256').replace('levelheightmax=32','levelheightmax=64')
        s=re.sub(r'(objlst=[^\n]*objGHZ.ini)(\|obj(?:BBZ|SSZ|AA|MM|CTTZ|Island|World).ini)',r'\1|objChaotix.ini\2',s)
        p.write_text(s)
    code=EDITOR/'Engine/Objects.cs';text=code.read_text();types_marker='// Generated per-definition cache types.'
    if types_marker in text:text=text[:text.index(types_marker)]
    # A running SonLVL session may hold its old definition DLLs open. A stable
    # content version gives changed generated definitions fresh cache filenames.
    signature=text.rstrip()+'\n'+json.dumps(ALIASES,sort_keys=True)
    definition_files=sorted(EDITOR.glob('obj*.ini'))
    signature+=''.join(p.name+'\n'+p.read_text() for p in definition_files)
    version=hashlib.sha256(signature.encode()).hexdigest()[:10]
    for p in definition_files:
        content=p.read_text()
        for alias in ALIASES:
            content=re.sub(r'(?m)^(codetype=SonicEngine\.SonLVL\.)'+re.escape(alias)+r'$',r'\g<1>'+alias+'_'+version,content)
        p.write_text(content)
    text=text.rstrip()+'\n\n'+types_marker+'\nnamespace SonicEngine.SonLVL\n{\n'+''.join('    public class '+alias+'_'+version+' : '+parent+' { }\n'for alias,parent in sorted(ALIASES.items()))+'}\n'
    if code.read_text()!=text:code.write_text(text)
    print('Editor previews:',len(list(OUT.rglob('*.spr'))),'files; game assets unchanged')
if __name__=='__main__':main()
