"""Read-only Marina Madness scenery audit; attraction4/E0 is verified by named stage tables."""
import sys,json,struct,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
import audit_marina_madness as source
from import_aa_scenery import palettes
from build_32x_sonic import nemesis
from build_aa_music import parse,pwm
ROM=source.ROM;REF=source.REF;OUT=Path(__file__).resolve().parent
w=lambda p:struct.unpack_from('>H',ROM,p)[0]
sw=lambda p:struct.unpack_from('>h',ROM,p)[0]
l=lambda p:struct.unpack_from('>I',ROM,p)[0]
def local(table,n,t):
 p=source.addr(table)+n*8+t*2;return p+sw(p)
def digest(data):return hashlib.sha256(data).hexdigest()
report=dict(attraction=4,stage_table_offset=0xe0,variants=[],palette_programs={},ship_scripts={},animations={},music={})
for n in range(1,6):
 base=source.addr('off_9BE4CE');p=base+sw(base+n*2);rows=[]
 while w(p)!=0xffff:rows.append(list(struct.unpack_from('>Hii',ROM,p)));p+=10
 report['ship_scripts'][n]=rows
 for t,name in enumerate(('Morning','Day','Evening','Night')):
  art,groups,layouts,col,bounds=source.extract(n,t);bg=source.ptr(l(source.entry('StageBoundsIndex',n,t)+4));p=local('off_9B92D2',n,t);key=f'{p+0x700000:08X}';report['palette_programs'].setdefault(key,palettes(p))
  ram=bytearray();p=source.entry('off_9B52B4',n,t)
  while l(p)!=0xffffffff:ram.extend(nemesis(ROM[source.ptr(l(p)): ]));p+=4
  animations=[];p=source.entry('StageAnimArt',n,t)
  while w(p)<0x8000:
   typ=w(p);frames=source.ptr(l(p+2));script=source.ptr(l(p+6));poses=[]
   while ROM[script]<128:
    duration,frame=ROM[script:script+2];script+=2;q=frames+sw(frames+frame*2);a,d,size=struct.unpack_from('>IHH',ROM,q);data=bytes(ram[a-0xffffe200:a-0xffffe200+size*2]);assert len(data)==size*2
    poses.append(dict(duration=duration,frame=frame,source_offset=a-0xffffe200,destination=d//32,bytes=size*2,pixels_sha256=digest(data)))
   animations.append(dict(type=typ,poses=poses));p+=10
  palette=list(struct.unpack_from('>64H',ROM,source.entry('StagePalettes',n,t)))
  report['variants'].append(dict(level=n,time=name,ordinal=t,art_tiles=[len(a)//32 for a in art],blocks=[len(g)//4 for g in groups[:2]],chunks=[len(g)//64 for g in groups[2:]],layout_cells=list(map(len,layouts)),bounds=list(bounds),background=list(struct.unpack_from('>HHBB4H',ROM,bg)),palette=palette,palette_program=key,animations=animations,animation_ram_bytes=len(ram),animation_ram_sha256=digest(ram)))
text=(REF/'src/sound/music/seascape.asm').read_text();labels,code=parse(text);tracks=[pwm(labels,code,'Seascape_PWM'+str(i)) for i in range(1,5)]
report['music']=dict(name='Seascape',source_id=4,psg_envelopes=sorted(set(re.findall(r'cTone_[0-9A-F]+',text))),pwm_samples=sorted(set(re.findall(r'\bp[A-Z]\w*',text))),pwm_loops=[{k:v for k,v in t.items() if k!='events'} for t in tracks],arrangement='PreserveFM1..5;FM6 repeatsFM2 lead with2tickdelay/detune;S1/S2DAC;existingPSG0C/02.')
report['parallax']=dict(initializer='loc_888AC8',handler='loc_888AF6',ship_helper='sub_888BA8',camera_helper='loc_888B3E',hscroll='Full-planeFG/BGpair, noTTZ rastergradient',ship_update='FirstcopycurrentXYtoXY2; unlessStageFlagsDbit4, decrementtimer/advancevelocityscript and add16.16velocity. Publishaccumulatorhighwords asshipXY.',background_target='FGcamera minusshipoffset (oroverrideX/Y ifStageFlagsDbits1/2); clampBGbounds whileadjustingshipXYbyoverflow; approachBGcamera bymax16/update.',init_mars_command='sub882F1C commandF withunk9D89C8 M/D/E orunk9D8A26 Night; renderer owns RGBbackground effect')
report['palette_controller']=dict(handler='sub_8B14EE',program_table='off_9B92D2',pause='StageFlagsDbit3 freezesclocks',delete='StageFlagsDbit4 deletescontrollerpermanentlyuntillevelinit',clock_state='Original3bytespergroup, initiallyzero; nativeprogramreusedAAclockinterpreter')
(OUT/'scenery-audit.json').write_text(json.dumps(report,indent=2)+'\n');print('ActualMME0:20variants;palprograms',len(report['palette_programs']),'animRAM',sorted({v['animation_ram_bytes'] for v in report['variants']}),'groups',sorted({len(v['animations']) for v in report['variants']}))
