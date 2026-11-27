"""Transition-only secondary Sonic bank. Reuses immutable Sonic ROM pixels."""
import json,re,struct
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'32x/generated'
def build():
 image=(OUT/'sh2.bin').read_bytes(); listing=(OUT/'sh2.lst').read_text()
 @lru_cache(None)
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 def raw(n,size):return image[lab(n)-0x6000000:lab(n)-0x6000000+size]
 def rom(n,off=0):return 0x20a0000+lab(n)-0x6000000+off
 desc=[struct.unpack_from('>IhhhhI',raw('SonicFrames',94*16),i*16)for i in range(94)]
 active=[i for i,d in enumerate(desc)if d[3]and d[4]]
 # Reserve the decoder's fourteen native gait slots; pair large poses together.
 mapping=[s.split(':')[0]for s in (ROOT/'_maps/Sonic.asm').read_text().splitlines()if s.startswith('ptr_MS_')]
 gait=list(range(6,12))+list(range(30,34))+[mapping.index('ptr_MS_Push'+str(i))for i in range(1,5)]
 assert all(n in active for n in gait)
 slots=list(range(14,22))+list(range(46,54)); ids={}; sizes=[0]*4
 for n,s in zip(sorted(gait,key=lambda n:desc[n][3]*desc[n][4],reverse=True),sorted(slots,key=lambda s:(s%4,s))):
  ids[n]=s;sizes[s%4]=max(sizes[s%4],(desc[n][3]*desc[n][4]+7)&~3)
 free=[s for s in range(1,139)if s not in slots and s not in(89,90)]
 for n in sorted(set(active)-set(gait),key=lambda n:desc[n][3]*desc[n][4],reverse=True):
  size=(desc[n][3]*desc[n][4]+7)&~3
  s=min(free,key=lambda s:(max(0,size-sizes[s%4]),-sizes[s%4],s));free.remove(s);ids[n]=s;sizes[s%4]=max(sizes[s%4],size)
 offsets=[];at=0
 for size in sizes:offsets.append(at);at+=size
 assert at<=5264,(at,sizes)
 frames=bytearray(139*16)
 for n,s in ids.items():
  d=list(desc[n]);d[0]+=lab('TailsPixels')-lab('SonicPixels');struct.pack_into('>IhhhhI',frames,s*16,*d)
 frameids=bytearray(256);phases=bytearray([255]*256)
 for n,s in ids.items():frameids[n]=s
 for n in range(12,30):frameids[n]=ids[6+(n-12)%6]
 for n in range(34,46):frameids[n]=ids[30+(n-34)%4]
 for n in gait:phases[n]=slots.index(ids[n])
 data=bytearray();defs=[]
 def add(name,b):
  off=len(data);data.extend(b);data.extend(bytes(-len(data)%4));defs.append((name,off));return off
 def owned(dest,name,b):return dest,name,add(name,b), (len(b)+3)//4
 common=[owned(lab('TailFrameIDs'),'CloneNoTail',bytes(32)),owned(lab('TailsFrames'),'CloneFrames',frames),owned(lab('TailsCacheOffsets'),'CloneOffsets',struct.pack('>4H',*offsets))]
 pixels=len((OUT/'sonic-pixels.bin').read_bytes());assert pixels<=len((OUT/'tails-pixels.bin').read_bytes())
 direct=[(lab('HudGlyphPixels')+3200,rom('HudGlyphPixels',3072),32),(lab('TailsPixels'),rom('SonicPixels'),(pixels+3)//4),(lab('HudPixels')+8448,rom('HudPixels',7040),352)]
 normal=[(lab('HudGlyphPixels')+3200,rom('HudGlyphPixels',3200),32),(lab('TailsFrames'),rom('TailsFrames'),(lab('TailsPixels')-lab('TailsFrames'))//4),(lab('TailsPixels'),rom('TailsPixels'),(len((OUT/'tails-pixels.bin').read_bytes())+3)//4),(lab('TailsCacheOffsets'),rom('TailsCacheOffsets'),2),(lab('HudPixels')+8448,rom('HudPixels',8448),352)]
 sonicpair=raw('SpritePairTables',512);sonicpal=list(struct.unpack('>256H',raw('BGPalette',512)))
 asm=(OUT/'knuckles-bank.asm').read_text();listat=int(re.search(r'KnucklesBankList: equ \$([0-9A-F]+)',asm)[1],16)-0xa0000
 knuxpal=None;knuxpairs=None;knuxhud=b'';knuxname=b'';overflow=[]
 while True:
  dest,src,count=struct.unpack_from('>III',image,listat);listat+=12
  if not dest:break
  b=image[src-0x20a0000:src-0x20a0000+count*4]
  if lab('SonicCache')<=dest<lab('SonicCache')+6760:overflow.append((dest,src,count))
  if dest==lab('BGPalette'):knuxpal=list(struct.unpack('>256H',b))
  if dest==lab('SpritePairTables'):knuxpairs=b
  if dest==lab('HudPixels')+7040:knuxhud=b
  if dest==lab('HudGlyphPixels')+3072:knuxname=b
 assert knuxpal and knuxpairs
 used=set(knuxpairs[:512])|set(json.loads((OUT/'knuckles-bank.json').read_text())['hud_palette_indices'])|set((OUT/'hud-labels.bin').read_bytes()[:7040])|set((OUT/'hud-glyphs.bin').read_bytes())|set(json.loads((OUT/'object-frame-report.json').read_text())['palette_slots'])
 used.update((234,235)) # shared Sonic/Tails red shades used by catcher previews
 remap={0:0};free=iter(i for i in range(224,240)if i not in used)
 for index in set(sonicpair)-{0}:
  color=sonicpal[index];matches=[i for i in used if i and knuxpal[i]==color]
  if matches:remap[index]=matches[0]
  else:
   slot=next(free);knuxpal[slot]=color;remap[index]=slot;used.add(slot)
 knuxsonic=bytes(remap.get(v,v)for v in sonicpair)
 lists={'Normal':(normal,[]),'Sonic':(direct,common+[owned(lab('SpritePairTables')+512,'CloneSonicPairs',sonicpair)]),'Knuckles':(direct,common+[owned(lab('SpritePairTables')+512,'CloneKnucklesPairs',knuxsonic),owned(lab('BGPalette'),'CloneKnucklesPalette',struct.pack('>256H',*knuxpal))])}
 lists['Knuckles']=(lists['Knuckles'][0]+overflow,lists['Knuckles'][1])
 # A second Sonic portrait lives in the unused compressed secondary pixel tail.
 from signpost_art import decode_common,encode_common
 portrait=(OUT/'signpost-sonic.bin').read_bytes();tail=lab('TailsPixels')+((pixels+3)&~3)
 primitive=(OUT/'object-frames.asm').read_text();lines=primitive.splitlines();line=next(i for i,s in enumerate(lines)if 'SignpostPortraits+844+2' in s)
 # Count emitted primitive/model bytes to find its source pointer word.
 offset=0
 for s in lines[:line]:
  if 'dc.l' in s:offset+=4*len(s.split('dc.l')[1].split(','))
  elif 'dc.w' in s:offset+=2*len(s.split('dc.w')[1].split(','))
 ptr=lab('ObjectPrimitives')+offset
 for name,mapping in [('Sonic',{}),('Knuckles',remap)]:
  p=encode_common(bytes(mapping.get(v,v)for v in decode_common(portrait,48*32)))
  assert ((pixels+3)&~3)+len(p)<=len((OUT/'tails-pixels.bin').read_bytes())
  lists[name][1].extend([owned(tail,'Clone'+name+'Portrait',p),owned(ptr,'Clone'+name+'PortraitPointer',struct.pack('>I',tail+2))])
 normal.append((ptr,0x20a0000+ptr-0x6000000,1))
 lists['NormalKnuckles']=(normal+overflow,[])
 # Clone HUD uses the original Sonic colors, including in the Knuckles party.
 hud=raw('HudPixels',9856)[7040:8448]
 hudfixed=set(knuxhud)|set(knuxname)|set((OUT/'hud-labels.bin').read_bytes()[:7040])|set((OUT/'hud-glyphs.bin').read_bytes()[:3072])
 life_map={i:next((j for j in hudfixed if knuxpal[j]==sonicpal[i]),remap.get(i,i))for i in set(hud)}
 clonehud=bytes(life_map[v]for v in hud)
 lists['Knuckles'][1].append(owned(lab('HudPixels')+8448,'CloneKnucklesLife',clonehud))
 lists['Knuckles'][1].append(owned(lab('HudGlyphPixels')+3200,'CloneKnucklesName',bytes(life_map[v] for v in raw('HudGlyphPixels',3328)[3072:3200])))
 from build_32x_water import plans
 report=json.loads((OUT/'mm-render-source.json').read_text())
 wet=plans((OUT/'mm-object-bank.bin').read_bytes(),report,base=knuxpal,actor_indices=set(knuxpairs[:512])-{0},tail_indices={remap[sonicpair[i*17*2]]for i in json.loads((OUT/'sonic-used-colors.json').read_text())if i},hud_indices=json.loads((OUT/'knuckles-bank.json').read_text())['hud_only_indices'],hud_fixed_indices=hudfixed|set(clonehud),relocatable_indices=(set(range(1,64))|set(range(96,256)))-(set(knuxpairs[:512])|set(knuxsonic)),compact=True,report_name='combi-water-plans.json')
 wo=add('CloneWater',wet);po=add('CloneWaterPointer',bytes(4));lists['Knuckles'][1].append((lab('PlayerWaterPlans'),'CloneWaterPointer',po,1))
 add('CloneFrameIDs',frameids);add('CloneGaitPhase',phases)
 text='        cnop 0,4\nCombiBankData: incbin "32x/generated/combi-bank.bin"\n        even\n'
 # This metadata can live in the 68000 fixed RV0 window. SH2 copy sources
 # and pointers stored in SDRAM must use physical cartridge offsets.
 text+=' if CombiBankData>=$880000\nCombiBankPhysical: equ CombiBankData-$880000\n else\nCombiBankPhysical: equ CombiBankData\n endc\n'
 text+=''.join(f'Combi_{n}: equ CombiBankData+{o}\n'for n,o in defs)
 text+='CombiWaterPointerFix: equ CombiBankData+'+str(po)+'\n'
 # Pointer data needs assembler relocation; omit the four-byte placeholder at use.
 for name,(directs,ownedrows)in lists.items():
  text+=f'Combi{name}BankList:\n'
  for dest,src,count in directs:text+=f' dc.l ${dest:08X},${src:08X},{count}\n'
  for dest,n,off,count in ownedrows:
   src=f'CombiBankPhysical+{off}+$02000000'
   if n=='CloneWaterPointer':
    text+=' if CombiBankData>=$880000\n'
    text+=f' dc.l ${dest:08X},CombiWaterPointerValue-$880000+$02000000,{count}\n'
    text+=' else\n'
    text+=f' dc.l ${dest:08X},CombiWaterPointerValue+$02000000,{count}\n'
    text+=' endc\n'
   else:text+=f' dc.l ${dest:08X},{src},{count}\n'
  text+=' dc.l 0,0,0\n'
 text+='CombiWaterPointerValue: dc.l CombiBankPhysical+'+str(wo)+'+$02000000\n'
 (OUT/'combi-bank.bin').write_bytes(data);(OUT/'combi-bank.asm').write_text(text)
 (OUT/'combi-bank.json').write_text(json.dumps(dict(cache_bytes=at,cache_sizes=sizes,frame_ids=ids,pixel_bytes=pixels,metadata_bytes=len(data),palette_remap=remap),indent=2))
 print('Combi secondary Sonic:',at,'cache bytes;',len(data),'ROM metadata bytes')
if __name__=='__main__':build()
