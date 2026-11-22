import sys,struct,json,hashlib,collections,re
from pathlib import Path
sys.path.insert(0,'tools');import audit_marina_madness as a
from build_32x_sonic import nemesis
from import_ttz import enigma
R=Path.cwd();ref=R.parent/'chaotix-master';rom=a.ROM
w=lambda p:struct.unpack_from('>H',rom,p)[0];sw=lambda p:struct.unpack_from('>h',rom,p)[0];l=lambda p:struct.unpack_from('>I',rom,p)[0]
def entry(tab,n,t):
 p=a.addr(tab)+0xa8+n*8+t*2;return p+sw(p)
def relative(tab,n,t):
 p=a.addr(tab)+n*8+t*2;return p+sw(p)
def program(tab,n,t):
 p=relative(tab,n,t);groups=[]
 for i in range(40):
  off=w(p+i*2)
  if not off:return groups
  q=p+off;dest=w(q);q+=2;v=[]
  while w(q)<0xfffe:v.append([w(q),w(q+2)]);q+=4
  groups.append(dict(destination=dest,values=v,ending=w(q)))
 raise AssertionError(tab)
rows=[]
for n in range(1,6):
 for t in range(4):
  p=entry('StageArtIndex',n,t);arts=[bytearray(),bytearray()];side=0
  while l(p)!=0xffffffff:
   v=l(p);p+=4
   if v==0:side=1
   else:arts[side].extend(nemesis(rom[a.ptr(v):]))
  p=entry('StageLayoutIndex',n,t);groups=[];aliases=[]
  for kind in range(2):
   d=bytearray()
   while True:
    v=l(p);p+=4;d.extend(enigma(rom[a.ptr(v):]))
    if v&0x1000000:break
   groups.append(bytes(d));aliases.append(bool(v&0x2000000))
   if v&0x2000000:groups.append(bytes(d));continue
   d=bytearray()
   while True:
    v=l(p);p+=4;d.extend(enigma(rom[a.ptr(v):]))
    if v&0x1000000:break
   groups.append(bytes(d))
  fg=enigma(rom[a.ptr(l(p)):]);bg=enigma(rom[a.ptr(l(p+4)):]);b=entry('StageBoundsIndex',n,t);bounds=[list(struct.unpack_from('>HHBB4H',rom,a.ptr(l(b+side*4))))for side in range(2)]
  p=entry('off_9B52B4',n,t);atlas=bytearray()
  while l(p)!=0xffffffff:atlas.extend(nemesis(rom[a.ptr(l(p)): ]));p+=4
  p=entry('StageAnimArt',n,t);animations=[]
  while w(p)<0x8000:
   animations.append(dict(type=w(p),operand_a=hex(l(p+2)),operand_b=hex(l(p+6))));p+=10
  objects=list(struct.iter_unpack('>4H',(ref/f'src/stages/techno_tower/Objects ({n}, {("Morning","Day","Sunset","Night")[t]}).bin').read_bytes()[:-2]))
  rows.append(dict(level=n,time=t,art_tiles=[len(x)//32 for x in arts],art_sha256=[hashlib.sha256(x).hexdigest()for x in arts],blocks=[len(x)//8 for x in groups[:2]],chunks=[len(x)//128 for x in groups[2:]],bg_aliases_fg=aliases,layout_cells=[len(fg),len(bg)],bounds=bounds,initial_palette=list(struct.unpack_from('>64H',rom,entry('StagePalettes',n,t))),palette_programs={name:program(name,n,t)for name in('off_9B9C14','off_9B9B94','off_9B9BD4')},resident_animation_bytes=len(atlas),resident_animation_sha256=hashlib.sha256(atlas).hexdigest(),animation_records=animations,source_object_count=len(objects),source_object_types=dict(collections.Counter(hex(v[2])for v in objects))))
out=R/'exports/Chaotix Techno Tower';out.mkdir(exist_ok=True)
report=dict(source_attraction=3,source_table_offset='0xA8',requested_engine_slot=6,existing_crackers_slot0_preserved=True,initializer='loc_88884C',deform='loc_888878',raster='sub_8889D2',normal_palette=dict(source_stage_dispatch='Obj3_0004 subtype attraction3*2=6',handler='loc_8B12EE',table='off_9B9C14',pause='StageFlagsD bit3'),direction_palette=dict(creation='sub_88892A',source_subtype='0x16',handler='loc_8B1512',positive='off_9B9B94',negative='off_9B9BD4',direction='byte_FFFCCE',pause='StageFlagsD bit3'),music='Electoria',music_source='../chaotix-master/src/sound/music/electoria.asm',stages=rows)
(out/'scenery-inventory.json').write_text(json.dumps(report,indent=2)+'\n')
for x in rows[::4]:print(x['level'],x['art_tiles'],x['blocks'],x['chunks'],x['layout_cells'],x['resident_animation_bytes'],[v['type']for v in x['animation_records']],x['source_object_count'])
print('Wrote read-only source inventory20variants')
