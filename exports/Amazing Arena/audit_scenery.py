"""Read-only Amazing Arena source scenery audit. Writes only this export directory."""
import sys,json,re,struct,hashlib,itertools,inspect
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'tools'))
import audit_speed_slider as source
from import_ssz_scenery import palette_set
from build_ssz_music import parse,pwm_track
ROM=source.ROM;REF=source.REF
namespace=dict(pwm_track.__globals__)
exec(inspect.getsource(pwm_track).replace("            value=args\n","            value=args\n            if value=='smpsNoAttack':continue # timing-only hold-token handling\n"),namespace)
pwm_track=namespace['pwm_track']
OUT=Path(__file__).resolve().parent

def w(p):return struct.unpack_from('>H',ROM,p)[0]
def sw(p):return struct.unpack_from('>h',ROM,p)[0]
def l(p):return struct.unpack_from('>I',ROM,p)[0]
def entry(table,n,t):
 p=source.addr(table)+0x70+n*8+t*2
 return p+sw(p)
def local(table,n,t):
 p=source.addr(table)+n*8+t*2
 return p+sw(p)
def hexaddr(p):return f'{p+0x700000:08X}'
def digest(data):return hashlib.sha256(data).hexdigest()
def program(p):
 groups=palette_set(p)
 return dict(address=hexaddr(p),groups=[dict(destination=g['destination'],frames=len(g['frames']),colors=list(dict.fromkeys(g['frames']))) for g in groups])
def animations(n,t):
 p=entry('StageAnimArt',n,t);records=[]
 while w(p)<0x8000:
  typ=w(p);frames=source.ptr(l(p+2));script=source.ptr(l(p+6));timeline=[];q=script
  for _ in range(100):
   duration,frame=ROM[q:q+2];q+=2
   if duration>=128:break
   timeline.append([duration,frame])
  else:raise AssertionError('animation script end')
  poses=[]
  for frame in sorted({f for _,f in timeline}):
   q=frames+sw(frames+frame*2);pixels,destination,words=struct.unpack_from('>IHH',ROM,q)
   poses.append(dict(frame=frame,source_ram=f'{pixels:08X}',vram_offset=destination,plane='background' if destination&1 else 'foreground',bytes=words*2))
  records.append(dict(type=typ,frame_table=hexaddr(frames),script=hexaddr(script),timeline=timeline,poses=poses,power_gated=typ==3))
  p+=10
 return records
source.entry=entry
report=dict(attraction=2,stage_table_offset=0x70,table_index_formula='base + 2*$38 + level*8 + ordinalTime*2; signed16 offset is relative to its own entry',variants=[],palette_programs={},music={},source_references={})
for n in range(1,6):
 for t,time in enumerate(('Morning','Day','Evening','Night')):
  arts,groups,layouts,col,bounds=source.extract(n,t)
  dark=ROM[entry('StagePalettes',n,t):][:128];light=ROM[local('off_9B61FA',n,t):][:128]
  report['variants'].append(dict(level=n,time=time,source_time_word=t*2,tables={table:hexaddr(entry(table,n,t)) for table in ('StageArtIndex','StageLayoutIndex','StageCollisionIndex','StageBoundsIndex','StagePalettes','StageAnimArt','off_9B52B4')},art_tiles=[len(a)//32 for a in arts],art_sha256=[digest(a) for a in arts],block_counts=[len(g)//4 for g in groups[:2]],chunk_counts=[len(g)//64 for g in groups[2:]],layout_dimensions=[dict(width=64 if i==0 else 4,height=len(c)//(64 if i==0 else 4)) for i,c in enumerate(layouts)],layout_sha256=[digest(c) for c in layouts],bounds=list(bounds),dark_palette=list(struct.unpack('>64H',dark)),powered_palette=list(struct.unpack('>64H',light)),palette_colors_changed=sum(a!=b for a,b in zip(struct.unpack('>64H',dark),struct.unpack('>64H',light))),animations=animations(n,t)))
  for state,table in (('off','off_9B9276'),('on','off_9B9184'),('electrical_region','off_9B930E')):
   p=local(table,n,t);key=hexaddr(p);report['palette_programs'].setdefault(key,program(p))
   report['variants'][-1].setdefault('palette_programs',{})[state]=key
  p=source.addr('off_9BE41A')+n*2;p+=sw(p);areas=[]
  while sw(p)>=0:areas.append(list(struct.unpack_from('>4h',ROM,p)));p+=8
  report['variants'][-1]['electrical_region_rectangles']=areas
for filename,prefix,music_id,state in (('labyrinth.asm','Labyrinth',7,'unpowered'),('new_moon.asm','NewMoon',6,'powered')):
 text=(REF/'src/sound/music'/filename).read_text();labels,code=parse(text)
 tracks=[]
 for i in range(1,5):
  track=pwm_track(labels,code,prefix+'_PWM'+str(i));tracks.append({k:v for k,v in track.items() if k!='events'})
 report['music'][state]=dict(source_music_id=music_id,source_file='src/sound/music/'+filename,header=text.split(prefix+'_FM1:',1)[0],tempo=re.search(r'smpsHeaderTempo\s+([^\n]+)',text)[1],fm_channels=6,psg_channels=3,pwm_channels=4,pwm_loops=tracks,psg_envelopes=sorted(set(re.findall(r'cTone_[0-9A-F]+',text))),pwm_samples=sorted(set(re.findall(r'\bp[A-Za-z]+\b',text))),driver_conversion_notes=['S3K needs five FM parts when using DAC S1/S2 percussion; choose an echo/doubling part rather than blindly deleting FM6.','Labyrinth FM6 repeats the FM2 melody with six-tick delay. NewMoon FM6 has independent material; its channel reduction needs a separate arrangement.','Persist power-state music choice through 1-up, invincibility and speed-shoe restoration.'])
report['parallax']=dict(handler='loc_888788',background_update='loc_8887D4',target_x='unsigned cam_x_target >> 1',target_y='unsigned cam_y_target >> 1',per_update_limit=16,smoothing_helpers=['sub_889A22','sub_889A4C'],formula='BG = previousBG + clamp((cameraTarget >> 1) - previousBG, -16, +16)',foreground_handler='sub_8899B8 / loc_88984E',background_streaming='sub_8898C4',scanline_mode='uniform foreground/background offsets; no SSZ raster bands or wave overlays',level5_completion_hook='sub_8887EC watches camera state+$3E bits1/2; oncebothset, powered stage creates effect1400, unpowered invokes sub_891058')
report['power_transition']=dict(flag='byte_FFC21D bit5',pause_palette_flag='byte_FFC21D bit3',trigger_handler='Obj2_000C / loc_89F3F2 sets power once its linked gameplay state $2C is nonzero',off_palette_controller='Obj3_0004 subtype4 -> loc_8B123E',off_palette_cycles='off_9B9276',music_transition='loc_8B125A starts MUSIC6 NewMoon when bit5 is set',fade_controller='Obj3_0004 subtype$10 -> sub_8B147C',target_palette='off_9B61FA, perlevel/time, all64 native colors',fade_rate='sub_8F43BE: every8 gameplay calls step each RGB channel by one native color level until target',during_fade='sets bit3 to suspend palette cycles; clears it at completion',on_palette_controller='Obj3_0004 subtype$12 -> loc_8B1288',on_normal_cycles='off_9B9184',on_electrical_area_cycles='off_9B930E selected by rectangles off_9BE41A; SFX50 every10calls whileinside',tile_animation_gate='allthree AA StageAnimArt records use type3: firstpose uploads once whileoff, subsequent script advances onlyafterpowerbit5; byteFFC21A can restart their initialroutine')
report['source_references']={name:hexaddr(source.addr(name)) for name in ('StageArtIndex','StageLayoutIndex','StageCollisionIndex','StageBoundsIndex','StagePalettes','StageAnimArt','off_9B52B4','off_9B61FA','off_9B9276','off_9B9184','off_9B930E','off_9BE41A')}
(OUT/'scenery-audit.json').write_text(json.dumps(report,indent=2)+'\n')
print('Audited20AAvariants; tilecounts',sorted({tuple(v['art_tiles']) for v in report['variants']}),'paletteprograms',len(report['palette_programs']))
