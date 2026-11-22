"""Resident original-shape Speed Slider sprites and exact Chaotix RGB555 sets."""
import json,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'

def rle(raw):
 out=bytearray();i=0
 while i<len(raw):
  n=1
  while n<128 and i+n<len(raw) and raw[i+n]==raw[i]:n+=1
  if n>=3:
   out.extend((n-1,raw[i]));i+=n;continue
  start=i;i+=n
  while i<len(raw) and i-start<128:
   n=1
   while n<3 and i+n<len(raw) and raw[i+n]==raw[i]:n+=1
   if n>=3:break
   i+=min(n,128-(i-start))
  out.append(0x80|(i-start-1));out.extend(raw[start:i])
 return bytes(out)
def unrle(raw,size):
 out=bytearray();p=0
 while len(out)<size:
  n=raw[p];p+=1
  if n&128:
   n=(n&127)+1;out.extend(raw[p:p+n]);p+=n
  else:
   n+=1;out.extend([raw[p]]*n);p+=1
 assert len(out)==size
 return bytes(out)

def encode_stream(raw):
 normal=b'\0'+rle(raw);colors=sorted(set(raw)|{0})
 if len(colors)<=16 and not len(raw)%2:
  indices={v:i for i,v in enumerate(colors)}
  pairs=bytes((indices[a]<<4)|indices[b] for a,b in zip(raw[::2],raw[1::2]))
  count=4 if len(colors)<=4 else 16
  packed=bytes((2 if count==4 else 1,))+bytes(colors+[0]*(count-len(colors)))+rle(pairs)
  if len(packed)<len(normal):return packed
 return normal

def decode_stream(raw,size):
 if raw[0]==0:return unrle(raw[1:],size)
 assert raw[0] in (1,2) and not size%2
 start=5 if raw[0]==2 else 17
 palette=raw[1:start];pairs=unrle(raw[start:],size//2)
 return bytes(palette[n] for pair in pairs for n in (pair>>4,pair&15))
def source_palettes(source,rom):
 def block(name):return source.split(name+':',1)[1].split('\n',1)[1]
 def pointer(name):return re.search(r'^\s*dc.l\s+(\w+)',block(name),re.M)[1]
 def words(name):
  b=block(name);values=[]
  for line in b.splitlines():
   m=re.match(r'\s*dc.w\s+(.+)',line)
   if m:values.extend(int(x.strip().replace('$','0x'),0) for x in m[1].split(','))
   if len(values)>=32:return values[:32]
  raise AssertionError(name)
 result=[]
 for level in range(1,6):
  labels=re.findall(r'^\s*dc.l\s+(\w+)',block(f'SpeedSlider{level}MarsPals'),re.M)[:4]
  result.extend(words(pointer(name)) for name in labels)
 return result

def main():
 cache=ROOT/'artunc/SSZ Chaotix/Source.json'
 if cache.exists() and '--import' not in sys.argv:return finish_ssz(json.loads(cache.read_text()))
 import math
 source=json.loads((ROOT/'exports/Speed Slider/sprites.json').read_text());asm=(REF/'src/main.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes()
 palettes=source_palettes(asm,rom)
 base=[0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255) for r,g,b in source['palette']]
 def signature(n):return tuple(0x8000|p[(n&127)-96] if 96<=n&127<128 else base[n] for p in palettes)
 def compound(bank,address):
  a=address-(0x880000 if address<0x900000 else 0x700000);parts=[]
  for i in range(128):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,a+i*4);parts.append((bank,frame,x,y,flags&3))
   if flags&128:return parts
  raise AssertionError(hex(address))
 def raw(bank,frame):return [(bank,frame,0,0,0)]
 models=[];names={};scales=[]
 def add(kind,pose,parts,scale=256):
  names[f'SSZ_Frame_{kind}_{pose}']=len(models);models.append((parts,scale));return len(models)-1
 counts={'008':1,'0C8':5,'0CC':2,'140':5,'144':3,'158':4,'178':6,'1E4':3,'258':3,'264':1,'268':6,'26C':4,'2C0':11,'2C4':2,'2C8':3,'2CC':3,'2D8':32,'2DC':1}
 for kind,count in counts.items():
  for pose in range(count):add(kind,pose,[])
 def setmodel(kind,pose,parts,scale=256):models[names[f'SSZ_Frame_{kind}_{pose}']]=(parts,scale)
 # RAW objects encode bank in oSprite.low and frame in var20.high. The
 # compound format below instead stores bank in var20.high, frame per piece.
 setmodel('008',0,raw(96,2))
 for i,a in enumerate((0x9d98e6,0x9d98ea,0x9d98ee,0x9d98f2,0x9d98f6)):setmodel('0C8',i,compound(21,a))
 for i in range(2):setmodel('0CC',i,raw(21,5+i))
 bridge=compound(96,0x9d91c0);setmodel('140',0,bridge)
 setmodel('144',0,compound(96,0x9d91d0))
 setmodel('144',1,raw(36,21));setmodel('144',2,raw(36,22))
 for i,a in enumerate((0x9d93ec,0x9d93f8,0x9d9404,0x9d9410)):setmodel('158',i,compound(42,a))
 setmodel('178',0,raw(96,1));setmodel('178',1,compound(102,0x89d13e));setmodel('178',2,compound(102,0x89d1ca));setmodel('178',3,raw(96,4));setmodel('178',4,compound(0,0x9d85b0))
 setmodel('1E4',0,raw(23,1));setmodel('1E4',1,raw(23,2));setmodel('1E4',2,raw(23,0))
 setmodel('258',0,compound(98,0x897eba));setmodel('258',1,compound(98,0x897f80));setmodel('258',2,compound(98,0x897f84))
 setmodel('264',0,compound(96,0x9d984a))
 for i,a in enumerate((0x9d8f2c,0x9d8f38,0x9d8f44,0x9d8f50,0x9d8f5c,0x9d8f24)):setmodel('268',i,compound(102,a))
 for i,a in enumerate((0x8a4044,0x8a4058,0x8a406c,0x8a4080)):setmodel('26C',i,compound(103,a))
 for i,a in enumerate((0x8a2664,0x8a2668,0x8a266c,0x8a2670,0x8a2674,0x8a2678,0x8a267c,0x8a2680,0x8a2684,0x8a2688,0x8a268c)):setmodel('2C0',i,compound(42,a))
 for i,a in enumerate((0x8a2770,0x8a2774)):setmodel('2C4',i,compound(42,a))
 for i,a in enumerate((0x8a29f4,0x8a29f8,0x8a29fc)):setmodel('2C8',i,compound(42,a))
 for i in range(3):setmodel('2CC',i,raw(42,14+i))
 for n,a in enumerate((0x9d9380,0x9d9388,0x9d9390,0x9d9398)):
  values=(0x66,0x75,0x88,0xa3,0xcc,0x111,0x199,0x333) if n<2 else (0x49,0x53,0x61,0x75,0x92,0xc3,0x124,0x249)
  for i,scale in enumerate(values):setmodel('2D8',n*8+i,compound(96,a),scale)
 setmodel('2DC',0,compound(99,0x9d93a0))
 # Fragment and polygon models derive directly from the original pixels.
 def composed(parts):
  result={}
  for bank,index,dx,dy,flags in parts:
   f=source['banks'][str(bank)][index];rawp=bytes.fromhex(f['pixels']);w=f['width']
   for j,v in enumerate(rawp):
    if not v:continue
    x=f['x']+j%w;y=f['y']+j//w
    if flags&1:x=-1-x
    if flags&2:y=-1-y
    result[dx+x,dy+y]=v
  return result
 virtual=[];parent=composed(bridge)
 for i in range(4):
  image=bytes(parent.get((-64+i*32+x,-16+y),0) for y in range(32) for x in range(32))
  virtual.append(dict(x=-16,y=-16,width=32,height=32,pixels=image.hex()))
  setmodel('140',i+1,raw(1000,i))
 # Mode3 emits command A: a four-vertex filled polygon in source color95.
 # $5F is a color, not a texture bank or a raw character-sprite frame.
 image=bytes([95])*(192*32)
 virtual.append(dict(x=-96,y=-16,width=192,height=32,pixels=image.hex()));source['banks']['1000']=virtual;setmodel('178',5,raw(1000,4))
 # Hidden scale models keep compressed art shared; no scaled pixel copies.
 public_count=len(models);scale_tables={}
 rod_scales=list(range(128,385,16));gate_scales=(256,512,1024,2048,4096,8192,16384,32768);ring_scales=(256,384,512,768,1024,2048,4096,16384)
 for kind,poses,values in [('1E4',(1,2),rod_scales),('258',(1,2),gate_scales),('2C4',(0,1),ring_scales)]:
  for pose in poses:
   base_id=names[f'SSZ_Frame_{kind}_{pose}'];ids=[]
   for scale in values:ids.append(len(models));models.append((models[base_id][0],scale))
   scale_tables[f'{kind}_{pose}']=dict(values=list(values),ids=ids)
 # Preserve each actually placed original Chaotix spring type and all 3 poses.
 spring_types=(0,4,5,8,16,18,19,20,21);spring_table={}
 table=0x2d9c1a
 for kind in spring_types:
  ids=[]
  for pose in range(3):
   a=struct.unpack_from('>I',rom,table+(kind*3+pose)*4)[0];ids.append(len(models));models.append((compound(17,a),256))
  spring_table[kind]=ids
 assert len(models)<=256,len(models)
 cache=ROOT/'artunc/SSZ Chaotix/Source.json'
 cache.parent.mkdir(exist_ok=True)
 contract=dict(source=source,palettes=palettes,models=models,names=names,scale_tables=scale_tables,spring_table=spring_table,public_count=public_count)
 cache.write_text(json.dumps(contract,separators=(',',':'))+'\n')
 return finish_ssz(contract)

def finish_ssz(contract):
 report=compile_bank(**contract,header_bytes=64)
 bank=bytearray((OUT/'ssz-object-bank.bin').read_bytes()[:report['bank_bytes']])
 mask_offset=len(bank);image=contract['source']['banks']['96'][2];pixels=bytes.fromhex(image['pixels'])
 # Two adjacent 128x64 scoped masks preserve the source 128x128 trigger region.
 for half in range(2):
  for y in range(64):
   for x in range(0,128,8):
    value=0
    for bit in range(8):
     xx=x+bit-64-image['x'];yy=half*64+y-64-image['y']
     if 0<=xx<image['width'] and 0<=yy<image['height'] and pixels[yy*image['width']+xx]:value|=1<<(7-bit)
    bank.append(value)
 used=len(bank);assert used<=64576,used
 struct.pack_into('>I',bank,28,used);struct.pack_into('>I',bank,44,mask_offset)
 bank.extend(bytes(64576-used));(OUT/'ssz-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,arch_mask_offset=mask_offset)
 (OUT/'ssz-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 (OUT/'ssz-bank-layout.asm').write_text(f'SSZPackedBytes: equ {used}\nSSZTailCacheBytes: equ {64576-used}\n')
 return report

def compile_bank(source,palettes,models,names,scale_tables,spring_table,public_count,prefix="ssz",symbol="SSZ",extra_source_colors=(),header_bytes=32,output_index_map=None,external_banks=()):
 import math
 base=[0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255) for r,g,b in source['palette']]
 def signature(n):return tuple(0x8000|p[(n&127)-96] if 96<=n&127<128 else base[n] for p in palettes)
 # Source components reference one immutable compressed primitive each.
 referenced=set()
 for parts,scale in models:
  for bank,index,dx,dy,flags in parts:
   if index==255:continue
   assert index<len(source['banks'][str(bank)]),(bank,index,parts)
   f=source['banks'][str(bank)][index];referenced.add((bank,index))
 keys=sorted({signature(v) for b,f in referenced if b not in external_banks for v in bytes.fromhex(source['banks'][str(b)][f]['pixels']) if v}|{signature(v) for v in extra_source_colors});assert len(keys)<=95,len(keys)
 colors={k:i+1 for i,k in enumerate(keys)};pixels=bytearray();images={};image_lookup={};source_frames={}
 for bank,index in sorted(referenced):
  f=source['banks'][str(bank)][index];raw_pixels=bytes.fromhex(f['pixels']) if bank in external_banks else bytes((output_index_map or {}).get(colors[signature(v)],colors[signature(v)]) if v else 0 for v in bytes.fromhex(f['pixels']))
  if not raw_pixels:continue
  key=(f['width'],f['height'],raw_pixels)
  if key not in image_lookup:
   pixels.extend(bytes((-len(pixels))%4));packed=encode_stream(raw_pixels);assert decode_stream(packed,len(raw_pixels))==raw_pixels
   image_lookup[key]=len(pixels);pixels.extend(packed)
  images[bank,index]=dict(**f,offset=image_lookup[key]);source_frames[f'{bank}:{index}']=dict(x=f['x'],y=f['y'],width=f['width'],height=f['height'],offset=image_lookup[key])
 # Empty original pivots and invalid prototype sprite IDs remain transparent.
 pixels.extend(bytes((-len(pixels))%4));empty_offset=len(pixels);pixels.extend(encode_stream(b'\0\0'))
 primitives=[];primitive_lookup={};records=[]
 def prim(bank,index,scale):
  f=images[bank,index];h=max(1,(f['height']*256+scale-1)//scale);key=(f['offset'],f['width'],f['height'],h,scale)
  if key not in primitive_lookup:primitive_lookup[key]=len(primitives);primitives.append(key)
  return primitive_lookup[key]
 empty=len(primitives);primitives.append((empty_offset,2,1,1,256))
 for model_id,(parts,scale) in enumerate(models):
  entries=[]
  for bank,index,dx,dy,flags in parts:
   if (bank,index) not in images:continue
   f=images[bank,index];x=dx+(-f['x']-f['width'] if flags&1 else f['x']);y=dy+(-f['y']-f['height'] if flags&2 else f['y'])
   top=math.ceil(y*256/scale);entries.append((x,top,prim(bank,index,scale),flags))
  if not entries:entries=[(0,0,empty,0)]
  x=min(p[0] for p in entries);y=min(p[1] for p in entries);w=max(p[0]+primitives[p[2]][1] for p in entries)-x;h=max(p[1]+primitives[p[2]][3] for p in entries)-y
  records.append((x,y,w,h,entries))
 # Cropping the bridge's actual pixels creates its four original 32px fragments.
 # Per-model row views avoid copying its compressed artwork.
 # Metadata pointers are relative to BGTexture and relocated by the slave.
 model_table=header_bytes;record_base=model_table+len(models)*4
 model_data=bytearray();offsets=[]
 for x,y,w,h,parts in records:
  offsets.append(record_base+len(model_data));model_data.extend(struct.pack('>6h',len(parts),x,y,w,h,0))
  for a,b,c,d in parts:model_data.extend(struct.pack('>hhHH',a,b,c|0x8000,d))
 primitive_base=(record_base+len(model_data)+3)&~3;palette_base=primitive_base+len(primitives)*16;pixel_base=(palette_base+20*192+3)&~3
 bank=bytearray(pixel_base);struct.pack_into('>8I',bank,0,model_table,primitive_base,palette_base,pixel_base,len(models),len(primitives),96,0)
 struct.pack_into('>'+str(len(offsets))+'I',bank,model_table,*offsets);bank[record_base:record_base+len(model_data)]=model_data
 for i,(offset,w,sh,dh,scale) in enumerate(primitives):struct.pack_into('>I6H',bank,primitive_base+i*16,pixel_base+offset,w,sh,w,dh,scale,0)
 for t in range(20):struct.pack_into('>96H',bank,palette_base+t*192,*([0]+[k[t] for k in keys]+[0]*(95-len(keys))))
 bank.extend(pixels);bank.extend(bytes((-len(bank))%4));assert len(bank)<=64576,('SSZ resident bank exceeds existing bank',len(bank),len(pixels),len(models),len(primitives));used=len(bank);struct.pack_into('>I',bank,28,used);bank.extend(bytes(64576-len(bank)))
 OUT.mkdir(exist_ok=True);(OUT/f'{prefix}-object-bank.bin').write_bytes(bank)
 (OUT/f'{prefix}-bank-layout.asm').write_text(f'{symbol}PackedBytes: equ {(used+3)&~3}\n{symbol}TailCacheBytes: equ {64576-((used+3)&~3)}\n')
 ids=''.join(f'{name}: equ {value}\n' for name,value in names.items())+f'{symbol}_Frame_Count: equ {public_count}\n';(OUT/f'{prefix}-object-ids.asm').write_text(ids)
 native=f'{symbol}ScaleModels:\n'
 for name,t in scale_tables.items():native+=f'{symbol}Scale_{name}: dc.b '+','.join(map(str,t['ids']))+'\n        even\n'
 native+=f'{symbol}SpringTypes: dc.b '+','.join(map(str,spring_table))+f'\n        even\n{symbol}SpringModels: dc.b '+','.join(str(v) for ids in spring_table.values() for v in ids)+'\n        even\n'
 (OUT/f'{prefix}-model-selectors.asm').write_text(native)
 report=dict(bank_bytes=used,pixel_bytes=len(pixels),colors=len(keys),model_count=len(models),primitive_count=len(primitives),public_models=names,scale_tables=scale_tables,spring_table=spring_table,frames=source_frames,models=records,primitives=primitives,pixel_base=pixel_base,palette_base=palette_base,primitive_base=primitive_base,model_table=model_table,source_color_map={str(v):colors.get(signature(v),0) for v in range(256)})
 (OUT/f'{prefix}-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 print('SSZ resident bank:',used,'bytes;',len(keys),'original colors;',len(models),'models;',len(pixels),'compressed pixel bytes')
 return report
if __name__=='__main__':main()
