import sys, json, hashlib,struct
from pathlib import Path
sys.path.insert(0,'tools')
import audit_island as a
from build_32x_sonic import nemesis
pool={};rows=[]
for n in [0,1]:
 for t in range(4):
  arts,g,layouts,b=a.extract(7,n,t)
  vals={'fg_art':bytes(arts[0]),'bg_art':bytes(arts[1]),'palette':a.ROM[a.entry('StagePalettes',7,n,t):a.entry('StagePalettes',7,n,t)+128]}
  for k,x in zip(['fg_blocks','bg_blocks','fg_chunks','bg_chunks'],g):vals[k]=struct.pack('>'+str(len(x))+'H',*x)
  vals.update(dict(zip(['fg_layout','bg_layout'],layouts)))
  p=a.entry('StageAnimArt',7,n,t);anim=[]
  while a.W(p)!=65535:
   anim.append([a.W(p),hex(a.L(p+2)),hex(a.L(p+6))]);p+=10
  p=a.entry('off_9B52B4',7,n,t);atlas=bytearray()
  while a.L(p)!=0xffffffff:atlas.extend(nemesis(a.ROM[a.ptr(a.L(p)): ]));p+=4
  vals['atlas']=bytes(atlas)
  assets={}
  for k,x in vals.items():
   h=hashlib.sha256(x).hexdigest();pool.setdefault(h,{'bytes':len(x),'uses':[]})['uses'].append([n,t,k]);assets[k]=h
  rows.append(dict(level=n,time=t,bounds=b,art_tiles=[len(x)//32 for x in arts],blocks=[len(x)//4 for x in g[:2]],chunks=[len(x)//64 for x in g[2:]],layouts=[len(x)for x in layouts],animation=anim,atlas=len(atlas),assets=assets))
p=Path('exports/World Entrance');p.mkdir(exist_ok=True)
(p/'native-scenery-audit.json').write_text(json.dumps(dict(source_attraction=7,source_rom_sha256=hashlib.sha256(a.ROM).hexdigest(),rows=rows,pool=pool),indent=2)+'\n')
print(json.dumps(rows[0],indent=2));print('unique',len(pool),'raw_bytes',sum(v['bytes']for v in pool.values()));print('row_equal_geometry',all(rows[t]['assets'][k]==rows[4+t]['assets'][k]for t in range(4)for k in rows[t]['assets']));print('boundsall',[r['bounds']for r in rows])
