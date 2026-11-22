"""Build MM source-exact local palette, ship scripts and resident animation descriptors."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 folder=ROOT/'artunc/MM Scenery';source=json.loads((folder/'source.json').read_text());assert source['attraction']==4
 maps=json.loads((ROOT/'levels/mm-runtime-tile-remaps.json').read_text())['variants'];atlas=(folder/'Animation Pixels.bin').read_bytes();assert len(atlas)==5952
 low,high=atlas[:3072],atlas[3072:];assert len(high)==2880
 asm='; Generated original Marina Madness native scenery.\n';cache={}
 def data(prefix,raw):
  nonlocal asm
  key=(prefix,bytes(raw))
  if key in cache:return cache[key]
  label='MM_'+prefix+str(len(cache));path=f'artunc/MM Scenery/{label}.bin';(ROOT/path).write_bytes(raw);asm+=f'{label}: incbin "{path}"\n        even\n';cache[key]=label;return label
 lowlabel=data('AtlasLow',low);highlabel=data('AtlasHigh',high)
 asm+=f'MM_AtlasInfo: dc.l {lowlabel},{highlabel}\n        dc.w {len(low)},{len(high)}\n'
 programs={}
 for key,groups in source['programs'].items():
  label='MM_Cycles'+key;programs[key]=label;records=[]
  for group in groups:
   values=[v for pair in group['values'] for v in pair]+[group['ending'],0];records.append((group['destination'],data('PaletteFrames',struct.pack('>'+str(len(values))+'H',*values))))
  asm+=label+f': dc.w {len(records)}\n'
  for dest,pointer in records:asm+=f'        dc.w {dest}\n        dc.l {pointer}\n'
 asm+='MM_TransferPaletteProgram: dc.l '+programs[source['transfer_program']]+'\n'
 scripts={}
 for level,rows in source['ship_scripts'].items():
  blob=b''.join(struct.pack('>Hii',*row) for row in rows)+bytes.fromhex('FFFF');scripts[int(level)]=data('ShipScript',blob)
 remap={int(k):v for k,v in next(iter(maps.values())).items()}
 # Private mutable identities are stable across all stages/times.
 mutable={int(k):v for k,v in json.loads((folder/'mutable-first-tiles.json').read_text())['source_tiles'].items()}
 for mapping in maps.values():assert all(mapping[str(i)]==remap[i] for i in mutable)
 animation_labels=[];total_runs=0
 for g,group in enumerate(source['animation_groups']):
  poses=[]
  for pose_no,pose in enumerate(group['poses']):
   runs=[];pending=None
   for tile in range(pose['bytes']//32):
    source_offset=pose['source_offset']+tile*32;address=0xffff9000+source_offset if source_offset<3072 else 0xffffb000+source_offset-3072;destination=remap[pose['destination']+tile]*32
    if pending is not None and pending[0]+pending[2]==address and pending[1]+pending[2]==destination:pending[2]+=32
    else:
     if pending:runs.append(pending)
     pending=[address,destination,32]
   if pending:runs.append(pending)
   label=f'MM_Animation{g}_{pose_no}';poses.append(label);asm+=f'{label}: dc.w {pose["duration"]},{len(runs)}\n'
   for address,dest,size in runs:
    # These resident RAM addresses, byte counts and destinations are constant
    # for each pose. Store the exact seven VDP control writes once at build
    # time rather than rebuilding them during every animation DMA window.
    dma_source=(address&0xFFFFFF)>>1;words=size//2
    commands=[0x9300|(words&255),0x9400|(words>>8),0x9500|(dma_source&255),0x9600|((dma_source>>8)&255),0x9700|((dma_source>>16)&127),0x4000|(dest&0x3FFF),0x80|(dest>>14)]
    asm+='        dc.w '+','.join(f'${v:04X}' for v in commands)+'\n'
   total_runs+=len(runs)
  label=f'MM_Animation{g}';animation_labels.append(label);asm+=f'{label}: dc.w {len(poses)}\n        dc.l '+','.join(poses)+'\n'
 sets={}
 for stage in source['stages']:
  key=tuple(stage['animation_groups'])
  if key not in sets:
   label=f'MM_AnimationSet{len(sets)}';sets[key]=label;asm+=label+f': dc.w {len(key)}\n        dc.l '+','.join(animation_labels[i] for i in key)+'\n'
 assert len(sets)==2 and all(sets[tuple(stage['animation_groups'])]==f'MM_AnimationSet{0 if stage["level"]==1 else 1}' for stage in source['stages']), 'Native MM animation selector requires the original act1/acts2..5 lists'
 asm+='MM_SceneryRecords:\n'
 for stage in source['stages']:
  bg=stage['background'];fg=stage['foreground'];asm+=f'        dc.l {scripts[stage["level"]]},{sets[tuple(stage["animation_groups"])]}\n        dc.w '+','.join(map(str,bg[:2]+bg[4:]+fg[:2]))+f'\n        dc.l {programs[stage["program"]]},0\n'
 (ROOT/'_inc/MM Scenery Archive.asm').write_text(asm);report=dict(variants=20,animation_groups=len(animation_labels),animation_sets=len(sets),animation_poses=sum(len(g['poses']) for g in source['animation_groups']),dma_runs=total_runs,atlas_low_bytes=len(low),atlas_high_bytes=len(high),local_data_bytes=sum(len(k[1]) for k in cache));(folder/'build-report.json').write_text(json.dumps(report,indent=2)+'\n');print('MMscenery',report)
if __name__=='__main__':main()
