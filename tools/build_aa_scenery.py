"""Compile editable AA native scenery. No reference files are used by builds."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 folder=ROOT/'artunc/AA Scenery';source=json.loads((folder/'source.json').read_text());manifest=ROOT/'levels/aa-import.json'
 if not manifest.exists():manifest=ROOT/'exports/Amazing Arena/import/manifest.json'
 imported=json.loads(manifest.read_text())['levels'];asm='; Generated original AA palette/animation data.\n';data_labels={};atlas_labels={};atlas_sizes={}
 def data(prefix,data):
  nonlocal asm
  key=(prefix,bytes(data))
  if key in data_labels:return data_labels[key]
  label=f'AA_{prefix}{len(data_labels)}';path=f'artunc/AA Scenery/{label}.bin';(ROOT/path).write_bytes(data);asm+=f'{label}: incbin "{path}"\n        even\n';data_labels[key]=label;return label
 programs={}
 for key,groups in source['programs'].items():
  assert len(groups)<=9
  records=[]
  for group in groups:
   values=[v for pair in group['values'] for v in pair]+[group['ending'],0]
   records.append((group['destination'],data('CycleFrames',struct.pack('>'+str(len(values))+'H',*values))))
  label=f'AA_Cycles{key}';programs[key]=label;asm+=label+f': dc.w {len(records)}\n'
  for dest,label in records:asm+=f'        dc.w {dest}\n        dc.l {label}\n'
 records=[];animsets={}
 for stage in source['stages']:
  n,t=stage['level'],stage['time'];variant='MD' if t<2 else 'SN';info=next(v for v in imported if v['level']==n and v['variant']==variant);ids={int(k):v for k,v in info['source_tile_remap'].items()}
  animation_key=(n,variant)
  if animation_key not in animsets:
   groups=[];pixels=bytearray();pixel_offsets={}
   for g,poses in enumerate(stage['animations']):
    pose_labels=[]
    for pose,payload in enumerate(poses):
     image=bytes.fromhex(payload['pixels']);runs=[];pending=bytearray();destination=None
     def flush():
      nonlocal destination,pending
      if not pending:return
      raw=bytes(pending)
      if raw not in pixel_offsets:pixel_offsets[raw]=len(pixels);pixels.extend(raw)
      assert len(raw)<=128 and not len(raw)%4
      runs.append((pixel_offsets[raw],destination,len(raw)));pending=bytearray();destination=None
     for tile in range(len(image)//32):
      old=payload['destination']+tile
      if old not in ids:flush();continue
      dest=ids[old]*32
      if pending and (destination+len(pending)!=dest or len(pending)==128):flush()
      if destination is None:destination=dest
      pending.extend(image[tile*32:tile*32+32])
     flush();label=f'AA_Anim{n}{variant}_{g}_{pose}';asm+=f'{label}: dc.w {payload["duration"]},{len(runs)}\n';pose_labels.append(label)
     for offset,dest,size in runs:asm+=f'        dc.l v_aa_animation_atlas+{offset}\n        dc.w {dest},{size}\n'
    label=f'AA_Anim{n}{variant}_{g}';groups.append(label);asm+=f'{label}: dc.w {len(poses)}\n        dc.l '+','.join(pose_labels)+'\n'
   label=f'AA_Animation{n}{variant}';animsets[animation_key]=label;asm+=label+': dc.l '+','.join(groups)+'\n'
   assert len(pixels)<=3072 and not len(pixels)%4,'AA native atlas exceeds 9000..9BFF'
   payload=data('AnimationAtlas',pixels);label=f'AA_Atlas{n}{variant}';atlas_labels[animation_key]=label;atlas_sizes[animation_key]=len(pixels)
   asm+=f'{label}: dc.w {len(pixels)}\n        dc.l {payload}\n'
  dark=data('DarkPalette',struct.pack('>64H',*stage['dark']));powered=data('PoweredPalette',struct.pack('>64H',*stage['powered']));areas=data('Areas',struct.pack('>H',len(stage['areas']))+b''.join(struct.pack('>4H',*area) for area in stage['areas']))
  records.append((stage,[powered,*[programs[p] for p in stage['programs']],areas,animsets[animation_key],dark]))
 asm+='AA_SceneryRecords:\n'
 for stage,labels in records:asm+='        dc.l '+','.join(labels)+'\n        dc.w '+','.join(map(str,stage['initial_bg']))+'\n'
 asm+='AA_AnimationAtlasSets: dc.l '+','.join(atlas_labels[n,variant] for n in range(1,6) for variant in ('MD','SN'))+'\n'
 (ROOT/'_inc/AA Scenery Archive.asm').write_text(asm)
 total=sum(len(key[1]) for key in data_labels if key[0]=='AnimationAtlas')
 report=dict(variants=len(records),palette_programs=len(programs),animation_sets=len(animsets),native_animation_pixel_bytes=total,max_resident_atlas_bytes=max(atlas_sizes.values()),atlas_sizes={f'{n}{variant}':size for (n,variant),size in atlas_sizes.items()});(folder/'build-report.json').write_text(json.dumps(report,indent=2)+'\n');print('AA scenery:',report)
if __name__=='__main__':main()
