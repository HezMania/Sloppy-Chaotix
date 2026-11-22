"""Build exact original World thumbnail pop UV records and private model views."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
THUMB_SOURCES=((193,0),(92,0),(92,1),(193,1),(193,2))
def fit(values,inverse):
 def trial(step):
  lo=max(v*65536-i*step for i,v in enumerate(values));hi=min((v+1)*65536-1-i*step for i,v in enumerate(values));return lo if lo<=hi else None
 step=inverse<<8;bias=trial(step)
 if bias is None:
  for delta in range(1,2049):
   for q in(step-delta,step+delta):
    bias=trial(q)
    if bias is not None:step=q;break
   if bias is not None:break
 assert bias is not None,(inverse,values)
 assert[(i*step+bias)>>16 for i in range(len(values))]==values
 return step,bias

def append_thumbnails(bank,report,contract):
 axes=json.loads((ROOT/'exports/World Entrance/thumbnail-original-uv.json').read_text())['records'];axes={(a['axis'],a['flip'],a['inverse']):a for a in axes};mapping={int(k):v for k,v in report['source_color_map'].items()};raw_offsets=[]
 def align(n=4):bank.extend(bytes((-len(bank))%n))
 for b,f in THUMB_SOURCES:
  image=contract['source']['banks'][str(b)][f];assert(image['x'],image['y'],image['width'],image['height'])==(-36,-20,72,40);align();raw_offsets.append(len(bank));bank.extend(bytes(mapping[v]if v else 0 for v in bytes.fromhex(image['pixels'])))
 align();phase_offset=len(bank);phases=[]
 for inverse in range(190,257,2):
  x=axes['x',0,inverse];y=axes['y',0,inverse];vy=axes['y',2,inverse];assert len(y['values'])==len(vy['values']);w=len(x['values']);h=len(y['values']);even=w+(w&1);sx,bx=fit(x['values'],inverse);sy,by=fit(y['values'],inverse);sv,bv=fit(vy['values'][::-1],inverse);vmodel_y=-vy['anchor']-h
  assert axes['x',1,inverse]['values']==x['values'][::-1]
  record=(even,h,x['anchor'],y['anchor'],vmodel_y,w&1,sx,bx,sy,by,sv,bv);bank.extend(struct.pack('>6h6I',*record));phases.append(dict(inverse=inverse,width=w,even_width=even,height=h,x=x['anchor'],y=y['anchor'],vmodel_y=vmodel_y,padding=w&1,xstep=sx,xbias=bx,ystep=sy,ybias=by,vystep=sv,vybias=bv))
 # Immutable four-byte streams are pose-cache keys. The P2 alias supplies a
 # distinct V-phase key while reading identical resident descriptor bytes.
 streams=[]
 for thumb in range(5):
  for phase in range(34):align();streams.append(len(bank));bank.extend(bytes((4,thumb,phase,0)))
 align();primitive_base=report['primitive_base']
 while(len(bank)-primitive_base)%16:bank.append(0)
 private_primitive_base=len(bank);private=[]
 for flipped in range(2):
  for thumb in range(5):
   for phase,p in enumerate(phases):
    index=thumb*34+phase;offset=streams[index]|(0x20000000 if flipped else 0);primitive_id=(len(bank)-primitive_base)//16;bank.extend(struct.pack('>I6H',offset,p['even_width'],p['height'],p['even_width'],p['height'],256,0));private.append(dict(primitive_id=primitive_id,metadata_offset=len(bank)-16,source_offset=offset,attraction=thumb,phase=phase,flipped_v=bool(flipped),width=p['even_width'],height=p['height']))
 models=[]
 for primitive in private:
  p=phases[primitive['phase']];x=p['x'];y=p['vmodel_y']if primitive['flipped_v']else p['y'];offset=len(bank);bank.extend(struct.pack('>6h2h2H',1,x,y,p['even_width'],p['height'],0,-32768,-32768,0x8000,0));models.append(offset);primitive['model_offset']=offset
 align();table=len(bank)
 for model in models:bank.extend(struct.pack('>I',model))
 align();rawtable=len(bank)
 for offset in raw_offsets:bank.extend(struct.pack('>I',offset))
 panel_models=[]
 for width in(32,48):
  panel_models.append(len(bank));bank.extend(struct.pack('>6h2h2H',1,0,-112,width,224,0,-32768,-32768,0x8000,0))
 flash_model=len(bank);bank.extend(struct.pack('>6h2h2H',1,0,-112,320,224,0,-32768,-32768,0x8000,0))
 body_palette_program=len(bank)
 for group in json.loads((ROOT/'exports/World Entrance/body-palette-programs.json').read_text()):bank.extend(struct.pack('>17H',mapping[group['destination']],*[color^0x8000 for color,delay in group['frames']]))
 align();direct_models=len(bank);direct_ids=[report['public_models'][f'WORLD_Frame_Claw{i}']for i in range(4)]+[report['public_models'][f'WORLD_Frame_Cord{i}']for i in range(7)]+[report['public_models'][f'WORLD_Frame_91_{i}']for i in range(2,6)]+[report['public_models'][f'WORLD_Frame_88_{i}']for i in(1,2)];bank.extend(bytes(direct_ids));align();flash_pattern=mapping[5]*0x01010101
 umap=len(bank)
 for p in phases:bank.extend(bytes((i*p['xstep']+p['xbias'])>>16 for i in range(p['width']))+bytes(100-p['width']))
 info=len(bank);bank.extend(struct.pack('>11I',rawtable,phase_offset,table,170,*panel_models,flash_model,flash_pattern,body_palette_program,direct_models,umap))
 return dict(thumbnail_umap=umap,thumbnail_info=info,panel_clear_models=panel_models,flash_model=flash_model,flash_pattern=flash_pattern,body_palette_program=body_palette_program,overlay_direct_models=direct_ids,thumbnail_raw_offsets=raw_offsets,thumbnail_phase_table=phase_offset,thumbnail_phase_records=phases,thumbnail_stream_offsets=streams,thumbnail_private_primitives=private,thumbnail_private_model_table=table,thumbnail_private_models=340,thumbnail_inverse_scales=list(range(190,257,2)),thumbnail_public_frame_ids=[report['public_models'][f'WORLD_Frame_Attraction{i}']for i in range(5)])


def decode_thumbnail(bank,report,stream_offset):
 flip=bool(stream_offset&0x20000000);stream_offset&=0x1fffffff;kind,thumb,phase,_=bank[stream_offset:stream_offset+4];assert kind==4;p=report['thumbnail_phase_records'][phase];w=p['width'];even=p['even_width'];h=p['height'];raw=bank[report['thumbnail_raw_offsets'][thumb]:report['thumbnail_raw_offsets'][thumb]+2880];step=p['vystep']if flip else p['ystep'];bias=p['vybias']if flip else p['ybias'];out=bytearray()
 for y in range(h):
  sy=(y*step+bias)>>16
  for x in range(w):sx=(x*p['xstep']+p['xbias'])>>16;out.append(raw[sy*72+sx])
  if p['padding']:out.append(0)
 assert len(out)==even*h
 return bytes(out)
