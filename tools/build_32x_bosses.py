"""Compile transition-resident original Chaotix boss sprite banks and local kernels.
Each bank owns CLUT0..95. Dynamic source indices retain independent slots;
immutable common colors may share identical RGB555 values. Artwork is SDRAM-only.
"""
import inspect,json,re,struct,subprocess,sys
from pathlib import Path
import build_32x_ssz as ss
from boss_kernel import append_kernel
from build_32x_cttz import encode_cttz,decode_cttz
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
NAMES=('bbz','ssz','aa','cttz','final','kai')
INITIAL={'bbz':[(0x892ed4,60,64)],'ssz':[(0x9d2de0,60,63)],'aa':[(0x892cf6,60,32),(0x9d3086,96,33)],'cttz':[(0x9d34b4,60,12)],'final':[(0x9d3c1e,60,33),(0x9d3c5e,96,33)]}
def mesh_catalog(name,rom):
 def word(a):return struct.unpack_from('>h',rom,a-0x700000)[0]
 entries=[]
 def add(a,n,label,offset):
  entries.append(dict(source_address=a,count=n,native_pointer=label+('+$%X'%offset if offset else ''),vertices=[list(struct.unpack_from('>2h',rom,a-0x700000+i*4))for i in range(n)]))
 if name=='cttz':
  a=0x9d3696
  for _ in range(2):
   n=word(a);add(a+2,n,'CB_unk_9D3696',a+2-0x9d3696);a+=2+n*4
  for i in range(11):
   p=0x9d37e4+i*2;a=p+word(p);n=word(a)
   add(a+2,n,'CB_off_9D37E4',a+2-0x9d37e4)
 elif name=='final':
  for i in range(5):
   p=0x9d3c9e+i*4;n=word(p);a=p+2+word(p+2)
   add(a,n,'CB_word_9D3C9E',a-0x9d3c9e)
 data=bytearray(max(1,len(entries))*4)
 for i,entry in enumerate(entries):
  struct.pack_into('>I',data,i*4,len(data));data.extend(struct.pack('>H',entry['count']))
  for x,y in entry['vertices']:data.extend(struct.pack('>2h',x,y))
 if not entries:data.extend(bytes(2))
 (OUT/f'boss-{name}-meshes.bin').write_bytes(data)
 (OUT/f'boss-{name}-mesh-sources.asm').write_text(''.join(' dc.l '+e['native_pointer']+'\n'for e in entries))
 return entries
def compile_sprite_bank(name):
 source=json.loads((ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
 slice_source=None
 if name in ('ssz','cttz'):
  bank,frame=('86',34)if name=='ssz'else('55',51)
  parts=2 if name=='ssz'else 1
  f=source['banks'][bank][frame];raw=bytes.fromhex(f['pixels']);height=f['height']//parts
  fragments=[dict(f,y=f['y']+cut,height=height,pixels=raw[cut*f['width']:(cut+height)*f['width']].hex())for cut in range(0,f['height'],height)]
  source['banks'][str(2000+int(bank))]=fragments[1:]
  source['banks'][bank][frame]=fragments[0]
  slice_source=dict(bank=int(bank),frame=frame,original_y=f['y'],original_height=f['height'],height=height,parts=parts)
 if name=='final':
  # Retail command7/$1961 rebinds bank25 to the palette starting at97.
  source['banks']['2025']=[dict(f,pixels=bytes(v+96 if v else 0 for v in bytes.fromhex(f['pixels'])).hex())for f in source['banks']['25']]
 base=[0x8000|sum(((v*31+127)//255)<<shift for v,shift in zip(rgb,(0,5,10)))for rgb in source['palette']]
 rom=(REF/'out/chaotix.32x').read_bytes()
 for address,start,count in INITIAL.get(name,[]):
  at=address-(0x880000 if address<0x900000 else 0x700000)
  base[start:start+count]=[0x8000|v for v in struct.unpack_from('>'+str(count)+'H',rom,at)]
 # Retail SSZ runs PRI=1: its color121 is a through-bit mask for the
 # original MD machinery sprites. The engine runs PRI=0, so invert that
 # mask's priority while retaining every RGB555 component.
 if name=='ssz':base[121]&=0x7fff
 source['palette']=[[(v&31)*255//31,((v>>5)&31)*255//31,((v>>10)&31)*255//31]for v in base]
 # Common-ring indices already own immutable CLUT slots above95.
 common=json.loads((OUT/'object-frame-report.json').read_text());pixels=(OUT/'object-pixels.bin').read_bytes();rings=[]
 for pose in range(1,9):
  x,y,primitive,flip=common['models'][str(pose)][0];at,w,h=common['primitives'][primitive]
  rows=[pixels[at+yy*w:at+(yy+1)*w]for yy in range(h)]
  if flip&1:rows=[row[::-1]for row in rows]
  rings.append(dict(x=x,y=y,width=w,height=h,pixels=b''.join(rows).hex()))
 source['banks']['2000']=rings
 models=[];names={};frame_ids={};frames=[]
 for bank,fs in source['banks'].items():
  for i,f in enumerate(fs):
   model=len(models);frame_ids[f'{bank}:{i}']=model;models.append(([(int(bank),i,0,0,0)],256));names[f'CB_{name.upper()}_{bank}_{i}']=model;frames.append(f)
 text=inspect.getsource(ss.compile_bank).replace('def compile_bank(', 'def compile_boss(')
 a=text.index(' def signature(n):');b=text.index('\n # Source components',a)
 # The extra signature component separates mutable indices even when their
 # initial colors match. Only the first twenty RGB555 components are stored.
 text=text[:a]+' def signature(n):return tuple([base[n]]*20+[n if n>=60 else 0])'+text[b:]
 if name=='ssz':text=text.replace(' def signature(n):',' base[121]&=0x7fff\n def signature(n):',1)
 scope=dict(ss.__dict__,encode_stream=encode_cttz,decode_stream=decode_cttz)
 packed4_streams={};mono_streams={};row_streams={};raw_streams={};raw_row_streams={};row_modes=set()
 if name in ('kai','ssz','cttz','aa'):
  def encode_boss_frame(raw,w,h,bank,index):
   values=sorted(set(raw)|{0})
   if name=='cttz' and w==252 and h==80:
    data=bytearray(h*2);rows={}
    for y in range(h):
     row=bytes(raw[y*w:(y+1)*w])
     if row not in rows:rows[row]=len(data);data.extend(row)
     struct.pack_into('>H',data,y*2,rows[row])
    stream=bytes(data)+bytes(4);raw_row_streams[stream]=bytes(raw);return stream
   if name=='aa' and bank==2000 or name=='cttz' and w==252 and h==20:
    stream=bytes(raw);raw_streams[stream]=stream;return stream
   if name=='cttz' and (w==252 and h==20 or bank==55 and index in(0,24,55)):
    from boss_row_codec import encode_rows,decode_rows
    assert 0<w<=252, "Indexed rows need <=252 pixels for padded 8-pixel scratch writes"
    if w==252 and h==20 or bank==55 and index==0:
     from boss_word_codec import encode_word_rows
     stream=encode_word_rows(raw,w,h)+bytes(4)
    elif bank==55 and index==55:
     stream=encode_rows(raw,w,h,prefer_runs=True,deduplicate=True)+bytes(4)
    else:stream=encode_rows(raw,w,h)+bytes(4)
    assert decode_rows(stream,w,h)==raw
    row_modes.update(stream[struct.unpack_from('>H',stream,y*2)[0]]for y in range(h))
    assert row_modes<=set(range(8)), 'Unsupported resident row mode'
    row_streams[stream]=raw;return stream
   if name=='ssz' and w==192 and h in(20,80) and len(values)==2:
    prefix=bytearray(4+h*2);prefix[2]=values[1]
    for y in range(h):
     struct.pack_into('>H',prefix,4+y*2,len(prefix));row=raw[y*w:(y+1)*w];runs=[];x=0
     while x<w:
      if not row[x]:x+=1;continue
      start=x
      while x<w and row[x]:x+=1
      runs.append((start,x-start))
     prefix.append(len(runs))
     for start,length in runs:prefix.extend((start,length))
    prefix.extend(bytes((-len(prefix))%4));struct.pack_into('>H',prefix,0,len(prefix))
    stream=bytes(prefix)+encode_cttz(raw);mono_streams[stream]=raw;return stream
   if name=='kai' and w and w%2==0 and w<=192 and len(values)<=16 and max(values)<96:
    palette=bytes(values)+bytes(16-len(values));indices={v:i for i,v in enumerate(values)}
    nibbles=bytes(indices[raw[i]]<<4|indices[raw[i+1]]for i in range(0,len(raw),2))
    stream=palette+encode_cttz(nibbles);packed4_streams[stream]=raw
    return stream
   return encode_cttz(raw)
  def decode_boss_frame(stream,size):
   for encoded in (packed4_streams,mono_streams,row_streams,raw_streams,raw_row_streams):
    if stream in encoded:return encoded[stream]
   return decode_cttz(stream,size)
  text=text.replace('packed=encode_stream(raw_pixels)','packed=encode_boss_frame(raw_pixels,f["width"],f["height"],bank,index)')
  scope.update(encode_boss_frame=encode_boss_frame,decode_stream=decode_boss_frame)
 exec(compile(text,'<boss palette compiler>','exec'),scope)
 report=scope['compile_boss'](source,[base]*20,models,names,{}, {},len(models),prefix='boss-'+name,symbol='Boss'+name.upper(),extra_source_colors=(tuple(range(1,17))+tuple(range(60,131)) if name=='kai' else tuple(range(1,23 if name=='final' else 24))+tuple(range(61 if name=='final' else 60,128))),header_bytes=68 if name in('bbz','cttz') else 64,external_banks=(2000,))
 if name in ('kai','ssz','cttz','aa'):
  path=OUT/f'boss-{name}-object-bank.bin';data=bytearray(path.read_bytes());offsets={}
  for stream in (*packed4_streams,*mono_streams,*row_streams,*raw_streams,*raw_row_streams):
   at=data.find(stream,report['pixel_base'],report['bank_bytes']);assert at>=0
   offsets[at-report['pixel_base']]=1 if stream in packed4_streams else(2 if stream in mono_streams else(3 if stream in row_streams else(5 if stream in raw_row_streams else 4)))
  for frame in report['frames'].values():
   if frame['offset']in offsets:frame[{1:'packed4',2:'mono_runs',3:'row_indexed',4:'raw8',5:'raw_rows'}[offsets[frame['offset']]]]=True
  for i,primitive in enumerate(report['primitives']):
   if primitive[0]in offsets:struct.pack_into('>H',data,report['primitive_base']+i*16+14,offsets[primitive[0]])
  path.write_bytes(data)
 report['row_codec_modes']=sorted(row_modes)
 report['meshes']=mesh_catalog(name,rom)
 report['source_color_map']['0']=0
 report.update(encounter=name,frame_ids=frame_ids,source_initial_palette=base,source='Original Chaotix sprite decompression and RGB555 data',palette_ownership='CLUT0..95; common object/player/HUD entries above95 unchanged',dynamic_palette_packet='C021: x=source index, y=RGB555; mapped through resident source_color_map')
 if slice_source:
  slice_source['models']=[frame_ids[f'{slice_source["bank"]}:{slice_source["frame"]}']]+[frame_ids[f'{2000+slice_source["bank"]}:{i}']for i in range(slice_source['parts']-1)]
  report['slice_source']=slice_source
 limits=bytearray(len(frames)*4)
 for i,f in enumerate(frames):
  struct.pack_into('>I',limits,i*4,len(limits));raw=bytes.fromhex(f['pixels']);w=f['width']
  for y in range(f['height']):
   xs=[x for x in range(w)if raw[y*w+x]];limits.extend(struct.pack('>2H',min(xs)if xs else 0,max(xs)+1 if xs else 0))
 (OUT/f'boss-{name}-row-limits.bin').write_bytes(limits)
 report['row_limit_bytes']=len(limits)
 report['ring_first_model']=frame_ids['2000:0']
 report['resident_original_source_frames']=len(models)-8
 (OUT/f'boss-{name}-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 return report

def main(names=None):
 # The native Kai ring shortcut is a data-proven empty-plane solver, not a
 # replacement floor approximation. Reject an asset edit that invalidates it.
 assert (ROOT/'artunc/Chaotix Boss Arenas/Kai Primary.bin').read_bytes()==bytes(1024),'Kai primary collision changed: remove/update its exact zero-index ring shortcut'
 names=(sys.argv[1:] if names is None else names)or NAMES;reports=[]
 for name in names:
  report=compile_sprite_bank(name)
  if name=='cttz':
   from build_32x_cttz_compounds import main as compile_compounds
   compile_compounds(report['frame_ids'])
  report=append_kernel(name,report)
  reports.append(report)
 frame_maps=['CB_FrameMaps: dc.l CB_BBZFrameMap,CB_SSZFrameMap,CB_AAFrameMap,CB_CTTZFrameMap,CB_FinalFrameMap,CB_KaiFrameMap']
 for name,symbol in [('bbz','BBZ'),('ssz','SSZ'),('aa','AA'),('cttz','CTTZ'),('final','Final'),('kai','Kai')]:
  report=json.loads((OUT/f'boss-{name}-render-source.json').read_text());groups={}
  for key,model in report['frame_ids'].items():
   bank,frame=map(int,key.split(':'))
   if bank==2000:continue
   groups.setdefault(bank,[]).append((frame,model))
  frame_maps.append(f'CB_{symbol}FrameMap:')
  for bank in range(128):
   fs=groups.get(bank,[]);frame_maps.append(' dc.w '+(str(fs[0][1])+','+str(len(fs))if fs else '-1,0'))
  if name in ('ssz','cttz'):
   parts=report['slice_source']['parts'];split_models=report['slice_source']['models']
   # A negative first-model sentinel disables the native split wrapper.
   frame_maps.append(f'CB_{symbol}SplitFirst: equ '+str(split_models[0]if parts>1 else -1))
   frame_maps.append(f'CB_{symbol}SplitSecond: equ '+str(split_models[1]if parts>1 else 0))
   frame_maps.append(f'CB_{symbol}SplitExtraCounter: equ '+str(max(0,parts-2)))
 (OUT/'boss-frame-maps.asm').write_text('\n'.join(frame_maps)+'\n')
 (OUT/'boss-mesh-sources.asm').write_text('CB_CTTZMeshSources:\n'+(OUT/'boss-cttz-mesh-sources.asm').read_text()+'CB_FinalMeshSources:\n'+(OUT/'boss-final-mesh-sources.asm').read_text())
 palettes=['CB_InitialPalettes: dc.l CB_BBZInitialPalette,CB_SSZInitialPalette,CB_AAInitialPalette,CB_CTTZInitialPalette,CB_FinalInitialPalette,CB_KaiInitialPalette','CB_PaletteMasks: dc.l CB_BBZPaletteMask,CB_SSZPaletteMask,CB_AAPaletteMask,CB_CTTZPaletteMask,CB_FinalPaletteMask,CB_KaiPaletteMask']
 for name,symbol in [('bbz','BBZ'),('ssz','SSZ'),('aa','AA'),('cttz','CTTZ'),('final','Final'),('kai','Kai')]:
  report=json.loads((OUT/f'boss-{name}-render-source.json').read_text());palettes.append(f'CB_{symbol}InitialPalette:')
  for i in range(0,160,8):palettes.append(' dc.w '+','.join('$%04X'%v for v in report['source_initial_palette'][i:i+8]))
  palettes.append(f'CB_{symbol}PaletteMask:')
  mask=bytes(sum(1<<bit for bit in range(8)if 0<report['source_color_map'][str(i+bit)]<96)for i in range(0,160,8))
  palettes.append(' dc.b '+','.join('$%02X'%v for v in mask))
  if name=='final':palettes.append('CB_Final25Alternate: equ '+str(report['frame_ids']['2025:0']))
 (OUT/'boss-source-palettes.asm').write_text('\n'.join(palettes)+'\n')
 (OUT/'boss-sprite-bank-report.json').write_text(json.dumps(reports,indent=2)+'\n')
 print([(r['encounter'],r['bank_bytes'],r['colors'],r['row_limit_bytes'])for r in reports])
if __name__=='__main__':main()




