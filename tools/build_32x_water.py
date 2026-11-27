"""Lossless dry/wet CLUT plans; no quantization or changes to source artwork."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
HUD=set(range(116,124))|set(range(240,256))
def plans(bank,report,*,base=None,actor_indices=None,report_name='water-palette-plans.json',tail_indices=None,hud_indices=(),hud_fixed_indices=None,idempotent_indices=(),common_indices=(),relocatable_indices=(),compact=False,tint_overrides=None,exclusive_wet_indices=()):
 exclusive_wet_indices=set(exclusive_wet_indices)
 tint_overrides=tint_overrides or {}
 def tint(i,value):return tint_overrides.get(i,value-((value>>2)&0x1ce7))
 base=list(struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes()))if base is None else list(base)
 hud=(HUD if hud_fixed_indices is None else set(hud_fixed_indices))|set(hud_indices)
 objects=json.loads((OUT/'object-frame-report.json').read_text());common=sorted(set(objects['palette_slots'])|set(common_indices))
 dry_only=set(objects.get('signpost',{}).get('dry_only_palette_slots',[]))-set(report.get('output_index_map',{}).values())
 assert objects['primitives'][7][0]==1280,'Resident wet ring range changed'
 ring_colors=set((OUT/'object-pixels.bin').read_bytes()[:1280])
 shared={int(k):v for k,v in json.loads((OUT/'water-shared-colors.json').read_text()).items()}
 sonic={shared.get(160+i,160+i) for i in json.loads((OUT/'sonic-used-colors.json').read_text())if i}
 tails={shared.get(224+i,224+i)for i in json.loads((OUT/'tails-used-colors.json').read_text())if i}
 if actor_indices is not None:
  sonic=set(actor_indices) # Tails remains resident for paired mode.
 if tail_indices is not None:tails=set(tail_indices)
 idempotent_indices=set(idempotent_indices)|sonic|tails|set((OUT/'object-pixels.bin').read_bytes()[:6656])
 water=json.loads((OUT/'water-art-source.json').read_text())['source_indices']
 world=sorted(set(water)|(set(range(1,report['colors']+1))-set(map(int,report.get('output_index_map',{1:241,4:99,54:246}))))|set(common)|sonic|tails|{241,99,246})
 output=bytearray();reports=[]
 for time in range(4):
  source=base[:];source[:96]=struct.unpack_from('>96H',bank,report['palette_base']+(4+time)*192)
  fixed_world=set(world)-hud-set(relocatable_indices)
  palette=[0]*256;reserved={0}|hud|set(range(64,96))|fixed_world;used=set(reserved)
  for i in {0}|hud|set(range(64,80))|fixed_world:palette[i]=source[i]
  for i in range(16):palette[80+i]=source[64+i]-((source[64+i]>>2)&0x1ce7)
  by_color={palette[i]:i for i in sorted(reserved)if i or not exclusive_wet_indices}
  free=iter(i for i in range(1,256)if i not in reserved)
  dry=bytearray(range(256));wet=bytearray(range(256))
  private=set()
  stable_colors={tint(i,source[i])for i in idempotent_indices}
  def allocate(color,preferred=None):
   if compact and color in stable_colors:
    safe=next((j for j in used if (j or not exclusive_wet_indices) and palette[j]==color and j not in world and j not in private),None)
    if safe is not None:return safe
    index=next((j for j in range(1,256)if j not in used and j not in reserved and j not in world),None)
    if index is not None:
     palette[index]=color;used.add(index);by_color[color]=index;return index
   if color not in by_color:
    try:
     index=preferred if preferred is not None and preferred not in used and preferred not in reserved else next(i for i in free if i not in used)
    except StopIteration:raise AssertionError(('Water CLUT exceeds 256 exact colors',time,len(by_color),sorted((hex(v),[j for j in used if palette[j]==v])for v in set(palette[j]for j in used)if sum(palette[j]==v for j in used)>1)))
    by_color[color]=index;palette[index]=color;used.add(index)
   return by_color[color]
  for i in world:dry[i]=i if i in fixed_world else allocate(source[i],i)
  for i in sorted(world,key=lambda i:(i not in idempotent_indices,i)) if compact else world:
   if i in exclusive_wet_indices:
    try:index=next(j for j in range(1,256) if j not in used and j not in reserved and j not in world)
    except StopIteration:raise AssertionError(("Private water CLUT exhausted",time,i,len(used)))
    used.add(index);private.add(index);palette[index]=tint(i,source[i]);wet[i]=index
    continue
   if i in dry_only:wet[i]=dry[i];continue
   color=tint(i,source[i])
   if color==source[i]:wet[i]=dry[i];continue
   if i in idempotent_indices:
    safe=[j for j in used if (j or not exclusive_wet_indices) and j not in private and palette[j]==color and (j not in world or j in dry_only or source[j]-((source[j]>>2)&0x1ce7)==source[j])]
    if safe:wet[i]=min(safe)
    else:
     try:index=next(j for j in (range(1,256) if compact else free) if j not in used and j not in reserved and (not compact or j not in world))
     except StopIteration:raise AssertionError(('Idempotent water CLUT exhausted',time,i,len(reserved),len(used),len(by_color),len(world),{hex(c):[j for j in reserved if palette[j]==c]for c in set(palette[j]for j in reserved)if sum(palette[j]==c for j in reserved)>1}))
     used.add(index);palette[index]=color;wet[i]=index;by_color[color]=index
   else:wet[i]=allocate(color)
  for i in idempotent_indices:assert wet[wet[i]]==wet[i],('Pretranslated sprite output is not stable',time,i,wet[i],wet[wet[i]],hex(source[i]),hex(palette[wet[i]]))
  for species in (sonic,tails):
   inverse={}
   for i in species:
    assert wet[i]not in inverse or inverse[wet[i]]==source[i],('Actor water colors cannot be reversed exactly',time,i)
    inverse[wet[i]]=source[i]
  for i in world:
   assert palette[dry[i]]==source[i]
   assert palette[wet[i]]==(source[i] if i in dry_only else tint(i,source[i]))
  for i in hud:assert palette[i]==base[i]
  for i in ring_colors|set(water):assert wet[wet[i]]==wet[i],('Wet rings require an idempotent output slot',time,i,wet[i])
  output.extend(struct.pack('>256H',*palette));output.extend(dry);output.extend(wet)
  reports.append(dict(time=time*2,occupied_entries=len(used),dry_map=list(dry),wet_map=list(wet),palette=palette))
 # Publish whole reports atomically. Palette generation rewrites this working
 # file for each profile; readers must never see a truncated intermediate JSON.
 report=OUT/report_name
 temporary=report.with_suffix(report.suffix+'.tmp')
 temporary.write_text(json.dumps(dict(exact_rgb555=True,world_indices=world,plans=reports),indent=2)+'\n')
 temporary.replace(report)
 return output
