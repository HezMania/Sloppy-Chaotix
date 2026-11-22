"""Import original World Entrance level0 native art/layout and four time palettes."""
import json,struct
from audit_island import ROOT,ROM,extract,entry,ptr,L
from import_island import editor_layout
from merge_collision import NAMES,to_sonic1_angles,merge
from import_botanic import nemesis_encode

def main():
 originals=[extract(7,0,t)for t in range(4)];arts,groups,cells,bounds=originals[0]
 assert all(a==arts and g==groups and c==cells and b==bounds for a,g,c,b in originals)
 art=bytes(arts[0]+arts[1]);bg_offset=len(arts[0])//32
 col=ROM[ptr(L(entry('StageCollisionIndex',7,0,0))):][:2048]
 blocks=[bytes(8)];indices=[[0],[0]];chunks=[bytes(128)];bi={(bytes(8),0,0):0};ci={bytes(128):0};planes=[];chunkmaps=[];blockmaps=[]
 for side in range(2):
  remap={};bm={};width,height=bounds[side][2:4];plane=cells[side][:width*height].ljust(width*height,b'\0')
  for old in sorted(set(plane)|{0}):
   words=[]
   for w in (groups[side+2][old*64:old*64+64]+[0]*64)[:64]:
    b=w&1023;image=struct.pack('>4H',*((v&0xf800)|((v&2047)+(bg_offset if side else 0))for v in groups[side][b*4:b*4+4]));collision=(col[b],col[b+1024]);key=(image,*collision)
    if key not in bi:
     bi[key]=len(blocks);blocks.append(image)
     for i in range(2):indices[i].append(collision[i])
    bm[b]=bi[key];flags=(w&0xc00)|((w&0xc000)>>2)|((w&0x3000)<<2);words.append(flags|bi[key])
   image=struct.pack('>64H',*words)
   if image not in ci:ci[image]=len(chunks);chunks.append(image)
   remap[old]=ci[image]
  planes.append([[remap[v]for v in plane[y:y+width]]for y in range(0,len(plane),width)]);chunkmaps.append(remap);blockmaps.append(bm)
 assert len(blocks)<=1024 and len(chunks)<=256
 source=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 reserved=b''.join(p.read_bytes()for p in(ROOT/'collide').glob('*.bin')if p.name not in NAMES and p.stat().st_size<=2048)
 shared=[(ROOT/'collide'/n).read_bytes()for n in NAMES];revised,converted,remap=merge(shared,source,[bytes(v).ljust(1024,b'\0')for v in indices],reserved)
 def shape(d,i):return d[0][i*16:i*16+16],d[1][i*16:i*16+16],d[2][i]
 available={shape(shared,i)for i in range(1,256)};added=[dict(source=i,destination=remap[i])for i in remap if i and shape(source,i)not in available]
 staged=ROOT/'exports/World Entrance/import/collide';staged.mkdir(parents=True,exist_ok=True)
 for n,d in zip(NAMES,revised):(staged/n).write_bytes(d)
 assets={'artunc/World Shared Terrain.bin':art,'map16/World Shared Full.bin':b''.join(blocks),'map128/World Shared Full.bin':b''.join(chunks).ljust(32768,b'\0'),'levels/world.bin':editor_layout(*planes,0x8000),'levels/regions/world.bin':editor_layout([[0]*len(r)for r in planes[0]],[[0]*len(r)for r in planes[1]],0x9000),'collide/World Primary.bin':converted[0],'collide/World Secondary.bin':converted[1]}
 for t,name in enumerate(('Morning','Day','Evening','Night')):p=entry('StagePalettes',7,0,t);assets[f'palette/World Entrance {name}.bin']=ROM[p:p+128]
 for file,data in assets.items():p=ROOT/file;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(data)
 report=dict(attraction=7,source_level=0,bounds=bounds[0],background_bounds=bounds[1],source_art_tiles=len(art)//32,source_fg_art_tiles=bg_offset,blocks=len(blocks),chunks=len(chunks),source_chunk_remaps=chunkmaps,source_block_remaps=blockmaps,collision_remap=remap,new_collision_profiles=added,source_foreground_size=bounds[0][2:4],source_background_size=bounds[1][2:4])
 (ROOT/'levels/world-import.json').write_text(json.dumps(report,indent=2)+'\n');print('World native import:',{k:v for k,v in report.items()if k not in('source_chunk_remaps','source_block_remaps','collision_remap')})
if __name__=='__main__':main()
