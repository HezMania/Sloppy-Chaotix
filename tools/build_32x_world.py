"""Resident World Entrance source art and exact dynamic RGB555 palette programs."""
import copy,inspect,json,re,struct,subprocess,types
from pathlib import Path
import build_32x_ssz as ss
from build_32x_cttz import encode_cttz,decode_cttz
from build_world_thumbnails import append_thumbnails,THUMB_SOURCES
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
COMPOUNDS=(0x9beb22,0x9beb2e,0x9beb3a,0x9beb42,0x9beb4a,0x9beb52,0x9beb5a,0x9beb62,0x9beb66,0x9beb6e,0x9beb76,0x9beb7e,0x9beb86,0x9beb8e,0x9beb9e,0x9bebae,0x9bebc6,0x9bebd6,0x9bebe6)
RING_SLOTS={96,97,98,99,106,107};ACTOR_SLOTS=set(range(160,176))|set(range(224,240))|{125,151};HUD_SLOTS=set(range(116,124))|set(range(240,256))
SLOTS=[i for i in range(1,256)if i not in RING_SLOTS|ACTOR_SLOTS|HUD_SLOTS]

def source_contract():
 source=json.loads((ROOT/'exports/World Entrance/sprites.json').read_text());audit=json.loads((ROOT/'exports/World Entrance/palette-program-audit.json').read_text());rom=(REF/'out/chaotix.32x').read_bytes();models=[];names={}
 def add(name,parts):names['WORLD_Frame_'+name]=len(models);models.append((parts,256));return len(models)-1
 def compound(bank,a):
  p=a-(0x880000 if a<0x900000 else 0x700000);out=[]
  for n in range(128):
   y,x,f,g=struct.unpack_from('>bbBB',rom,p+n*4);out.append([bank,f,x,y,g&7])
   if g&128:return list(reversed(out))
  raise ValueError(hex(a))
 # Keep unused original character pictures transparent; catcher previews
 # use the supplied Sonic artwork through protected actor palette indices.
 for bank,frames in((90,range(len(source['banks']['90']))),(88,range(3,8))):
  for frame in frames:source['banks'][str(bank)][frame]=dict(x=0,y=0,width=0,height=0,pixels='')
 for bank in range(88,95):
  for frame in range(len(source['banks'][str(bank)])):add(f'{bank}_{frame}',[[bank,frame,0,0,4 if bank==93 else 0]])
 for a in COMPOUNDS:
  bank=89 if a in(0x9beb22,0x9beb2e)else 94 if 0x9beb3a<=a<=0x9beb62 else 91 if 0x9beb66<=a<=0x9beb7e else 88
  parts=compound(bank,a);add(f'{a:X}',[p for p in parts if p[1]<len(source['banks'][str(p[0])])])
 # Bake the source palette-bank bit into immutable pixels; H/V still remain flags.
 for parts,scale in models:
  for part in parts:
   if part[4]&4:
    bank=part[0];new=bank+100
    if str(new)not in source['banks']:
     source['banks'][str(new)]=copy.deepcopy(source['banks'][str(bank)])
     for f in source['banks'][str(new)]:f['pixels']=bytes(v+128 if v else 0 for v in bytes.fromhex(f['pixels'])).hex()
    part[0]=new;part[4]&=3
 names.update(WORLD_Frame_Gate1C=names['WORLD_Frame_9BEB22'],WORLD_Frame_Gate20=names['WORLD_Frame_9BEB2E'],WORLD_Frame_Panel0=names['WORLD_Frame_88_0'])
 for i,(b,f)in enumerate(((93,0),(92,0),(92,1),(93,1),(93,2))):names[f'WORLD_Frame_Attraction{i}']=names[f'WORLD_Frame_{b}_{f}']
 for i,a in enumerate(COMPOUNDS[2:8]):names[f'WORLD_Frame_Digit{i+1}']=names[f'WORLD_Frame_{a:X}']
 for i,a in enumerate(COMPOUNDS[8:12]):names[f'WORLD_Frame_Claw{i}']=names[f'WORLD_Frame_{a:X}']
 from combi_art import frames as combi_frames
 source['banks']['1003']=combi_frames()
 preview=source['banks']['1003'][0]
 preview['pixels']=bytes(dict(zip((162,163,164,165,170,171),SLOTS[-4:]+[234,235])).get(v,v)for v in bytes.fromhex(preview['pixels'])).hex()
 for i in range(4):add(f'Prize{i}',[[1003,0,0,0,0]])
 source['banks']['1001']=[]
 for width in(32,48):
  frame=len(source['banks']['1001']);source['banks']['1001'].append(dict(x=0,y=-112,width=width,height=224,pixels=(bytes(width*224)).hex()));add(f'Panel{width}',[[1001,frame,0,0,0]])
 source['banks']['1002']=json.loads((ROOT/'exports/World Entrance/source-cord-phases.json').read_text())
 for i in range(7):add(f'Cord{i}',[[1002,i,0,0,0]])
 add('Flash',[])
 for i in range(6):add(f'CombiName{i}',[[1003,i+1,0,0,0]])
 return dict(source=source,palettes=[s['words']for s in audit['states']],models=models,names=names,scale_tables={},spring_table={},public_count=len(models),external_banks=(1003,)),audit

def compiler():
 text=inspect.getsource(ss.compile_bank)
 text=text.replace('def compile_bank(', 'def compile_world(')
 start=text.index(' def signature(n):');end=text.index('\n # Source components',start)
 text=text[:start]+' def signature(n):return tuple(p[n]^0x8000 for p in palettes)+tuple(n==i for i in(86,87,88,89,108,109,110))'+text[end:]
 text=text.replace('assert len(keys)<=95,len(keys)','assert len(keys)<=len(SLOTS),len(keys)')
 old="packed=encode_stream(raw_pixels);assert decode_stream(packed,len(raw_pixels))==raw_pixels"
 new="packed=bytes((4,THUMB_SOURCE_LOOKUP[bank,index],33,0))if(bank,index)in THUMB_SOURCE_LOOKUP else encode_stream(raw_pixels);assert packed[0]==4 or decode_stream(packed,len(raw_pixels))==raw_pixels"
 assert old in text;text=text.replace(old,new)
 text=text.replace('colors={k:i+1 for i,k in enumerate(keys)}','colors={k:SLOTS[i] for i,k in enumerate(keys)}')
 old="for t in range(20):struct.pack_into('>96H',bank,palette_base+t*192,*([0]+[k[t] for k in keys]+[0]*(95-len(keys))))"
 new="for t in range(20):struct.pack_into('>96H',bank,palette_base+t*192,*[next((k[t] for k in keys if colors[k]==slot),0)for slot in range(96)])"
 assert old in text;text=text.replace(old,new)
 scope=dict(ss.__dict__,SLOTS=SLOTS,THUMB_SOURCE_LOOKUP={v:i for i,v in enumerate(THUMB_SOURCES)},encode_stream=encode_cttz,decode_stream=decode_cttz);exec(compile(text,'<World-private-compiler>','exec'),scope);return scope['compile_world']

def main():
 contract,audit=source_contract();path=ROOT/'artunc/World Entrance Chaotix/Source.json';path.parent.mkdir(exist_ok=True);path.write_text(json.dumps(contract,separators=(',',':'))+'\n');report=compiler()(**contract,prefix='world',symbol='WORLD',header_bytes=64)
 # Compact immutable palette program: one10-byte record per exact signature,
 # rather than36 complete palette rows. The five independent clearbits select
 # original palette blocks; no color reduction or cartridge reads are involved.
 groups=audit['palette_ranges'];used={int(k):v for k,v in report['source_color_map'].items()if v};hardware={}
 for source,slot in used.items():hardware.setdefault(slot,source)
 states=audit['states'];p0=states[0]['words'];pu=states[1]['words'];pc=states[-1]['words'];bank=bytearray((OUT/'world-object-bank.bin').read_bytes()[:report['bank_bytes']]);thumbnail=append_thumbnails(bank,report,contract);program=len(bank)
 for slot,source in sorted(hardware.items()):
  mask=next((1<<i for i,(d,n)in enumerate(groups)if d<=source<d+n),0)
  bank.extend(struct.pack('>5H',slot,p0[source]^0x8000,pu[source]^0x8000,pc[source]^0x8000,mask))
 assert not set(hardware)&set(SLOTS[-4:])
 preview_palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes())
 for source,slot in zip((162,163,164,165,170,171),SLOTS[-4:]+[234,235]):
  color=preview_palette[source];bank.extend(struct.pack('>5H',slot,color,color,color,0))
 animation_program=len(bank);animation=json.loads((ROOT/'exports/World Entrance/cabinet-palette-programs.json').read_text())
 for group in animation:
  slot=report['source_color_map'][str(group['destination'])];bank.extend(struct.pack('>12H',slot,*[c^0x8000 for c,d in group['frames']],*([0]*(11-len(group['frames'])))))
 bank.extend(bytes((-len(bank))%4));state=len(bank);bank.extend(struct.pack('>4I',0xffffffff,animation_program,0xffffffff,thumbnail['body_palette_program']));kernel_offset=len(bank)
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/world-kernel.asm,32x/generated/world-kernel.bin,,32x/generated/world-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 listing=(OUT/'world-kernel.lst').read_text()
 def entry(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 kernel=bytearray((OUT/'world-kernel.bin').read_bytes());struct.pack_into('>I',kernel,entry('WorldThumbDirectInfo'),thumbnail['thumbnail_info']);struct.pack_into('>I',kernel,entry('WorldThumbInfoRelativeA'),thumbnail['thumbnail_info']);struct.pack_into('>I',kernel,entry('WorldThumbInfoRelativeB'),thumbnail['thumbnail_info']);struct.pack_into('>I',kernel,entry('WorldPanelInfoRelative'),thumbnail['thumbnail_info']);struct.pack_into('>I',kernel,entry('WorldBodyInfoRelative'),thumbnail['thumbnail_info']);struct.pack_into('>I',kernel,entry('WorldFlashInfoRelative'),thumbnail['thumbnail_info']);bank.extend(kernel);bank.extend(bytes((-len(bank))%4));used_bytes=len(bank);assert used_bytes<=64576
 struct.pack_into('>9I',bank,28,used_bytes,kernel_offset+entry('WorldBankInit'),kernel_offset+entry('WorldThumbnailRecord'),kernel_offset+entry('WorldPaletteUpdate'),0,program,kernel_offset+entry('WorldLZDecode'),state,kernel_offset+entry('WorldTransparentRestore'));struct.pack_into('>I',bank,24,len(hardware)+6)
 (OUT/'world-object-bank-packed.bin').write_bytes(bank);bank.extend(bytes(64576-len(bank)));(OUT/'world-object-bank.bin').write_bytes(bank)
 report.update(thumbnail);report.update(bank_bytes=used_bytes,kernel_bytes=len(kernel),kernel_offset=kernel_offset,palette_program=program,palette_records=len(hardware)+6,preview_static_palette_slots=SLOTS[-4:]+[234,235],palette_state_offset=state,animation_program=animation_program,animation_groups=animation,body_animation_groups=json.loads((ROOT/'exports/World Entrance/body-palette-programs.json').read_text()),mutable_ranges=[[state,4],[state+8,4]],palette_slots=sorted(hardware),protected_ring_slots=sorted(RING_SLOTS),protected_actor_slots=sorted(ACTOR_SLOTS),protected_hud_slots=sorted(HUD_SLOTS),cache_bytes=22528+64576-used_bytes,source_style_bit2_baked=True,source_assets_complete=True,runtime_verification='32x/generated/world-final-verification.json')
 assert not set(hardware)&(RING_SLOTS|ACTOR_SLOTS|HUD_SLOTS)
 with(OUT/'world-object-ids.asm').open('a')as f:f.write('WORLD_ThumbnailPhaseCount: equ 34\nWORLD_ThumbnailModelCount: equ 170\n')
 (OUT/'world-render-source.json').write_text(json.dumps(report,indent=2)+'\n');(OUT/'world-bank-layout.asm').write_text(f'WorldPackedBytes: equ {used_bytes}\nWorldTailCacheBytes: equ {64576-used_bytes}\n');print('World resident bank',used_bytes,'colors',len(hardware),'cache',report['cache_bytes']);return report
if __name__=='__main__':main()
