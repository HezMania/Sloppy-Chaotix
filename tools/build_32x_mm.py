"""Original Marina Madness bitmap bank; ordinary builds use editable local sources."""
import json,re,struct,subprocess,sys,types
from pathlib import Path
from build_32x_ssz import compile_bank,rle,unrle
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
COUNTS={'Unused':1,'140':5,'0E0':4,'15C':8,'1B0':4,'1BC':5,'1C0':1,'1B4':3,'Spark':3,'1DC':3,'234':2,'278':2,'27C':2,'148':2,'14C':2,'150':2,'154':2}
def import_source():
 source=json.loads((ROOT/'exports/Marina Madness/sprites.json').read_text())
 asm=(REF/'src/main.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes()
 def body(label):return asm.split('\n'+label+':',1)[1]
 def words(label):
  values=[]
  for line in body(label).splitlines():
   m=re.match(r'\s*dc.w\s+(.+)',line)
   if m:values.extend(int(v.strip().replace('$','0x'),0) for v in m[1].split(','))
   if len(values)>=32:return values[:32]
  raise ValueError(label)
 palettes=[]
 for act in range(1,6):
  labels=re.findall(r'^\s*dc.l\s+(\w+)',body(f'MarinaMadness{act}MarsPals'),re.M)[:4]
  for label in labels:
   target=re.search(r'^\s*dc.l\s+(\w+)',body(label),re.M)[1];palettes.append(words(target))
 def compound(bank,address):
  # Original command records are prepended, reversing component painter order.
  offset=address-(0x880000 if address<0x900000 else 0x700000);parts=[]
  for n in range(128):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,offset+n*4);parts.append((bank,frame,x,y,flags&3))
   if flags&128:return parts[::-1]
  raise ValueError(hex(address))
 def raw(bank,frame):return [(bank,frame,0,0,0)]
 names={};models=[]
 for kind,count in COUNTS.items():
  for pose in range(count):names[f'MM_Frame_{kind}_{pose}']=len(models);models.append(([],256))
 def model(kind,pose,parts,scale=256):models[names[f'MM_Frame_{kind}_{pose}']]=(parts,scale)
 bridge=compound(43,0x9d91a8);model('140',0,bridge)
 for i in range(4):model('0E0',i,raw(50,i));model('1B0',i,raw(31,i))
 for i,scale in enumerate((0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)):model('15C',i,compound(43,0x9d9300),scale)
 model('1C0',0,raw(31,4))
 for i in range(3):model('1B4',i,raw(32,i));model('Spark',i,raw(31,5+i))
 for i,a in enumerate((0x9d941c,0x9d9424,0x9d942c,0x9d9434,0x9d9440)):model('1BC',i,compound(33,a))
 for i,a in enumerate((0x8a4344,0x8a434c,0x8a4350)):model('1DC',i,compound(50,a))
 for i,a in enumerate((0x8a4680,0x8a4684)):model('278',i,compound(50,a))
 for i,a in enumerate((0x8a4796,0x8a479a)):model('27C',i,compound(50,a))
 for i in range(2):model('234',i,raw(36,21+i))
 for kind,first,flags in (('148',21,0),('14C',21,2),('150',23,0),('154',23,1)):
  for i in range(2):model(kind,i,[(36,first+i,0,0,flags)])
 parent={}
 for b,f,dx,dy,flags in bridge:
  image=source['banks'][str(b)][f];w=image['width']
  for j,v in enumerate(bytes.fromhex(image['pixels'])):
   if not v:continue
   x=image['x']+j%w;y=image['y']+j//w
   if flags&1:x=-x-1
   if flags&2:y=-y-1
   parent[dx+x,dy+y]=v
 virtual=[]
 for i in range(4):
  data=bytes(parent.get((-64+i*32+x,-18+y),0) for y in range(37) for x in range(32))
  virtual.append(dict(x=-16,y=-18,width=32,height=37,pixels=data.hex()));model('140',i+1,raw(1000,i))
 source['banks']['1000']=virtual
 # Keep the supplied common monitor body and original Chaotix size icon.
 _,_,sheet=png_pixels(ROOT/'artunc/Objects32X/Monitors.png',alpha=True)
 used={v for parts,_ in models for b,f,*_ in parts for v in bytes.fromhex(source['banks'][str(b)][f]['pixels'])}
 used.update(v for f in source['banks']['17'] for v in bytes.fromhex(f['pixels']))
 def color555(p):return sum(((v*31+127)//255)<<shift for v,shift in zip(p,(0,5,10)))
 fixed={color555(p):i for i,p in enumerate(source['palette']) if i and (i&127)<96}
 free=iter(i for i in range(128,224) if i not in used);pixels=[]
 for row in sheet[:32]:
  for r,g,b,a in row[:32]:
   if not a:pixels.append(0);continue
   key=color555((r,g,b))
   if key not in fixed:
    slot=next(free);source['palette'][slot]=[r,g,b];fixed[key]=slot
   pixels.append(fixed[key])
 source['banks']['1002']=[dict(x=-16,y=-17,width=32,height=32,pixels=bytes(pixels).hex())]
 names['MM_Frame_ShrinkIcon']=len(models);models.append(([(18,15,0,-4,0)],256))
 names['MM_Frame_ShrinkMonitor']=len(models);models.append(([(1002,0,0,0,0),(18,15,0,-4,0)],256))
 public_count=len(models);springs={}
 for kind in (0,2,3,4,5,8,10,16):
  ids=[]
  for pose in range(3):
   address=struct.unpack_from('>I',rom,0x2d9c1a+(kind*3+pose)*4)[0];ids.append(len(models));models.append((compound(17,address),256))
  springs[kind]=ids
 gradient=[]
 for address in (0x9d89c8,0x9d8a26):
  offset=address-0x700000;count=struct.unpack_from('>H',rom,offset)[0];gradient.append(list(struct.iter_unpack('>HH',rom[offset+2:offset+2+count*4])))
 backdrops=[[(compound(34,a),x,y) for a,x,y in ((0x9d944c,160,90),(0x9d9454,160,125),(0x9d945c,160,142),(0x9d9464,160,159))],[(compound(34,a),160,112)for a in(0x9d9474,0x9d947c,0x9d9484,0x9d948c)]]
 contract=dict(source=source,palettes=palettes,models=models,names=names,scale_tables={},spring_table=springs,public_count=public_count,gradient_bands=gradient,backdrop_layers=backdrops)
 target=ROOT/'artunc/MM Chaotix/Source.json';target.parent.mkdir(exist_ok=True);target.write_text(json.dumps(contract,separators=(',',':'))+'\n');return contract

def main():
 path=ROOT/'artunc/MM Chaotix/Source.json'
 contract=import_source() if '--import' in sys.argv or not path.exists() else json.loads(path.read_text())
 gradient=contract.pop('gradient_bands');backdrops=contract.pop('backdrop_layers')
 from button_art import apply as apply_buttons
 button_bank=apply_buttons(contract,'mm')
 # Only the new shared button views use the existing common LZ codecs;
 # all original MM streams retain their previous encoding.
 from signpost_art import encode_common,decode_common
 from build_32x_ssz import encode_stream
 button_pixels={bytes.fromhex(f['pixels'])for f in contract['source']['banks'][str(button_bank)]}
 def encode_mm(raw):return encode_common(raw)if bytes(raw)in button_pixels else encode_stream(raw)
 compiler=types.FunctionType(compile_bank.__code__,{**compile_bank.__globals__,'encode_stream':encode_mm,'decode_stream':decode_common},argdefs=compile_bank.__defaults__)
 from build_water_art import append_models
 water=append_models(contract)
 report=compiler(**contract,prefix='mm',symbol='MM',header_bytes=64,output_index_map={1:241,4:99,54:246},external_banks={2000,button_bank})
 # Reuse immutable common RGB555 entries only when every original MM time
 # palette agrees exactly. This reclaims duplicate CLUT entries, losslessly.
 initial=(OUT/'mm-object-bank.bin').read_bytes()
 shared_palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes())
 common_report=json.loads((OUT/'object-frame-report.json').read_text())
 immutable=set(common_report['palette_slots'])
 by_color={shared_palette[i]:i for i in immutable}
 aliases={}
 for i in range(1,report['colors']+1):
  values={struct.unpack_from('>H',initial,report['palette_base']+t*192+i*2)[0]for t in range(20)}
  if len(values)==1 and next(iter(values)) in by_color:aliases[i]=by_color[next(iter(values))]
 report=compiler(**contract,prefix='mm',symbol='MM',header_bytes=64,output_index_map=aliases,external_banks={2000,button_bank})
 report['output_index_map']=aliases
 first_water=report['models'][water['spawners'][0]][4][0][2]
 last_water=report['models'][water['numbers'][-1]][4][0][2]
 raw_bank=(OUT/'mm-object-bank.bin').read_bytes()
 water_source_start=report['pixel_base']+min(f['offset'] for name,f in report['frames'].items() if name.startswith('2000:'))
 headers=['MMWaterPaletteHeaders:']
 for primitive in report['primitives'][first_water:last_water+1]:
  at=report['pixel_base']+primitive[0];codec=raw_bank[at];assert codec in (1,2)
  count=4 if codec==2 else 16
  headers += [f' dc.w {at+1-water_source_start},{count}', ' dc.b '+','.join(str(v)for v in raw_bank[at+1:at+1+count])]
 headers += [' dc.w -1']
 (OUT/'water-palette-headers.asm').write_text('\n'.join(headers)+'\n')
 actor_slots=[int(re.search(r'CacheSlots: equ (\d+)',(OUT/(name+'-frames.asm')).read_text())[1])for name in('sonic','tails')]
 assert actor_slots==[4,4],('Water invalidation slot ownership changed',actor_slots)
 (OUT/'water-primitive-layout.asm').write_text(f'MMWaterShadeFirst: equ ${0x8000+first_water:04X}\nMMWaterShadeLast: equ ${0x8000+last_water:04X}\nMMWaterActorCacheSlots: equ {actor_slots[0]}\n')
 assert report['colors']<64,('MM backdrop slots collide with object colors',report['colors'])
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/mm-gradient-kernel.asm,32x/generated/mm-gradient-kernel.bin,,32x/generated/mm-gradient-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 bank=bytearray((OUT/'mm-object-bank.bin').read_bytes()[:report['bank_bytes']]);canvases=[];streams=[];metadata=[];lookups=[];decoded_lengths=[]
 water_start=report['pixel_base']+min(f['offset'] for name,f in report['frames'].items() if name.startswith('2000:'))
 external=bytes(bank[water_start:]);assert len(external)<=4224,len(external)
 del bank[water_start:]
 # The inactive native-mask memory owns water source art during MM gameplay.
 external_primitives=[]
 for i in range(report['primitive_count']):
  entry=report['primitive_base']+i*16;pointer=struct.unpack_from('>I',bank,entry)[0]
  if pointer>=water_start:
   offset=pointer-water_start;external_primitives.append((i,offset))
   struct.pack_into('>I',bank,entry,(offset-7808)&0xffffffff)

 for night,layers in enumerate(backdrops):
  canvas=bytearray(320*224);y=0
  for length,pattern in gradient[night]:
   for yy in range(y,min(224,y+length)):canvas[yy*320:(yy+1)*320]=bytes((pattern>>8,pattern&255))*160
   y+=length
  for parts,xx,yy in layers:
   for b,f,dx,dy,flags in parts:
    image=contract['source']['banks'][str(b)][f];width=image['width']
    for k,value in enumerate(bytes.fromhex(image['pixels'])):
     if not value:continue
     x=image['x']+k%width;y=image['y']+k//width
     if flags&1:x=-1-x
     if flags&2:y=-1-y
     x+=xx+dx;y+=yy+dy
     if 0<=x<320 and 0<=y<224:canvas[y*320+x]=value
  assert set(canvas)<=({0}|set(range(97,112)) if night else set(range(96,112))),('MM backdrop exceeds exact16color codec',night,set(canvas))
  canvases.append(bytes(canvas))
  mapped=bytes(0 if not v else 64+v-96 for v in canvas);rows=[];atlas=bytearray();row_offsets={}
  for y in range(224):
   row=mapped[y*320:(y+1)*320]
   if row==row[:2]*160:rows.append((row[0]<<8)|row[1])
   else:
    encoded=bytes(((a-64 if a else 0)<<4)|(b-64 if b else 0)for a,b in zip(row[::2],row[1::2])) if night else row
    if row not in row_offsets:
     row_offsets[row]=len(atlas);atlas.extend(encoded)
    rows.append(0x8000|row_offsets[row])
  raw=bytes(atlas)
  if not night:
   assert len(raw)<=35840,('MM day atlas exceeds the original background allocation',len(raw))
   for y,descriptor in enumerate(rows):
    restored=raw[descriptor&0x7FFF:(descriptor&0x7FFF)+320] if descriptor&0x8000 else bytes((descriptor>>8,descriptor&255))*160
    assert restored==mapped[y*320:(y+1)*320],('MM day atlas changed a source row',y)
  packed=rle(raw);assert unrle(packed,len(raw))==raw and len(packed)<=22528
  streams.append(packed);decoded_lengths.append(len(raw))
  metadata.append(len(bank));bank.extend(struct.pack('>224H',*rows))
 for night in range(2):
  lookups.append(len(bank));values=[0 if night and n==0 else 64+n for n in range(16)]
  bank.extend(struct.pack('>256H',*((values[n>>4]<<8)|values[n&15]for n in range(256))))
 kernel_offset=len(bank);kernel=(OUT/'mm-gradient-kernel.bin').read_bytes();bank.extend(kernel);bank.extend(bytes((-len(bank))%4))
 listing=(OUT/'mm-gradient-kernel.lst').read_text();draw_relative=int(re.search(r'^([0-9A-F]+)[^\n]*\bMMBackdropDraw:',listing,re.M)[1],16)
 descriptor=len(bank);bank.extend(bytes(32));decoded_offset=len(bank);runtime_used=decoded_offset+max(decoded_lengths);assert runtime_used+7168<=64576,(runtime_used,7168)
 stream_offsets=[]
 for stream in streams:stream_offsets.append(len(bank));bank.extend(stream);bank.extend(bytes((-len(bank))%4))
 # Chaotix sets VDP global priority bit $80; this renderer uses mode $01.
 # Flip palette priority bit15 to preserve its effective MD/32X composition.
 # Retaining the source bit unchanged would cover native level terrain.
 for t,palette in enumerate(contract['palettes']):
  for i in range(16):struct.pack_into('>H',bank,report['palette_base']+t*192+(64+i)*2,palette[i]^0x8000)
 shared_palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes())
 for t in range(20):
  for old,new in aliases.items():
   assert struct.unpack_from('>H',bank,report['palette_base']+t*192+old*2)[0]==shared_palette[new],('MM shared color changes source RGB555',t,old,new)
 from build_32x_water import plans
 # Plans are transition-only ROM data; the selected 1024-byte plan is copied
 # into reserved SDRAM before normal rendering. They may overlap decoded art.
 plan_offset=len(bank);bank.extend(plans(bank,report))
 external_offset=len(bank);bank.extend(external);bank.extend(bytes((-len(bank))%4))
 used=len(bank);assert used<=64576
 for i in range(2):struct.pack_into('>4I',bank,descriptor+i*16,stream_offsets[i],len(streams[i]),metadata[i],decoded_lengths[i])
 plan_patch=int(re.search(r'^([0-9A-F]+)[^\n]*\bMMWaterPlansOffset:',listing,re.M)[1],16)
 struct.pack_into('>I',bank,kernel_offset+plan_patch,plan_offset)
 ext_patch=int(re.search(r'^([0-9A-F]+)[^\n]*\bMMWaterExternalOffset:',listing,re.M)[1],16)
 struct.pack_into('>2I',bank,kernel_offset+ext_patch,external_offset,len(external))
 for i,offset in external_primitives:report['primitives'][i]=(external_offset+offset-report['pixel_base'],*report['primitives'][i][1:])
 for name,frame in report['frames'].items():
  if report['pixel_base']+frame['offset']>=water_start:frame['offset']=external_offset+report['pixel_base']+frame['offset']-water_start-report['pixel_base']
 report.update(water_external_offset=external_offset,water_external_bytes=len(external),water_source_sdram_offset=15232,water_workspace_sdram_offset=19456)
 struct.pack_into('>I',bank,28,used);struct.pack_into('>8I',bank,32,kernel_offset,descriptor,runtime_used,0,*lookups,decoded_offset,kernel_offset+draw_relative)
 bank.extend(bytes(64576-used));(OUT/'mm-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,runtime_used_bytes=runtime_used,decoded_backdrop_bytes=max(decoded_lengths),decoded_backdrop_variant_bytes=decoded_lengths,backdrop_codec=['deduplicated8bitrows','deduplicated4bitrows'],backdrop_pixels=[v.hex()for v in canvases],backdrop_layers=backdrops,backdrop_RLE_bytes=list(map(len,streams)),gradient_bands=gradient,gradient_palette_slots=list(range(64,80)),gradient_kernel_offset=kernel_offset,gradient_kernel_bytes=len(kernel))
 (OUT/'mm-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 (OUT/'mm-bank-layout.asm').write_text(f'MMPackedBytes: equ {used}\nMMTailCacheBytes: equ {64576-runtime_used}\nMMRuntimeBytes: equ {runtime_used}\n')
 # Physical placement is supplied by the native archive owner; keep builds editable.
 placement=ROOT/'artunc/MM Chaotix/BankROM.txt'
 if not placement.exists():placement.write_text('400000\n')
 bankrom=int(placement.read_text().strip(),16)
 with (OUT/'mm-bank-layout.asm').open('a') as f:f.write(f'MMBankROM: equ ${bankrom:06X}\n')
 return report
if __name__=='__main__':main()
