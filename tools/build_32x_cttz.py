"""Original Chaotix Techno Tower's transition-loaded 32X sprite bank."""
import json, re, struct, subprocess, sys, types
from pathlib import Path
from build_32x_ssz import compile_bank, encode_stream, decode_stream
from build_title_art import png_pixels

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'
REF=ROOT.parent/'chaotix-master'
COUNTS={'008':1,'140':5,'020':4,'084':3,'088':1,'08C':3,'090':6,
 '0D8':1,'0E8':6,'0EC':3,'120':1,'124':1,'128':5,'130':4,'12C':3,
 '138':3,'13C':5,'144':1,'1CC':3,'1D0':1,'298':14,'29C':2,'2A8':10,
 '2AC':4,'2B0':4,'2B4':2,'2B8':1,'2BC':16,'148':2,'14C':2,'150':2,
 '154':2,'188':2,'17C':1,'010':8,'034':2,'ShrinkIcon':1,'ShrinkMonitor':1}

def lz4_encode(data):
 """Independent raw LZ4 block: exact bytes, bounded 16-bit backreferences."""
 data=bytes(data);out=bytearray();last={};anchor=pos=0
 def length(n):
  while n>=255:out.append(255);n-=255
  out.append(n)
 while pos+4<=len(data):
  key=data[pos:pos+4];previous=last.get(key);last[key]=pos
  if previous is None or pos-previous>65535:
   pos+=1;continue
  count=4
  while pos+count<len(data) and data[previous+count]==data[pos+count]:count+=1
  literals=pos-anchor;match=count-4
  out.append(min(15,literals)<<4|min(15,match))
  if literals>=15:length(literals-15)
  out.extend(data[anchor:pos]);out.extend(struct.pack('<H',pos-previous))
  if match>=15:length(match-15)
  end=pos+count
  for cursor in range(pos+1,end):
   if cursor+4<=len(data):last[data[cursor:cursor+4]]=cursor
  pos=anchor=end
 literals=len(data)-anchor
 if literals or not out:
  out.append(min(15,literals)<<4)
  if literals>=15:length(literals-15)
  out.extend(data[anchor:])
 return bytes(out)

def lz4_decode(data,size):
 data=bytes(data);out=bytearray();p=0
 def length(n):
  nonlocal p
  if n==15:
   while True:
    v=data[p];p+=1;n+=v
    if v!=255:break
  return n
 while len(out)<size:
  token=data[p];p+=1;literal=length(token>>4)
  out.extend(data[p:p+literal]);p+=literal
  if len(out)==size:break
  assert len(out)<size
  distance=data[p]|data[p+1]<<8;p+=2
  assert 0<distance<=len(out)
  count=length(token&15)+4
  assert len(out)+count<=size
  for _ in range(count):out.append(out[-distance])
 assert len(out)==size
 return bytes(out)

def encode_cttz(data):
 rle=encode_stream(data);lz=b'\x03'+lz4_encode(data)
 return lz if len(lz)<len(rle) else rle

def decode_cttz(data,size):
 return lz4_decode(data[1:],size) if data[0]==3 else decode_stream(data,size)

def import_source():
 source=json.loads((ROOT/'exports/Chaotix Techno Tower/sprites.json').read_text())
 asm=(REF/'src/main.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes()
 def body(label):return asm.split('\n'+label+':',1)[1]
 def words(label):
  result=[]
  for line in body(label).splitlines():
   m=re.match(r'\s*dc.w\s+(.+)',line)
   if m:result.extend(int(v.strip().replace('$','0x'),0)for v in m[1].split(','))
   if len(result)>=32:return result[:32]
  raise ValueError(label)
 palettes=[]
 for act in range(1,6):
  for label in re.findall(r'^\s*dc.l\s+(\w+)',body(f'TechnoTower{act}MarsPals'),re.M)[:4]:
   target=re.search(r'^\s*dc.l\s+(\w+)',body(label),re.M)[1]
   palettes.append(words(target))
 def compound(bank,address):
  offset=address-(0x880000 if address<0x900000 else 0x700000);parts=[]
  for n in range(128):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,offset+n*4)
   parts.append((bank,frame,x,y,flags&3))
   if flags&128:return parts[::-1]
  raise ValueError(hex(address))
 def raw(bank,frame):return [(bank,frame,0,0,0)]
 names={};models=[]
 for kind,count in COUNTS.items():
  for pose in range(count):names[f'CTTZ_Frame_{kind}_{pose}']=len(models);models.append(([],256))
 def model(kind,pose,parts):models[names[f'CTTZ_Frame_{kind}_{pose}']]=(parts,256)
 model('008',0,raw(40,45));bridge=compound(40,0x9d9188);model('140',0,bridge)
 for pose in range(4):model('020',pose,raw(40,18+pose))
 groups={
  '084':(40,[0x899248,0x899250,0x899258]),'088':(40,[0x897e82]),
  '08C':(40,[0x9d9294,0x9d929c,0x9d92a8]),
  '090':(40,[0x9d92b8,0x9d92c0,0x9d92cc,0x9d92dc,0x9d92e4,0x9d92f0]),
  '0D8':(40,[0x8a2286]),
  '0E8':(45,[0x9d93a4,0x9d93ac,0x9d93b4,0x9d93c4,0x9d93d0,0x9d93e0]),
  '0EC':(45,[0x89ca84,0x89ca90,0x89ca9c]),
  '120':(40,[0x89948c]),'124':(40,[0x899490]),
  '128':(40,[0x9d97fa,0x9d9802,0x9d980a,0x9d9812,0x9d97fa]),
  '130':(40,[0x89a1b6,0x89a1ce,0x89a1ee,0x89a216]),
  '12C':(40,[0x899ee8,0x899efc,0x899f18]),
  '138':(40,[0x899be6,0x899bea,0x899bee]),
  '13C':(40,[0x899dbc,0x899dc0,0x899dc4,0x899dc8,0x899dcc]),
  '144':(40,[0x9d9198]),'1CC':(40,[0x89a3ce,0x89a3d6,0x89a3de]),
  '1D0':(40,[0x9d981a]),
  '298':(45,[0x9d95e4,0x9d95e8,0x9d95ec,0x9d95f0,0x9d95f4,0x9d95f8,
    0x9d9600,0x9d9608,0x9d9610,0x9d9618,0x9d9620,0x9d9628,0x9d9630,0x9d9638]),
  '2A8':(45,[0x9d9540,0x9d954c,0x9d9558,0x9d9564,0x9d9574,
    0x9d9584,0x9d9594,0x9d95a4,0x9d95b4,0x9d95c4]),
  '2AC':(45,[0x9d95d4,0x9d95d8,0x9d95dc,0x9d95e0]),
  '2B0':(45,[0x9d94a0,0x9d94a8,0x9d94b0,0x9d94c4]),
  '2B4':(45,[0x9d94d8,0x9d94dc]),'2B8':(45,[0x9d94e0]),
  '2BC':(45,[0x9d94e0,0x9d94e4,0x9d94ec,0x9d94f0,0x9d94f8,0x9d94fc,
    0x9d9504,0x9d9508,0x9d9510,0x9d9514,0x9d951c,0x9d9520,
    0x9d9528,0x9d952c,0x9d9534,0x9d9538]),
  '188':(40,[0x89c68a,0x89c692]),'17C':(45,[0x89cd36])}
 for kind,(bank,addresses)in groups.items():
  assert len(addresses)==COUNTS[kind]
  for pose,address in enumerate(addresses):model(kind,pose,compound(bank,address))
 for pose in range(2):model('29C',pose,raw(45,33+pose));model('034',pose,raw(45,40+pose))
 for pose,frame in enumerate((0,2,8,9,10,11,12,13)):model('010',pose,raw(28,frame))
 for kind,frame,flags in(('148',21,0),('14C',21,2),('150',23,0),('154',23,1)):
  for pose in range(2):model(kind,pose,[(36,frame+pose,0,0,flags)])
 # Four original bridge pieces are disjoint row views of its full image.
 parent={}
 for b,f,dx,dy,flags in bridge:
  image=source['banks'][str(b)][f];width=image['width']
  for k,value in enumerate(bytes.fromhex(image['pixels'])):
   if not value:continue
   x=image['x']+k%width;y=image['y']+k//width
   if flags&1:x=-x-1
   if flags&2:y=-y-1
   parent[dx+x,dy+y]=value
 x0=min(x for x,y in parent);y0=min(y for x,y in parent)
 x1=max(x for x,y in parent)+1;y1=max(y for x,y in parent)+1
 assert x1-x0==128,(x0,y0,x1,y1)
 source['banks']['1000']=[]
 for piece in range(4):
  pixels=bytes(parent.get((x0+piece*32+x,y0+y),0)for y in range(y1-y0)for x in range(32))
  source['banks']['1000'].append(dict(x=-16,y=y0,width=32,height=y1-y0,pixels=pixels.hex()))
  model('140',piece+1,raw(1000,piece))
 # Existing common monitor body plus the original Chaotix shrink icon.
 _,_,sheet=png_pixels(ROOT/'artunc/Objects32X/Monitors.png',alpha=True)
 for name,model_id in names.items():
  for b,f,*_ in models[model_id][0]:
   assert f==255 or f<len(source['banks'][str(b)]),(name,b,f,len(source['banks'][str(b)]))
 used={v for parts,_ in models for b,f,*_ in parts if f!=255 for v in bytes.fromhex(source['banks'][str(b)][f]['pixels'])}
 used.update(v for f in source['banks']['17']for v in bytes.fromhex(f['pixels']))
 def color555(p):return sum(((v*31+127)//255)<<shift for v,shift in zip(p,(0,5,10)))
 fixed={color555(p):i for i,p in enumerate(source['palette'])if i and(i&127)<96}
 free=iter(i for i in range(128,224)if i not in used);pixels=[]
 for row in sheet[:32]:
  for rr,gg,bb,aa in row[:32]:
   if not aa:pixels.append(0);continue
   key=color555((rr,gg,bb))
   if key not in fixed:
    slot=next(free);source['palette'][slot]=[rr,gg,bb];fixed[key]=slot
   pixels.append(fixed[key])
 source['banks']['1002']=[dict(x=-16,y=-17,width=32,height=32,pixels=bytes(pixels).hex())]
 model('ShrinkIcon',0,[(18,15,0,-4,0)])
 model('ShrinkMonitor',0,[(1002,0,0,0,0),(18,15,0,-4,0)])
 # Preserve the original triggered bridge's four disjoint 32px strips.
 triggered=compound(40,0x9d9198);parent={}
 for b,f,dx,dy,flags in triggered:
  image=source['banks'][str(b)][f];width=image['width']
  for k,value in enumerate(bytes.fromhex(image['pixels'])):
   if not value:continue
   x=image['x']+k%width;y=image['y']+k//width
   if flags&1:x=-x-1
   if flags&2:y=-y-1
   parent[dx+x,dy+y]=value
 bounds=[min(x for x,y in parent),min(y for x,y in parent),max(x for x,y in parent)+1,max(y for x,y in parent)+1]
 assert bounds[2]-bounds[0]==128,bounds
 source['banks']['1001']=[]
 for piece in range(4):
  pixels=bytes(parent.get((bounds[0]+piece*32+x,bounds[1]+y),0)for y in range(bounds[3]-bounds[1])for x in range(32))
  source['banks']['1001'].append(dict(x=-16,y=bounds[1],width=32,height=bounds[3]-bounds[1],pixels=pixels.hex()))
  names[f'CTTZ_Frame_144_{piece+1}']=len(models);models.append((raw(1001,piece),256))
 for pose,address in enumerate((0x89ce52,0x89ce56)):
  names[f'CTTZ_Frame_180_{pose}']=len(models);models.append((compound(45,address),256))
 public_count=len(models);springs={}
 for kind in range(24):
  ids=[]
  for pose in range(3):
   address=struct.unpack_from('>I',rom,0x2d9c1a+(kind*3+pose)*4)[0]
   ids.append(len(models));models.append((compound(17,address),256))
  springs[kind]=ids
 ordinary_count=len(models);private_gates=[]
 for kind,count in (('08C',3),('090',6)):
  for pose in range(count):
   original=names[f'CTTZ_Frame_{kind}_{pose}'];indices=[original]
   for scale in (0x124,0x155,0x199,0x200,0x2aa,0x400,0x800):
    indices.append(len(models));models.append((models[original][0],scale))
   private_gates.extend(indices)
 contract=dict(source=source,palettes=palettes,models=models,names=names,
  scale_tables={},spring_table=springs,public_count=public_count,
  runtime=dict(bridge_bounds=[x0,y0,x1,y1],triggered_bridge_bounds=bounds,ordinary_count=ordinary_count,private_gate_indices=private_gates,d8_source=[40,34],d8_inverse_scales=list(range(256,497,2))))
 target=ROOT/'artunc/CTTZ Chaotix/Source.json';target.parent.mkdir(exist_ok=True)
 target.write_text(json.dumps(contract,separators=(',',':'))+'\n')
 return contract

def main():
 path=ROOT/'artunc/CTTZ Chaotix/Source.json'
 contract=import_source()if '--import'in sys.argv or not path.exists()else json.loads(path.read_text())
 runtime=contract.pop('runtime')
 # Mutable model/primitive metadata only; decoded image cache keys remain immutable.
 contract['source']['banks']['1009']=[dict(x=0,y=0,width=2,height=1,pixels='0000')]
 contract['models'].append(([(1009,0,0,0,0)],256))
 # A private function scope keeps the legacy stage codecs untouched.
 compiler=types.FunctionType(compile_bank.__code__,{**compile_bank.__globals__,
  'encode_stream':encode_cttz,'decode_stream':decode_cttz},argdefs=compile_bank.__defaults__)
 from button_art import apply as apply_buttons
 button_bank=apply_buttons(contract,'cttz')
 report=compiler(**contract,external_banks={button_bank},prefix='cttz',symbol='CTTZ',header_bytes=64)
 selectors=OUT/'cttz-model-selectors.asm';lines=[]
 for line in selectors.read_text().splitlines():
  if 'dc.b' in line and len(line)>220:
   prefix,values=line.split('dc.b',1);items=values.strip().split(',')
   for first in range(0,len(items),16):lines.append((prefix if first==0 else '        ')+'dc.b '+','.join(items[first:first+16]))
  else:lines.append(line)
 selectors.write_text('\n'.join(lines)+'\n')
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',
  '32x/cttz-kernel.asm,32x/generated/cttz-kernel.bin,,32x/generated/cttz-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 listing=(OUT/'cttz-kernel.lst').read_text()
 def entry(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
 bank=bytearray((OUT/'cttz-object-bank.bin').read_bytes()[:report['bank_bytes']])
 # Palette index table preserves all twenty logical choices while deduplicating
 # their four physical rows. No legacy bank changes its palette representation.
 oldpal=report['palette_base'];oldpix=report['pixel_base'];rows=[bytes(bank[oldpal+i*192:oldpal+(i+1)*192])for i in range(20)]
 unique=list(dict.fromkeys(rows));newpal=bytearray(80)
 for i,row in enumerate(rows):struct.pack_into('>I',newpal,i*4,oldpal+80+unique.index(row)*192)
 newpal.extend(b''.join(unique));saved=oldpix-oldpal-len(newpal)
 bank[oldpal:oldpix]=newpal
 for i in range(report['primitive_count']):
  off=report['primitive_base']+i*16;struct.pack_into('>I',bank,off,struct.unpack_from('>I',bank,off)[0]-saved)
 struct.pack_into('>I',bank,12,oldpix-saved)
 model_offsets=struct.unpack_from('>'+str(report['model_count'])+'I',bank,report['model_table'])
 # Exact original UV axes were captured with source-coordinate probe colors.
 # They resample current editable art, not frozen RGB images.
 axes=json.loads((ROOT/'exports/Chaotix Techno Tower/d8-sampling-axes.json').read_text())
 axis_offsets={}
 for axis in axes:
  key=bytes(axis)
  if key not in axis_offsets:axis_offsets[key]=len(bank);bank.extend(key)
 bank.extend(bytes((-len(bank))%4));tile_offset=len(bank)
 cmap=report['source_color_map'];bank.extend(bytes(cmap[str(v)]if v else 0 for v in bytes.fromhex(contract['source']['banks']['40'][34]['pixels'])))
 streams_offset=len(bank)
 for axis in axes:
  for flip in (0,2):bank.extend(struct.pack('>4B2H',4,flip,len(axis),0,axis_offsets[bytes(axis)],tile_offset))
 info_offset=len(bank);dynamic_model=model_offsets[-1]
 dynamic_primitive=(struct.unpack_from('>H',bank,dynamic_model+16)[0]&0x7fff)*16+report['primitive_base']
 bank.extend(struct.pack('>4I',model_offsets[contract['names']['CTTZ_Frame_0D8_0']],dynamic_model,dynamic_primitive,streams_offset))
 # Source DIVS truncates component centers; source pixels have a half-texel
 # origin for non-power-of-two inverse scales. Generic ceil-based model rows
 # do not preserve these original door shapes.
 gate_bias_offset=len(bank)
 scales=(256,292,341,409,512,682,1024,2048)
 for scale in scales:
  power=scale&(scale-1)==0;c=4096//scale
  bias=(scale-1 if power else 4095-c*scale)if scale!=256 else 0
  vbias=(255 if power else bias+1)if scale!=256 else 0
  bank.extend(struct.pack('>4H',bias,vbias,int(not power),0))
 for index in runtime['private_gate_indices']:
  scale=contract['models'][index][1];parts=contract['models'][index][0]
  c=4096//scale;power=scale&(scale-1)==0
  top=-c if power else -c-1;model=model_offsets[index]
  ys=[];bottoms=[]
  for part_index,(_,_,_,dy,_)in enumerate(parts):
   center=abs(dy)*256//scale*(1 if dy>=0 else -1);y=center+top
   struct.pack_into('>h',bank,model+12+part_index*8+2,y)
   primitive=struct.unpack_from('>H',bank,model+12+part_index*8+4)[0]&0x7fff
   height=struct.unpack_from('>H',bank,report['primitive_base']+primitive*16+10)[0]
   ys.append(y);bottoms.append(y+height)
  struct.pack_into('>h',bank,model+4,min(ys));struct.pack_into('>h',bank,model+8,max(bottoms)-min(ys))
 kernel_offset=len(bank);kernel=(OUT/'cttz-kernel.bin').read_bytes();bank.extend(kernel);bank.extend(bytes((-len(bank))%4))
 gate_offset=len(bank)
 bank.extend(struct.pack('>72I',*(model_offsets[i]for i in runtime['private_gate_indices'])))
 arch_offset=len(bank);arch=contract['source']['banks']['40'][45];pixels=bytes.fromhex(arch['pixels'])
 for tile_y in range(2):
  for tile_x in range(2):
   for y in range(64):
    for x in range(0,128,8):
     bits=0
     for bit in range(8):
      xx=tile_x*128+x+bit;yy=tile_y*64+y
      if xx<arch['width'] and yy<arch['height'] and pixels[yy*arch['width']+xx]:bits|=1<<(7-bit)
     bank.append(bits)
 used=len(bank);assert used<=64576,('CTTZ resident bank exceeds SDRAM ownership',used)
 struct.pack_into('>I',bank,16,runtime['ordinary_count'])
 struct.pack_into('>9I',bank,28,used,kernel_offset+entry('CTTZBankInit'),kernel_offset+entry('CTTZSpecialRecord'),gate_offset,arch_offset,gate_bias_offset,kernel_offset+entry('CTTZLZDecode'),info_offset,kernel_offset+entry('CTTZTransparentRestore'))
 (OUT/'cttz-object-bank-packed.bin').write_bytes(bank)
 bank.extend(bytes(64576-used));(OUT/'cttz-object-bank.bin').write_bytes(bank)
 report.update(pixel_base=oldpix-saved,palette_indirect=True,palette_unique_rows=len(unique),bank_bytes=used,ordinary_model_count=runtime['ordinary_count'],kernel_offset=kernel_offset,kernel_bytes=len(kernel),arch_mask_offset=arch_offset,arch_mask_tiles=4,gate_table_offset=gate_offset,runtime=runtime,d8_exact_scaler_complete=True,d8_sampling_axis_bytes=sum(map(len,axis_offsets)),palette_dedup_saved=saved,door_bias_offset=gate_bias_offset,door_original_capture_complete=True)
 (OUT/'cttz-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 (OUT/'cttz-bank-layout.asm').write_text(f'CTTZPackedBytes: equ {used}\nCTTZTailCacheBytes: equ {64576-used}\n')
 print('CTTZ original bank:',used,'bytes;',report['colors'],'exact palette groups; pose cache',22528+64576-used)
 return report

if __name__=='__main__':main()
