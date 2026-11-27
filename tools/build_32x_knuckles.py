"""Transition-loaded S3K actor bank; shares resident actor memory with a Tails partner.

ROM storage occupies initial scratch/cache bytes, never extra SDRAM. The boot
clear discards the scratch copy; immutable cartridge bytes remain load sources.
"""
import json,re,struct
from pathlib import Path
from build_32x_sonic import pack_sprite_pairs,nemesis
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
POSES=list(dict.fromkeys([*range(1,9),*range(33,37),*range(150,155),86,155,156,213,214,157,158,159,160,*range(206,210),*range(134,140),*range(192,197),202,203,204,*range(183,189),189,190,191,210,140,141,142,171,172,173,174,175,176]))

def build():
 source=json.loads((ROOT/'artunc/Players/Knuckles/Source.json').read_text())['frames']
 image=bytearray((OUT/'sh2.bin').read_bytes());listing=(OUT/'sh2.lst').read_text()
 def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 assert 'SonicPixelBits: equ 4' in (OUT/'sonic-frames.asm').read_text(),'Knuckles requires the four-bit actor unpacker'
 assert 'SonicCacheBytes: equ 6760' in (OUT/'sonic-frames.asm').read_text(),'Recheck actor cache ownership'
 assert label('BGPalette')-label('StageMaskSpace')==22528,'Recheck ROM scratch storage'
 # Group similarly sized poses into the same cache bucket. This retains all
 # poses and four hot IDs, while reserving a resident tail for compressed art.
 buckets=[[i for i in range(1,94)if i%4==g]for g in range(4)]
 order=sorted(POSES,key=lambda n:source[n]['width']*source[n]['height'],reverse=True)
 ids={};sizes=[]
 for bucket in buckets:
  group=order[:len(bucket)];del order[:len(bucket)]
  for n,i in zip(group,bucket):ids[n]=i
  sizes.append((max((source[n]['width']*source[n]['height']+4 for n in group),default=0)+3)&~3)
 assert not order
 offsets=[];at=0
 for size in sizes:offsets.append(at);at+=size
 assert at<=6760
 streams=[bytearray(),bytearray()];descriptors=bytearray(94*16)
 for n,i in ids.items():
  r=source[n];raw=bytes.fromhex(r['pixels']);data=pack_sprite_pairs(bytes((a<<4)|b for a,b in zip(raw[::2],raw[1::2])))
  bank=0 if len(streams[0])+len(data)<=len((OUT/'sonic-pixels.bin').read_bytes())else 1
  ptr=(label('SonicPixels')if bank==0 else label('SonicCache')+at)+len(streams[bank]);streams[bank].extend(data)
  assert r['width']*r['height']+4<=sizes[i%4]
  struct.pack_into('>IhhhhI',descriptors,i*16,ptr,r['x'],r['y'],r['width'],r['height'],0)
 assert at+len(streams[1])+3<=6760,'Knuckles art overlaps decoded pose cache'
 base=list(struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes()));palette=base[:]
 native=struct.unpack('>16H',(ROOT/'artunc/Players/Knuckles/Palette.bin').read_bytes())
 colors=[0x8000|(((v&14)*31+7)//14)|(((((v>>4)&14)*31+7)//14)<<5)|(((((v>>8)&14)*31+7)//14)<<10)for v in native]
 stable=set(json.loads((OUT/'object-frame-report.json').read_text())['palette_slots'])|set(range(116,124))|set(range(240,256))
 slots=iter([162,163,164,165,170,171]);indices=[0]
 for color in colors[1:]:
  if color in base:indices.append(min((i for i,v in enumerate(base)if v==color),key=lambda i:(i not in stable,i)))
  else:
   i=next(slots);indices.append(i);palette[i]=color
 changed={i for i,(a,b)in enumerate(zip(base,palette))if a!=b}
 common=set(json.loads((OUT/'object-frame-report.json').read_text())['palette_slots'])
 assert not changed&common,('Knuckles overwrites a shared object color',changed&common)
 pairs=b''.join(struct.pack('>H',indices[v>>4]<<8|indices[v&15])for v in range(256))
 # Use the supplied HUD sheet verbatim; do not synthesize missing lettering.
 from build_title_art import png_pixels
 width,height,sheet=png_pixels(ROOT/'artunc/Players/Knuckles/Life32X.png',alpha=True)
 assert (width,height)==(56,16)
 shared={int(k):v for k,v in json.loads((OUT/'water-shared-colors.json').read_text()).items()}
 tail_map=[0]+[shared.get(224+i,224+i)for i in range(1,16)]
 aliases={225:241,233:169,236:172,238:123}
 tail_map=[aliases.get(i,i)for i in tail_map]
 # These four Tails colors already exist exactly elsewhere in the shared CLUT.
 # Free their duplicate entries for HUD-only colors from the provided PNG.
 hud_only=set(aliases)
 needed={0x8000|((r*31+127)//255)|(((g*31+127)//255)<<5)|(((b*31+127)//255)<<10)for row in sheet for r,g,b,a in row if a}
 active=set(indices[1:])|set(tail_map[1:])|common|set(range(240,256))|set(range(116,124))
 missing=sorted(needed-{palette[i]for i in active})
 assert len(missing)<=len(hud_only)
 hud_only=set(sorted(hud_only)[:len(missing)])
 for slot,color in zip(sorted(hud_only),missing):palette[slot]=color
 active|=hud_only
 def hud_index(pixel):
  r,g,b,a=pixel
  if not a:return 0
  value=0x8000|((r*31+127)//255)|(((g*31+127)//255)<<5)|(((b*31+127)//255)<<10)
  return next(i for i in sorted(active,key=lambda i:(i not in set(range(240,256))|hud_only,i))if palette[i]==value)
 life=[bytes(hud_index(p)for p in row)for row in sheet]
 hud=b''.join(bytes(align)+row[:40]+bytes(4-align)for align in(0,1)for row in life)
 glyph=b''.join(row[x:x+8]for x in(40,48)for row in life[:8])
 pairs+=b''.join(struct.pack('>H',tail_map[v>>4]<<8|tail_map[v&15])for v in range(256))
 sign_palettes=json.loads((OUT/'signpost-palettes.json').read_text())['banks']
 from signpost_art import decode_common,encode_common
 sign_knuckles=(OUT/'signpost-knuckles.bin').read_bytes();remap={}
 for slot,color in list(sign_palettes['Knuckles'].items()):
  matches=[i for i in active if palette[i]==color]
  if matches:
   remap[int(slot)]=min(matches);del sign_palettes['Knuckles'][slot]
 if remap:
  raw=decode_common(sign_knuckles,48*32)
  packed=encode_common(bytes(remap.get(v,v)for v in raw))
  assert len(packed)<=len(sign_knuckles)
  sign_knuckles=packed+bytes(len(sign_knuckles)-len(packed))
 for slot,color in sign_palettes['Knuckles'].items():palette[int(slot)]=color
 changes=[('HudLifeExtra',bytes(128)),('KnucklesHud',hud),('KnucklesName',glyph),('SonicCacheOffsets',struct.pack('>4H',*offsets)),('SonicFrames',descriptors),('SonicPixels',streams[0]),('KnucklesOverflow',streams[1]),('BGPalette',struct.pack('>256H',*palette)),('SpritePairTables',pairs)]
 changes.append(('SignpostPortraits',sign_knuckles+(OUT/'signpost-tails.bin').read_bytes()))
 # Segment lists and their payload may be discontiguous in ROM. Each individual
 # segment is contiguous, and every destination remains in existing actor space.
 spaces=[[label('StageMaskSpace')-0x6000000,22528],[label('SonicCache')-0x6000000,6760],[label('TailsCache')-0x6000000,label('BBZWallMasks')-label('TailsCache')]]
 # Cartridge-only records may also occupy the zero padding beyond Legacy
 # Tower's 46,080-byte texture. No legacy pixel read enters this bank tail.
 spaces.append([label('BGTexture')-0x6000000+46080,label('HudOffsets')-label('BGTexture')-46080])
 used=[]
 def alloc(data):
  data=bytes(data);data+=bytes(-len(data)%4)
  for space in spaces:
   if len(data)<=space[1]:
    off=space[0];space[0]+=len(data);space[1]-=len(data);image[off:off+len(data)]=data;used.append((off,len(data)));return 0x02000000+0xA0000+off
  raise AssertionError(('Knuckles ROM scratch storage exhausted',len(data),spaces))
 # Split compressed pixels into transition-copy chunks to fit both ROM holes.
 from build_32x_water import plans
 mm_report=json.loads((OUT/'mm-render-source.json').read_text())
 water=plans((OUT/'mm-object-bank.bin').read_bytes(),mm_report,base=palette,actor_indices=indices[1:],tail_indices=[tail_map[i]for i in json.loads((OUT/'tails-used-colors.json').read_text())if i],hud_indices=hud_only,hud_fixed_indices=set(hud)|set(glyph)|set((OUT/'hud-labels.bin').read_bytes()[:7040])|set((OUT/'hud-glyphs.bin').read_bytes()[:3072]),idempotent_indices=set(indices[1:])|set(tail_map[i]for i in json.loads((OUT/'tails-used-colors.json').read_text())if i)|set((OUT/'object-pixels.bin').read_bytes()[:6656]),report_name='knuckles-water-palette-plans.json',common_indices=map(int,sign_palettes['Knuckles']))
 water_ptr=alloc(water)
 changes.append(('PlayerWaterPlans',struct.pack('>I',water_ptr)))
 records=[];restore=[]
 for name,data in changes:
  dest={'HudLifeExtra':label('HudGlyphPixels')+3328,'KnucklesHud':label('HudPixels')+7040,'KnucklesName':label('HudGlyphPixels')+3072,'KnucklesOverflow':label('SonicCache')+at}.get(name)
  if dest is None:dest=label(name)
  data=bytes(data);data+=bytes(-len(data)%4)
  for start in range(0,len(data),8192):
   block=data[start:start+8192];src=alloc(block)
   records.append((dest+start,src,len(block)//4))
   if name!='KnucklesOverflow':restore.append((dest+start,0x02000000+0xA0000+dest-0x6000000+start,len(block)//4))
 # Ordinary actor banks release Super's temporary common-object ownership.
 # Source words are the immutable original table, not live actor-gap pointers.
 for dest,count in ((label('ObjectModels')+28*4,2),(label('ObjectModels')+79*4,1),(label('ObjectPrimitives')+json.loads((OUT/'object-frame-report.json').read_text())['super_star_primitives'][0]*8,6)):
  row=(dest,0x02000000+0xA0000+dest-0x6000000,count)
  records.append(row);restore.append(row)
 def table(rows):return b''.join(struct.pack('>III',*row)for row in rows)+bytes(4)
 load=alloc(table(records));normal=alloc(table(restore))
 clone_lists={}
 for name in ('Mighty','Vector','Charmy','Espio'):
  portrait=(OUT/('signpost-'+name.lower()+'.bin')).read_bytes()
  clone_palette=base[:];local=dict(sign_palettes[name]);remap={}
  clone_hud=set((OUT/'hud-labels.bin').read_bytes()[:8448])|set((OUT/'hud-glyphs.bin').read_bytes()[:3200])
  source_shared={int(k):v for k,v in json.loads((OUT/'water-shared-colors.json').read_text()).items()}
  clone_active=common|clone_hud|{source_shared.get(160+i,160+i)for i in json.loads((OUT/'sonic-used-colors.json').read_text())if i}
  for slot,color in list(local.items()):
   matches=[i for i in clone_active if base[i]==color]
   if matches:remap[int(slot)]=min(matches);del local[slot]
  if remap:
   raw=decode_common(portrait,48*32);packed=encode_common(bytes(remap.get(v,v)for v in raw));assert len(packed)<=len(portrait)
   portrait=packed+bytes(len(portrait)-len(packed))
  art=portrait+(OUT/'signpost-tails.bin').read_bytes()
  src=alloc(art);rows=restore+[(label('SignpostPortraits'),src,len(art)//4)]
  for slot,color in local.items():clone_palette[int(slot)]=color
  pal=struct.pack('>256H',*clone_palette);rows.append((label('BGPalette'),alloc(pal),128))
  # Combi_LoadPalette immediately installs the shared party water plan.
  # Do not duplicate four obsolete solo water plans in cartridge scratch.
  clone_lists[name]=alloc(table(rows))
 (OUT/'sh2.bin').write_bytes(image)
 text=f'KnucklesBankList: equ ${load-0x02000000:06X}\nSonicBankList: equ ${normal-0x02000000:06X}\n'
 text+=''.join(f'Signpost{name}BankList: equ ${ptr-0x02000000:06X}\n'for name,ptr in clone_lists.items())
 text+=''.join(f'KnuxFrame_{n:02X}: equ {i}\n'for n,i in ids.items())
 (OUT/'knuckles-bank.asm').write_text(text)
 animations={'Walk':[7,8,1,2,3,4,5,6],'Run':[33,34,35,36],'Roll':[154,150,154,151,154,152,154,153],'Push':[206,207,208,209],'Idle':[86],'Balance':[157,158],'Look':[213,214],'Duck':[155,156],'Spin':[134,135,136,137,138,139],'Glide':[192],'Fall':[202,203],'Slide':[204],'Climb':[183,184,185,186,187,188],'Ledge':[189,190,191,210],'Hurt':[141],'Death':[171],'Burnt':[172],'Drown':[173],'Spring':[142],'Stop':[157,158,159,160],'Float':[174,175],'Air':[176,176,3,4]}
 names=['Walk','Run','Roll','Roll','Push','Idle','Balance','Look','Duck','Roll','Roll','Roll','Roll','Stop','Float','Float','Spring','Float','Roll','Roll','Float','Air','Burnt','Drown','Death','Hurt','Hurt','Hurt','Idle','Idle','Idle','Idle']
 asm='Knuckles_Animations:\n'+''.join('        dc.w Knuckles_Anim'+n+'-Knuckles_Animations\n'for n in names)
 asm+='Knuckles_AbilityAnimations:\n'+''.join('        dc.w Knuckles_Anim'+n+'-Knuckles_AbilityAnimations\n'for n in ['Idle','Glide','Fall','Slide','Climb','Ledge'])
 for n,frames in animations.items():asm+='Knuckles_Anim'+n+': dc.b '+','.join(map(str,[len(frames),*[ids[i]for i in frames]]))+'\n'
 asm+='        even\n';(OUT/'knuckles-animations.asm').write_text(asm)

 (OUT/'knuckles-bank.json').write_text(json.dumps(dict(source='Sonic 3 & Knuckles',poses=ids,palette_indices=indices,rgb555=colors,tails_palette_indices=tail_map,hud_palette_indices=sorted({v for row in life for v in row if v}),hud_source='artunc/Players/Knuckles/Life32X.png',hud_only_indices=sorted(hud_only),cache_sizes=sizes,decoded_cache_bytes=at,overflow_offset=at,paired_tails_bank_unchanged=True,rom_storage=used,rom_storage_free=spaces,additional_actor_art_sdram_bytes=0,player_bank_control_bytes=8,pixel_bytes=list(map(len,streams))),indent=2)+'\n')
 print('Knuckles:',len(ids),'poses,',list(map(len,streams)),'resident pixel bytes; no extra SDRAM')

if __name__=='__main__':build()
