"""Transition-only placeholder palettes and supplied resident life strips."""
import json,re,struct,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
NAMES=['Sonic','Tails','Knuckles','Mighty','Vector','Charmy','Espio']
def build():
 image=(OUT/'sh2.bin').read_bytes();listing=(OUT/'sh2.lst').read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 def raw(n,size):return image[lab(n)-0x6000000:lab(n)-0x6000000+size]
 original=list(struct.unpack('>256H',raw('BGPalette',512)));origpairs=raw('SpritePairTables',1024)
 knasm=(OUT/'knuckles-bank.asm').read_text()
 def knrows(name):
  at=int(re.search(name+r': equ \$([0-9A-F]+)',knasm)[1],16)-0xa0000;rows={}
  while True:
   d,s,n=struct.unpack_from('>III',image,at);at+=12
   if not d:break
   rows[d]=image[s-0x20a0000:s-0x20a0000+n*4]
  return rows
 kn=knrows('KnucklesBankList');knpal=list(struct.unpack('>256H',kn[lab('BGPalette')]));knpairs=kn[lab('SpritePairTables')]
 ca=(OUT/'combi-bank.asm').read_text();cb=(OUT/'combi-bank.bin').read_bytes()
 def comb(n,size):
  off=int(re.search('Combi_'+n+r': equ CombiBankData\+(\d+)',ca)[1]);return cb[off:off+size]
 kp=list(struct.unpack('>256H',comb('CloneKnucklesPalette',512)));ks=comb('CloneKnucklesPairs',512)
 source=json.loads((ROOT/'artunc/Players/PlaceholderPalettes/Palettes.json').read_text())
 colors={n:[0]+[0x8000|sum(((v*31+127)//255)<<s for v,s in zip(rgb,(0,5,10)))for rgb in d['rgb'][1:]] for n,d in source.items()}
 world_dynamic=set(json.loads((OUT/'world-render-source.json').read_text())['palette_slots'])
 objects=json.loads((OUT/'object-frame-report.json').read_text());common=set(objects['palette_slots']);dry_only=set(objects['signpost']['dry_only_palette_slots'])
 # Preserve all independently rendered HUD, original portraits, and World previews.
 hud=set((OUT/'hud-labels.bin').read_bytes())|set((OUT/'hud-glyphs.bin').read_bytes())
 fixed=common|hud|set(range(220,224))|{234,235}|set(json.loads((OUT/'signpost-palettes.json').read_text())['pool'])
 from life_icon_art import artwork
 life=artwork(ROOT,original,{i for i in fixed if original[i]==knpal[i]==kp[i] and i not in dry_only})
 hud_common=set((OUT/'hud-labels.bin').read_bytes()[:7040])|set((OUT/'hud-glyphs.bin').read_bytes()[:3072])
 mm=json.loads((OUT/'mm-render-source.json').read_text());bank=(OUT/'mm-object-bank.bin').read_bytes()
 from build_32x_water import plans
 data=bytearray();intern={};profiles=[];fixups=[];allocations=[]
 def reserve(size):
  off=len(data);data.extend(bytes(size));allocations.append((off,size));return off
 def add(b):
  b=bytes(b)
  if b in intern:return intern[b]
  off=len(data);allocations.append((off,len(b)));data.extend(b);data.extend(bytes(-len(data)%4));intern[b]=off;return off
 # Profile lists live in the native Combi region. Their payload occupies free ROM holes.
 tables=[];waterbases=[]
 for leader in range(7):
  for choice in range(8):
   follower=1 if not choice else (0 if choice==7 else choice)
   ids=(leader,follower);tags=(1,0)if leader==1 or (2 in ids and leader!=2)else(0,1)
   if not any(i>=3 for i in ids):tables.append(None);continue
   if 2 in ids:
    pal=(knpal if 1 in ids else kp)[:];pairs=bytearray(knpairs if 1 in ids else knpairs[:512]+ks)
    hudfixed=hud|set(kn.get(lab('HudPixels')+7040,b''))|set(kn.get(lab('HudGlyphPixels')+3072,b''))
   else:pal=original[:];pairs=bytearray(origpairs if 1 in ids else origpairs[:512]*2);hudfixed=hud
   basepal=pal[:];basepairs=bytes(pairs)
   hudfixed=set(hud_common)
   for species,tag in zip(ids,tags):
    if species>=3:continue
    if species==2:label_bytes=kn[lab('HudPixels')+7040];name_bytes=kn[lab('HudGlyphPixels')+3072]
    elif species==0 and 2 in ids:label_bytes=comb('CloneKnucklesLife',1408);name_bytes=comb('CloneKnucklesName',128)
    else:
     source_tag=1 if species==1 else 0
     label_bytes=raw('HudPixels',9856)[7040+source_tag*1408:8448+source_tag*1408]
     name_bytes=raw('HudGlyphPixels',3328)[3072+source_tag*128:3200+source_tag*128]
    hudfixed.update(label_bytes);hudfixed.update(name_bytes)
   life_segments=[]
   for species,tag in zip(ids,tags):
    if species<3:continue
    art=life[species]
    for slot,color in art['palette'].items():pal[slot]=color
    hudfixed=hudfixed|set(art['palette'])
    life_segments.extend([(lab('HudPixels')+7040+tag*1408,add(art['label']),352),(lab('HudGlyphPixels')+3072+tag*128,add(art['name'][:128]),32),(lab('HudGlyphPixels')+3328+tag*64,add(art['name'][128:]),16)])
   protected=set(hudfixed)|fixed|{0}
   for species,tag in zip(ids,tags):
    if species<3:protected.update(pairs[tag*512:(tag+1)*512])
   free=[i for i in list(range(160,176))+list(range(224,240))if i not in protected]
   actor=[]
   for species,tag in zip(ids,tags):
    if species<3:
     actor.append(set(pairs[tag*512:(tag+1)*512])-{0});continue
    mapping=[0]*16
    for i,color in enumerate(colors[NAMES[species]][1:],1):
     matches=[s for s in protected if s and s not in dry_only and s not in world_dynamic and pal[s]==color]
     if matches:slot=min(matches,key=lambda s:(s not in hudfixed,s))
     else:
      assert free,('No exclusive placeholder CLUT slots',ids,i,sorted(protected))
      slot=free.pop(0);pal[slot]=color;protected.add(slot)
     mapping[i]=slot
    pairs[tag*512:(tag+1)*512]=b''.join(struct.pack('>H',mapping[v>>4]<<8|mapping[v&15])for v in range(256))
    actor.append(set(mapping)-{0})
   clone_slots=set().union(*(a for species,a in zip(ids,actor)if species>=3))-common-hudfixed
   candidates=[]
   baseline={pal[i]for i in common|hudfixed|set().union(*(a for species,a in zip(ids,actor)if species<3))}
   existing={pal[i]for i in hudfixed}|{pal[i]-((pal[i]>>2)&0x1ce7)for i in common|set().union(*(a for species,a in zip(ids,actor)if species<3))}
   for slot in clone_slots:
    target=pal[slot]-((pal[slot]>>2)&0x1ce7)
    alternatives=sorted(existing,key=lambda v:sum((((v>>s)&31)-((target>>s)&31))**2 for s in(0,5,10)))
    for alt in alternatives:
     distance=sum((((alt>>s)&31)-((target>>s)&31))**2 for s in(0,5,10))
     if alt!=target:candidates.append((distance,slot,alt))
   overrides={}
   for attempt in range(len(candidates)+1):
    try:
     wet=plans(bank,mm,base=pal,actor_indices=actor[tags.index(0)],tail_indices=actor[tags.index(1)],hud_fixed_indices=hudfixed,relocatable_indices=(set(range(1,64))|set(range(96,256)))-set.union(*actor),compact=True,tint_overrides=overrides,report_name='clone-water-working.json')
     break
    except AssertionError as error:
     if not any(t in str(error)for t in('CLUT exceeds','CLUT exhausted')):raise
     for distance,slot,alt in sorted(candidates):
      if slot in overrides:continue
      # A partially submerged sprite's inverse must remain unambiguous.
      group=next(a for a in actor if slot in a)
      if any(overrides.get(j,pal[j]-((pal[j]>>2)&0x1ce7))==alt and pal[j]!=pal[slot]for j in group-{slot}):continue
      overrides[slot]=alt;break
     else:raise
   print('Planned',ids,'underwater approximations',len(overrides),flush=True)
   desc=[]
   for t in range(4):
    target=wet[t*1024:(t+1)*1024]
    exact=next(((off,tagged)for base,off,depth,tagged in waterbases if base==target),None)
    if exact is not None:desc.append(exact);continue
    options=[]
    for base,off,depth,tagged in waterbases:
     if depth>=16:continue
     patch=bytearray();j=0
     while j<1024:
      if target[j:j+2]==base[j:j+2]:j+=2;continue
      end=j+2
      while end<1024 and target[end:end+2]!=base[end:end+2]:end+=2
      if end-j>=6:patch.extend(struct.pack('>HH',j|0x8000,(end-j)//2)+target[j:end])
      else:
       for k in range(j,end,2):patch.extend(struct.pack('>H',k)+target[k:k+2])
      j=end
     patch.extend(b'\xff\xff');patch=bytes(patch)
     options.append((len(patch),off,depth,tagged,patch))
    if options and min(x[0]for x in options)<1000:
     size,base,depth,tagged,patch=min(options,key=lambda v:v[0])
     off=reserve(8);fixups.extend([(off,base,0x80000000 if tagged else 0),(off+4,add(patch),0)])
     depth+=1;tagged=True
    else:off=add(target);depth=0;tagged=False
    waterbases.append((target,off,depth,tagged));desc.append((off,tagged))
   palette_patch=b''.join(struct.pack('>HH',i*2,value)for i,value in enumerate(pal)if value!=basepal[i] or i in hudfixed)+b'\xff\xff'
   mappings=[bytes(pairs[tag*512+i*34]for i in range(16))for tag in(0,1)]
   table={'leader':leader,'choice':choice,'ids':ids,'tags':tags,'palette':add(palette_patch),'pairs':[add(m)for m in mappings],'water':desc,'actor_slots':[sorted(s)for s in actor],'wet_overrides':overrides}
   rows=reserve(52+12*len(life_segments));waterptr=reserve(4);watertable=reserve(16)
   for t,(off,tagged)in enumerate(desc):fixups.append((watertable+t*4,off,0x80000000 if tagged else 0))
   fixups.append((waterptr,watertable,0x80000000))
   segments=[(lab('BGPalette'),table['palette'],0xffffffff),(lab('SpritePairTables'),table['pairs'][0],0xfffffffe),(lab('SpritePairTables')+512,table['pairs'][1],0xfffffffe),(lab('PlayerWaterPlans'),waterptr,1)]+life_segments
   for j,(dest,off,count)in enumerate(segments):
    struct.pack_into('>III',data,rows+j*12,dest,0,count);fixups.append((rows+j*12+4,off,0))
   table['row_offset']=rows
   table['life_icons']=[NAMES[i] for i in ids if i>=3];table['hud_fixed_indices']=sorted(hudfixed);table['palette_values']=pal;table['pair_maps']=[list(m)for m in mappings];table['water_sha256']=[hashlib.sha256(wet[t*1024:(t+1)*1024]).hexdigest()for t in range(4)]
   tables.append(table);profiles.append(table)
 # Absolute relocations are resolved after first-fit packing into reserved ROM holes.
 spaces=[(0x3bdc10,0x23f0),(0x3ce000,0x5300)]
 # Reuse cartridge-only cache padding released by obsolete solo water plans.
 spaces += [(0xa0000+off,size) for off,size in json.loads((OUT/'knuckles-bank.json').read_text())['rom_storage_free'] if size]
 # Repack deduplicated atoms; retain each atom's complete extent.
 atoms=[(off,size,bytes(data[off:off+size]))for off,size in allocations]
 packed=[bytearray()for _ in spaces];address={};locations={}
 for off,size,b in sorted(atoms,key=lambda x:-x[1]):
  for k,(start,capacity)in enumerate(spaces):
   padded=(size+3)&~3
   if len(packed[k])+padded<=capacity:
    locations[off]=(k,len(packed[k]));address[off]=start+len(packed[k])+0x2000000;packed[k].extend(b);packed[k].extend(bytes(padded-size));break
  else:raise AssertionError(('Placeholder palette ROM holes full',sum(map(len,packed)),size,len(data)))
 def location(off):
  base=next(a for a,size in allocations if a<=off<a+size);k,at=locations[base];return k,at+off-base
 for off,target,flag in fixups:
  k,at=location(off);struct.pack_into('>I',packed[k],at,address[target]|flag)
 text='        cnop 0,4\nClonePaletteProfileTable:\n'
 for p in tables:text+=' dc.l '+('0'if p is None else f"${address[p['row_offset']]-0x2000000:08X}")+'\n'
 (OUT/'clone-palettes.asm').write_text(text)
 for i,b in enumerate(packed[:2]):(OUT/f'clone-palettes-{i}.bin').write_bytes(b)
 image=bytearray(image)
 for (start,capacity),b in zip(spaces[2:],packed[2:]):image[start-0xa0000:start-0xa0000+len(b)]=b
 (OUT/'sh2.bin').write_bytes(image)
 (OUT/'clone-palettes.json').write_text(json.dumps(dict(profiles=profiles,rgb555=colors,rom_payload_bytes=list(map(len,packed)),sdram_bytes=128,rom_storage=[dict(start=start,capacity=capacity,used=len(b))for(start,capacity),b in zip(spaces,packed)],source='artunc/Players/PlaceholderPalettes/Palettes.json'),indent=2)+'\n')
 print('Placeholder palettes:',len(profiles),'profiles;',list(map(len,packed)),'ROM bytes; 128 additional resident HUD bytes')
if __name__=='__main__':build()
