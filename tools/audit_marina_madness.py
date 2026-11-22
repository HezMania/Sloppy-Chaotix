"""Read-only source inventory and exact shared collision reuse for Marina Madness."""
import collections,json,re,struct,hashlib
from functools import lru_cache
from pathlib import Path
from build_32x_sonic import nemesis
from import_ttz import enigma
from merge_collision import NAMES,to_sonic1_angles
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
SOURCE_ATTRACTION=4 # Source table order: BBZ,SSZ,AA,TTZ,MM; engine slot is5.
ROM=(REF/'out/chaotix.32x').read_bytes()
LISTING=(REF/'out/chaotix.lst').read_text(errors='replace')
@lru_cache(None)
def addr(label):
 m=re.search(r'^([0-9A-F]{8}) +'+re.escape(label)+r':',LISTING,re.M)
 assert m,label
 return int(m[1],16)-0x700000
def word(p):return struct.unpack_from('>H',ROM,p)[0]
def long(p):return struct.unpack_from('>I',ROM,p)[0]
def entry(table,level,time):
 p=addr(table)+SOURCE_ATTRACTION*0x38+level*8+time*2
 return p+struct.unpack_from('>h',ROM,p)[0]
def ptr(p):return (p&0xffffff)-0x700000
def extract(level,time):
 assert entry('StageLayoutIndex',level,time)==addr(f'MarinaMadness{level}Layout'),('Wrong source attraction table',level,time)
 p=entry('StageArtIndex',level,time);arts=[bytearray(),bytearray()];side=0
 while True:
  a=long(p);p+=4
  if a==0xffffffff:break
  if a==0:side=1;continue
  arts[side].extend(nemesis(ROM[ptr(a):]))
 p=entry('StageLayoutIndex',level,time);groups=[]
 for pair in range(2):
  data=[]
  while True:
   a=long(p);p+=4;data.extend(v for v, in struct.iter_unpack('>H',enigma(ROM[ptr(a):])))
   if a&0x1000000:break
  groups.append(data)
  if a&0x2000000:groups.append(data.copy());continue
  data=[]
  while True:
   a=long(p);p+=4;data.extend(v for v, in struct.iter_unpack('>H',enigma(ROM[ptr(a):])))
   if a&0x1000000:break
  groups.append(data)
 layouts=[]
 for _ in range(2):layouts.append(enigma(ROM[ptr(long(p)): ]));p+=4
 collision=ROM[ptr(long(entry('StageCollisionIndex',level,time))):][:2048]
 bounds=ptr(long(entry('StageBoundsIndex',level,time)))
 return arts,groups,layouts,collision,struct.unpack_from('>HHBB4H',ROM,bounds)
def main():
 out=ROOT/'exports/Marina Madness';out.mkdir(exist_ok=True)
 source=(REF/'src/main.asm').read_text();stage=source.split('StageObjects:',1)[1]
 handlers=re.findall(r'^\s*dc.l\s+(\w+)',stage,re.M)[:256]
 shared=[(ROOT/'collide'/n).read_bytes() for n in NAMES]
 def shapes(a):return [(a[0][i*16:i*16+16],a[1][i*16:i*16+16],a[2][i]) for i in range(256)]
 current=shapes(shared)
 imported=shapes(to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]]))
 cases=[];unique=set();kinds=set()
 for n in range(1,6):
  for t,name in enumerate(('Morning','Day','Sunset','Night')):
   print("Extract",n,t,flush=True)
   arts,groups,layouts,col,bounds=extract(n,t)
   used=set()
   for side in (0,1):
    for chunk in set(layouts[side]):
     for block in groups[2+side][chunk*64:chunk*64+64]:used.add(block&1023)
   indices={col[b] for b in used}|{col[1024+b] for b in used};unique.update(indices)
   objects=list(struct.iter_unpack('>4H',(REF/f'src/stages/marina_madness/Objects ({n}, {name}).bin').read_bytes()[:-2]))
   kinds.update(o[2] for o in objects)
   cases.append(dict(level=n,time=name,art_tiles=[len(a)//32 for a in arts],blocks=[len(a)//4 for a in groups[:2]],chunks=[len(a)//64 for a in groups[2:]],layout_cells=list(map(len,layouts)),bounds=list(bounds),collision_shapes=sorted(indices),object_count=len(objects)))
 reuse={str(i):current.index(imported[i],1) if imported[i] in current[1:] else None for i in sorted(unique-{0})}
 baseline=json.loads((out/'collision-provenance.json').read_text())['prior_profile_sha256']
 new_source=[i for i in sorted(unique-{0}) if hashlib.sha256(b''.join(imported[i][:2])+bytes([imported[i][2]])).hexdigest() not in baseline]
 report=dict(source_attraction=SOURCE_ATTRACTION,engine_slot=5,new_source_profiles=new_source,variants=cases,collision_reuse=reuse,new_exact_shapes_needed=len({hashlib.sha256(b''.join(imported[i][:2])+bytes([imported[i][2]])).hexdigest() for i in new_source}),objects=[dict(source_id=hex(k),handler=handlers[k//4]) for k in sorted(kinds)])
 (out/'source-audit.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
