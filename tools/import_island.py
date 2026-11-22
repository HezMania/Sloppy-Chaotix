"""Import five Isolated Island opening camera sections with shared editable assets."""
import json,struct
from audit_island import ROOT,ROM,extract,entry,ptr,L
from import_cttz import layout
from merge_collision import NAMES,to_sonic1_angles,merge

def editor_layout(fg,bg,base):
 data=bytearray(layout(fg,bg,base))
 for row in range(len(bg),64):struct.pack_into('>H',data,10+row*4,0)
 return bytes(data)
def main():
 originals=[extract(6,n,max(0,n-1))for n in range(5)];art,groups,_,_=originals[0];assert not art[1] and groups[0]==groups[1] and groups[2]==groups[3]
 raw=bytes(art[0]);sourcecol=ROM[ptr(L(entry('StageCollisionIndex',6,0,0))):][:2048]
 needed=set().union(*(set(p)for _,_,cells,_ in originals for p in cells));solid=[set(),set()]
 for chunk in needed:
  for w in groups[2][chunk*64:chunk*64+64]:
   if w&0xc000:solid[0].add(w&1023)
   if w&0x3000:solid[1].add(w&1023)
 source=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 shared=[(ROOT/'collide'/n).read_bytes()for n in NAMES]
 def shape(data,i):return data[0][i*16:i*16+16],data[1][i*16:i*16+16],data[2][i]
 available={shape(shared,i)for i in range(1,256)};suppressed=[];indices=[[],[]];blocks=[];bi={};chunks=[];ci={};chunkmap={};blockmap={}
 for old in sorted(needed):
  words=[]
  for w in groups[2][old*64:(old+1)*64]:
   b=w&1023;image=struct.pack('>4H',*groups[0][b*4:b*4+4]);collision=[]
   for plane in range(2):
    value=sourcecol[b+1024*plane]
    if value and shape(source,value)not in available and b not in solid[plane]:suppressed.append((b,plane,value));value=0
    collision.append(value)
   key=(image,*collision)
   if key not in bi:
    bi[key]=len(blocks);blocks.append(image)
    for i in range(2):indices[i].append(collision[i])
   blockmap[b]=bi[key];flags=(w&0xc00)|((w&0xc000)>>2)|((w&0x3000)<<2);words.append(flags|bi[key])
  image=struct.pack('>64H',*words)
  if image not in ci:ci[image]=len(chunks);chunks.append(image)
  chunkmap[old]=ci[image]
 assert chunkmap[0]==0 and not any(chunks[0])and len(chunks)<=256 and len(blocks)<=1024
 reserved=b''.join(p.read_bytes()for p in(ROOT/'collide').glob('*.bin')if p.name not in NAMES and p.stat().st_size<=2048)
 revised,converted,remap=merge(shared,source,[bytes(v).ljust(1024,b'\0')for v in indices],reserved)
 added=[dict(source=i,destination=remap[i])for i in remap if i and shape(source,i)not in available];assert len(added)in(0,3),added
 staging=ROOT/'exports/Isolated Island/import/collide';staging.mkdir(exist_ok=True,parents=True)
 for name,data in zip(NAMES,revised):(staging/name).write_bytes(data)
 assets={'artunc/Island Shared Terrain.bin':raw,'map16/Island Shared Full.bin':b''.join(blocks),'map128/Island Shared Full.bin':b''.join(chunks).ljust(32768,b'\0'),'collide/Island Primary.bin':converted[0],'collide/Island Secondary.bin':converted[1]};levels=[]
 for phase,(a,g,c,b)in enumerate(originals):
  assert bytes(a[0])==raw and g==groups;n=phase+1;planes=[]
  for side in range(2):
   width,height=b[side][2:4];plane=c[side][:width*height].ljust(width*height,b'\0');assert len(plane)==width*height;planes.append([[chunkmap[v]for v in plane[y:y+width]]for y in range(0,len(plane),width)])
  for variant in('MD','SN'):
   stem=f'Island{n}-{variant}';assets[f'levels/{stem.lower()}.bin']=editor_layout(*planes,0x8000);assets[f'levels/regions/{stem.lower()}.bin']=editor_layout([[0]*len(planes[0][0])for _ in planes[0]],[[0]*len(planes[1][0])for _ in planes[1]],0x9000)
   levels.append(dict(level=n,source_level=phase,engine_act=phase,variant=variant,source_time=max(0,phase-1)*2,bounds=b[0],background_bounds=b[1],foreground_size=b[0][2:4],background_size=b[1][2:4]))
  for t,name in enumerate(('Morning','Day','Evening','Night')):p=entry('StagePalettes',6,phase,t);assets[f'palette/Isolated Island {n} {name}.bin']=ROM[p:p+128]
 for file,data in assets.items():p=ROOT/file;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(data)
 report=dict(attraction=6,levels=levels,source_art_tiles=len(raw)//32,blocks=len(blocks),chunks=len(chunks),source_chunk_remap=chunkmap,source_block_remap=blockmap,collision_remap=remap,new_collision_profiles=[dict(source=i,destination=remap[i])for i in(77,78,88)],unused_nonsolid_metadata_omissions=sorted(set(suppressed)))
 import_scenery()
 (ROOT/'levels/island-import.json').write_text(json.dumps(report,indent=2)+'\n');print('Island5camera sections imported:',len(raw)//32,'sharedtiles',len(blocks),'sharedblocks',len(chunks),'sharedchunks;3newprofiles staged',added)
def import_scenery():
 from audit_island import addr,W
 from import_cttz_scenery import palettes
 records=[];programs={}
 for n in range(5):
  t=max(0,n-1);table=addr('off_9BD86A');p=table+struct.unpack_from('>h',ROM,table+n*8+t*2)[0];base=addr('off_9BD8AA');rows=[]
  for y in range(4):
   group=W(p+y*2);q=base+struct.unpack_from('>h',ROM,base+group)[0];row=[]
   while W(q)<0x8000:
    count,mode,source=struct.unpack_from('>HHI',ROM,q);q+=8
    if not mode:row.extend([255]*count)
    else:
     step={4:8,8:1,20:16}[mode];source=ptr(source)
     for i in range(count):
      target=L(source+i//step*4);assert 0xffffc25e<=target<=0xffffc2b2 and (target-0xffffc25e)%4==0;row.append((target-0xffffc25e)//4)
   assert len(row)==128;rows.extend(row)
  pg=palettes('off_9B9E0C',n,t);key=str(pg)
  if key not in programs:programs[key]=pg
  _,_,_,b=extract(6,n,t);records.append(dict(source_level=n,time=t*2,foreground=b[0],background=b[1],divisor=[3,3,4,15,6][n],raster=rows,palette_program=key))
 folder=ROOT/'artunc/Island Scenery';folder.mkdir(exist_ok=True);(folder/'source.json').write_text(json.dumps(dict(records=records,programs=programs,animation=None,source='intro6,loc888E32/sub888DD0',accumulators=22),separators=(',',':'))+'\n')
if __name__=='__main__':main()
