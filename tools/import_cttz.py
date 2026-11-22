"""Import original Chaotix Techno Tower terrain variants without changing existing levels."""
import json,struct
from pathlib import Path
from audit_cttz import ROOT,REF,ROM,extract,entry,addr
from import_botanic import nemesis_encode
def layout(fg,bg,base):
 out=bytearray(4096);struct.pack_into('>4H',out,0,len(fg[0]),len(bg[0]),len(fg),len(bg));cursor=8+64*4+256
 for side,rows in enumerate((fg,bg)):
  for y,row in enumerate(rows):
   struct.pack_into('>H',out,8+y*4+side*2,base+cursor);out[cursor:cursor+len(row)]=bytes(row);cursor+=len(row)
 if bg:
  for y in range(len(bg),64):struct.pack_into('>H',out,8+y*4+2,struct.unpack_from('>H',out,8+(y%len(bg))*4+2)[0])
 assert cursor<=0xf00,('MM layout overlaps activation flags',cursor)
 return bytes(out)

from merge_collision import merge,NAMES,to_sonic1_angles


def background_states(n,t):
 return [bytes(extract(n,t)[2][1])]*2

def flipped_block(image,flags):
 words=struct.unpack('>4H',image)
 return struct.pack('>4H',*(words[(1-y if flags&0x800 else y)*2+(1-x if flags&0x400 else x)]^((flags&0xc00)<<1) for y in range(2) for x in range(2)))

def terrain(n,t):
 arts,groups,cells,collision,bounds=extract(n,t);foreground_chunk_ids={0};foreground_block_count=1
 blocks=[bytes(8)];chunks=[bytes(128)];bi={};ci={bytes(128):0};indices=[[0],[0]];planes=[]
 art=arts[0]+arts[1];bg_offset=(len(arts[0])//32 if arts[1] else 0);bg_states=background_states(n,t);chunk_remaps=[]
 for side,width in ((0,32),(1,4)):
  defs=groups[side];source_chunks=groups[2+side];remap={}
  needed=set(cells[side])
  if side:needed.update(c for state in bg_states for c in state)
  for old in sorted(needed):
   words=[]
   for w in source_chunks[old*64:old*64+64]:
    b=w&1023
    image=struct.pack('>4H',*((v&0xf800)|((v&2047)+(bg_offset if side else 0)) for v in defs[b*4:b*4+4]))
    c=(collision[b],collision[b+1024]);key=(image,*c) # Both planes participate in collision.
    adjustment=0
    if key not in bi and c==(0,0):
     for adjustment in (0x400,0x800,0xc00):
      match=(flipped_block(image,adjustment),0,0)
      if match in bi:key=match;break
     else:adjustment=0
    if key not in bi:
     bi[key]=len(blocks);blocks.append(image)
     for i in range(2):indices[i].append(c[i])
    flags=(w&0xc00)|((w&0xc000)>>2)|((w&0x3000)<<2)
    words.append((flags^adjustment)|bi[key])
   image=struct.pack('>64H',*words)
   if image not in ci:ci[image]=len(chunks);chunks.append(image)
   remap[old]=ci[image]
   if not side:foreground_chunk_ids.add(ci[image])
  if not side:foreground_block_count=len(blocks)
  chunk_remaps.append(remap)
  plane_cells=cells[side]
  if not side:plane_cells=plane_cells[:max(1,(max(i for i,v in enumerate(plane_cells) if v)+width)//width)*width]
  planes.append([[remap[c] for c in plane_cells[y:y+width]] for y in range(0,len(plane_cells),width)])
 used=sorted({v&2047 for b in blocks for v, in struct.iter_unpack('>H',b)});tile_ids={v:i for i,v in enumerate(used)}
 art=b''.join(art[i*32:i*32+32] for i in used)
 blocks=b''.join(struct.pack('>4H',*((v&0xf800)|tile_ids[v&2047] for v, in struct.iter_unpack('>H',b))) for b in blocks)
 assert len(chunks)<=256 and foreground_block_count<=1024 and len(art)<=0xB000 and len(blocks)<=8192,(n,t,len(chunks),foreground_block_count*8,len(blocks),len(art))
 stem=f'CTTZ{n}'+('-SN' if t>=2 else '-MD')
 data={f'artunc/{stem} Terrain.bin':art,f'artnem/{stem} Terrain.bin':nemesis_encode(art),f'map16/{stem}.bin':blocks[:foreground_block_count*8],f'map16/{stem} Full.bin':blocks,
       f'map128/{stem} Full.bin':b''.join(chunks).ljust(32768,b'\0'),
       f'map128/{stem}.bin':b''.join(c if i in foreground_chunk_ids else bytes(128) for i,c in enumerate(chunks)).ljust(32768,b'\0'),f'levels/{stem.lower()}.bin':layout(*planes,0x8000),
       f'levels/regions/{stem.lower()}.bin':layout([[0]*32 for _ in planes[0]],[[0]*32 for _ in planes[1]],0x9000)}
 for state,data_bytes in enumerate(bg_states):data[f'levels/{stem.lower()} Background {state}.bin']=bytes(chunk_remaps[1][c] for c in data_bytes)
 for i,side in enumerate(('Primary','Secondary')):data[f'collide/{stem} {side}.bin']=bytes(indices[i]).ljust(1024,b'\0')
 return data,dict(level=n,variant='SN' if t>=2 else 'MD',tiles=len(art)//32,blocks=foreground_block_count,editor_blocks=len(blocks)//8,chunks=len(chunks),bounds=list(bounds),source_tile_remap=tile_ids,source_chunk_remaps=chunk_remaps)
def main():
 assets={};report=[];indices=[];paths=[]
 for n in range(1,6):
  for t in (0,3):
   data,info=terrain(n,t);assets.update(data);report.append(info)
   for side in ('Primary','Secondary'):
    p=f'collide/CTTZ{n}-'+('MD' if t==0 else 'SN')+f' {side}.bin';paths.append(p);indices.append(data[p])
  for t,name in enumerate(('Morning','Day','Evening','Night')):
   a=entry('StagePalettes',n,t);assets[f'palette/Chaotix Techno Tower {n} {name}.bin']=ROM[a:a+128]
   label=('morning','day','sunset','night')[t];pass # Placement conversion is owned by import_aa_objects.py
 reserved=b''.join(p.read_bytes() for p in (ROOT/'collide').glob('*.bin') if p.name not in NAMES and p.stat().st_size<=2048)
 shapes=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 shared,converted,remap=merge([(ROOT/'collide'/n).read_bytes() for n in NAMES],shapes,indices,reserved)
 # Stage imported results separately until runtime integration is complete.
 out=ROOT/'exports/Chaotix Techno Tower/import';out.mkdir(parents=True,exist_ok=True)
 for p,b in zip(paths,converted):assets[p]=b
 for n,b in zip(NAMES,shared):assets['collide/'+n]=b
 for p,b in assets.items():
  target=out/p;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
 (out/'manifest.json').write_text(json.dumps(dict(levels=report,collision_remap=remap),indent=2)+'\n')
 print(json.dumps([dict(level=r['level'],variant=r['variant'],tiles=r['tiles'],blocks=r['blocks'],chunks=r['chunks']) for r in report]))
if __name__=='__main__':main()
