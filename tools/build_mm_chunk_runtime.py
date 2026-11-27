"""Compile MM runtime chunk IDs with an optional primary-solid high-bit class.

Full editor assets retain S3K IDs. Only derived runtime layouts/chunks/rows are
renumbered. MM changes layouts during play, never chunk definitions. If edited
assets exceed either128-ID class, every act falls back to ordinary byte IDs.
"""
import json,struct
from pathlib import Path

def prepare(root):
 cases={}
 for n in range(1,6):
  for v in ('MD','SN'):
   stem=f'MM{n}-{v}';chunks=(root/f'map128/{stem} Full.bin').read_bytes();layout=(root/f'levels/{stem.lower()}.bin').read_bytes();primary=(root/f'collide/{stem} Primary.bin').read_bytes();needed={0}
   for side in (0,1):
    width=struct.unpack_from('>H',layout,side*2)[0];height=struct.unpack_from('>H',layout,4+side*2)[0]
    for y in range(height):
     p=struct.unpack_from('>H',layout,8+y*4+side*2)[0]&0xfff;needed.update(layout[p:p+width])
   solid={i for i in needed if any(w&0x1000 and primary[w&1023] for w, in struct.iter_unpack('>H',chunks[i*128:(i+1)*128]))}
   cases[stem]=dict(chunks=chunks,layout=layout,needed=needed,solid=solid)
 eligible=all(len(c['solid'])<=128 and len(c['needed']-c['solid'])<=128 for c in cases.values())
 report=dict(classified=eligible,variants={})
 for stem,c in cases.items():
  mapping={i:i for i in c['needed']}
  if eligible:
   noncolliding=sorted(c['needed']-c['solid']);assert noncolliding[0]==0
   mapping={i:j for j,i in enumerate(noncolliding)}
   mapping.update({i:128+j for j,i in enumerate(sorted(c['solid']))})
  chunks=bytearray(32768)
  for old,new in mapping.items():chunks[new*128:(new+1)*128]=c['chunks'][old*128:(old+1)*128]
  raw=c['layout'];layout=bytearray(raw)
  for side in (0,1):
   width=struct.unpack_from('>H',raw,side*2)[0];height=struct.unpack_from('>H',raw,4+side*2)[0]
   for y in range(height):
    p=struct.unpack_from('>H',raw,8+y*4+side*2)[0]&0xfff
    layout[p:p+width]=bytes(mapping[i] for i in raw[p:p+width])
  c.update(mapping=mapping,runtime_chunks=bytes(chunks),runtime_layout=bytes(layout))
  (root/f'artunc/{stem} Runtime Chunk Source.bin').write_bytes(chunks)
  report['variants'][stem]=dict(old_to_runtime=mapping,collision_chunks=len(c['solid']),decorative_chunks=len(c['needed']-c['solid']),highest_runtime_id=max(mapping.values()))
 report['ring_height_offsets_cached']=all(max(c['mapping'].values())<200 for c in cases.values())
 (root/'levels/mm-runtime-chunks.json').write_text(json.dumps(report,indent=2)+'\n')
 egg=report['variants']['MM5-MD'];egg_first=egg['decorative_chunks'];egg_count=egg['collision_chunks']
 egg_end=egg_first+egg_count if eligible else max(cases['MM5-MD']['mapping'].values())+1
 assert egg_end<=120,('Egg collision chunks overlap Mode2 slots atFF3C00',egg_end)
 (root/'_inc/MM Collision Flags.asm').write_text('; Generated runtime chunk classification; Full editor IDs are unchanged.\nMM_ChunkTopClassified: equ '+str(int(eligible))+'\nMM_RingHeightOffsetsCached: equ '+str(int(report['ring_height_offsets_cached']))+'\n'+f'; Egg-only collision copies occupy chunks{egg_first}..{egg_first+egg_count-1}; Mode2 starts at120.\nMM_EggCollisionFirst: equ {egg_first}\nMM_EggCollisionCount: equ {egg_count}\nMM_EggCollisionOffset: equ {128-egg_first}\n')
 return cases
