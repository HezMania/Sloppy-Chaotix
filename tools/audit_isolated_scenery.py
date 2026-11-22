"""Read-only original Isolated Island tutorial5/intro6 native scenery inventory."""
import collections,hashlib,json,re,struct
from pathlib import Path
from audit_cttz import ROOT,REF,ROM,LISTING,addr,ptr
from build_32x_sonic import nemesis
from import_ttz import enigma
from import_botanic import nemesis_encode
from kos_encode import encode as kos_encode
W=lambda p:struct.unpack_from('>H',ROM,p)[0]
L=lambda p:struct.unpack_from('>I',ROM,p)[0]
def entry(table,a,n,t):
 p=addr(table)+a*0x38+n*8+t*2;return p+struct.unpack_from('>h',ROM,p)[0]
labels={int(a,16)-0x700000:k for a,k in re.findall(r'^([0-9A-F]{8}) +(\w+):',LISTING,re.M)}
def extract(a,n,t):
 p=entry('StageArtIndex',a,n,t);arts=[bytearray(),bytearray()];side=0
 while L(p)!=0xffffffff:
  v=L(p);p+=4
  if not v:side=1;continue
  arts[side].extend(nemesis(ROM[ptr(v):]))
 p=entry('StageLayoutIndex',a,n,t);groups=[]
 for _ in range(2):
  data=[]
  while True:
   v=L(p);p+=4;data.extend(x for x, in struct.iter_unpack('>H',enigma(ROM[ptr(v):])))
   if v&0x1000000:break
  groups.append(data)
  if v&0x2000000:groups.append(data.copy());continue
  data=[]
  while True:
   v=L(p);p+=4;data.extend(x for x, in struct.iter_unpack('>H',enigma(ROM[ptr(v):])))
   if v&0x1000000:break
  groups.append(data)
 layouts=[]
 for _ in range(2):layouts.append(enigma(ROM[ptr(L(p)): ]));p+=4
 bounds=[list(struct.unpack_from('>HHBB4H',ROM,ptr(L(entry('StageBoundsIndex',a,n,t)+s*4))))for s in range(2)]
 return arts,groups,layouts,bounds

def main():
 out=ROOT/'exports/Isolated Island';out.mkdir(exist_ok=True);rows=[];pool={};counts=collections.Counter()
 for a in(5,6):
  for n in range(5):
   for t in range(4):
    print('CASE',a,n,t,flush=True);arts,groups,layouts,bounds=extract(a,n,t);p=entry('StageAnimArt',a,n,t);ani=[]
    while W(p)!=65535:
     typ=W(p);f,s=L(p+2),L(p+6);ani.append(dict(type=typ,frames=hex(f),script=hex(s)));p+=10
     assert len(ani)<16
    atlas=bytearray();p=entry('off_9B52B4',a,n,t)
    while L(p)!=0xffffffff:atlas.extend(nemesis(ROM[ptr(L(p)): ]));p+=4
    records=[]
    for key,data in [('fg_art',arts[0]),('bg_art',arts[1]),('fg_blocks',struct.pack('>'+str(len(groups[0]))+'H',*groups[0])),('bg_blocks',struct.pack('>'+str(len(groups[1]))+'H',*groups[1])),('fg_chunks',struct.pack('>'+str(len(groups[2]))+'H',*groups[2])),('bg_chunks',struct.pack('>'+str(len(groups[3]))+'H',*groups[3])),('fg_layout',layouts[0]),('bg_layout',layouts[1]),('atlas',atlas),('palette',ROM[entry('StagePalettes',a,n,t):entry('StagePalettes',a,n,t)+128])]:
     raw=bytes(data);h=hashlib.sha256(raw).hexdigest();
     if h not in pool:pool[h]=dict(bytes=len(raw),uses=[],nemesis_bytes=len(nemesis_encode(raw))if key.endswith('art')and raw else None,kos_bytes=len(kos_encode(raw))if raw else 0)
     pool[h]['uses'].append([a,n,t,key]);records.append((key,h))
    rows.append(dict(attraction=a,level=n,time=t,art_tiles=[len(x)//32 for x in arts],block_counts=[len(x)//4 for x in groups[:2]],chunk_counts=[len(x)//64 for x in groups[2:]],layout_bytes=[len(x)for x in layouts],bounds=bounds,source_labels={table:labels.get(entry(table,a,n,t),hex(entry(table,a,n,t)))for table in('StageArtIndex','StageLayoutIndex','StageCollisionIndex','StagePalettes')},animation=ani,atlas_bytes=len(atlas),assets=dict(records)))
 report=dict(source_rom_sha256=hashlib.sha256(ROM).hexdigest(),attractions={'5':'Isolated Island tutorials; NOT practice mode','6':'Isolated Island intro/scenario phases','7':'Practice Mode (not included)'},rows=rows,unique_assets=pool)
 (out/'native-scenery-audit.json').write_text(json.dumps(report,indent=2)+'\n');print('Isolated native inventory',len(rows),'records;',len(pool),'unique blobs',sum(v['bytes']for v in pool.values()),'raw bytes')
 print([(r['attraction'],r['level'],r['art_tiles'],r['block_counts'],r['chunk_counts'],r['bounds'],r['animation'],r['atlas_bytes'])for r in rows if r['time']==0])
if __name__=='__main__':main()


