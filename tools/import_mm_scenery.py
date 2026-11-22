"""Explicit original MM(E0) native scenery extraction; normal builds use local assets."""
import json,struct
from pathlib import Path
from audit_marina_madness import ROOT,ROM,entry,ptr
from build_32x_sonic import nemesis
l=lambda p:struct.unpack_from('>I',ROM,p)[0]
def main():
 audit=json.loads((ROOT/'exports/Marina Madness/scenery-audit.json').read_text());assert audit['attraction']==4 and audit['stage_table_offset']==0xe0
 folder=ROOT/'artunc/MM Scenery';folder.mkdir(exist_ok=True);ram=bytearray();p=entry('off_9B52B4',1,0)
 while l(p)!=0xffffffff:ram.extend(nemesis(ROM[ptr(l(p)): ]));p+=4
 assert len(ram)==5952;source=dict(attraction=4,stage_table_offset=0xe0,stages=[],programs=audit['palette_programs'],ship_scripts=audit['ship_scripts'],animation_groups=[]);groups={};first={}
 source['transfer_program']=audit['temporary_transfer_controller']['program'];source['palette_dispatch']=audit['palette_controller']
 for v in audit['variants']:
  ids=[]
  for group in v['animations']:
   assert group['type']==0;key=json.dumps(group,sort_keys=True)
   if key not in groups:groups[key]=len(source['animation_groups']);source['animation_groups'].append(group)
   ids.append(groups[key]);pose=group['poses'][0];start=pose['source_offset']
   for tile in range(pose['bytes']//32):
    image=bytes(ram[start+tile*32:start+(tile+1)*32]);index=pose['destination']+tile
    if index in first:assert first[index]==image.hex()
    first[index]=image.hex()
  source['stages'].append(dict(level=v['level'],time=v['ordinal'],background=v['background'],foreground=v['bounds'],palette=v['palette'],program=v['palette_program'],animation_groups=ids))
 assert len(first)==48 and len(source['animation_groups'])==6
 source['atlas_bytes']=len(ram);(folder/'Animation Pixels.bin').write_bytes(ram);(folder/'mutable-first-tiles.json').write_text(json.dumps(dict(attraction=4,source_tiles=first),indent=2)+'\n');(folder/'source.json').write_text(json.dumps(source,separators=(',',':'))+'\n');print('ActualMMsource20variants,6groups,48mutabletiles,5952atlasbytes')
if __name__=='__main__':main()
