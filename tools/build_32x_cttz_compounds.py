"""Build resident CTTZ compound tuples from original retail lists and exact frame map."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
DIRECT='8B7358 8B74EA 8B7622 8B7732 8B79E8 8B7AF2 8B8356 9D3776 9D377E 9D37A8 9D38E2'.split()
ARRAYS=('CB_off_9D3704','CB_off_9D3790','CB_off_9D3798','CB_off_9D38CC')
def main(frame_ids=None):
 source=(ROOT/'_inc/Chaotix Boss Source.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes();names=set(DIRECT)
 for root in ARRAYS:names.update(re.findall(r'CB_unk_([0-9A-F]+)',source.split(root+':',1)[1].split('\nCB_',1)[0]))
 if frame_ids is None:
  text=(OUT/'boss-frame-maps.asm').read_text().split('CB_CTTZFrameMap:',1)[1].split('CB_FinalFrameMap:',1)[0]
  frame_map=[tuple(map(int,m))for m in re.findall(r'dc.w\s+(-?\d+),(\d+)',text)];assert len(frame_map)==128
  base,limit=frame_map[55];assert base>=0
  mapping={i:base+i for i in range(limit)}
 else:
  mapping={int(k.split(':')[1]):v for k,v in frame_ids.items() if k.startswith('55:')}
  base=min(mapping.values());limit=len(mapping)
 rows=[]
 for h in sorted(names):
  address=int(h,16);at=address-(0x880000 if address<0x900000 else 0x700000);original=[]
  for i in range(64):
   part=list(struct.unpack_from('>bbBB',rom,at+4*i));original.append(part)
   if part[3]&128:break
  else:raise RuntimeError('Unterminated original compound '+h)
  mapped=[]
  for y,x,frame,flags in original:
   if frame in mapping:
    model=mapping[frame];assert 0<=model<127
    mapped.append([y,x,model,flags&127])
  if mapped:mapped[-1][3]|=128
  rows.append(dict(id=len(rows),source_address=hex(address),native_pointer='CB_unk_'+h,source_bank=55,resource_alt=0,original=original,mapped=mapped,valid_parts=len(mapped)))
 assert len(rows)<=128
 header=2+2*(len(rows)+1);data=bytearray(header);struct.pack_into('>H',data,0,len(rows))
 for i,row in enumerate(rows):
  struct.pack_into('>H',data,2+i*2,len(data))
  for part in row['mapped']:data.extend(struct.pack('>bbBB',*part))
 struct.pack_into('>H',data,2+len(rows)*2,len(data));assert len(data)<65536
 (OUT/'boss-cttz-compounds.bin').write_bytes(data)
 asm='; Original source pointer order is preserved by the native importer. Bank55/resource0 only.\nCB_CTTZCompoundMapCount equ '+str(len(rows))+'\nCB_CTTZCompoundMap:\n'
 for row in rows:asm+=' dc.l '+row['native_pointer']+'\n dc.w $%04X\n'%((row['id']<<8)|row['valid_parts'])
 (OUT/'boss-cttz-compound-sources.asm').write_text(asm)
 report=dict(source_rom_sha256=hashlib.sha256(rom).hexdigest(),source_frame_map_sha256=hashlib.sha256((OUT/'boss-frame-maps.asm').read_bytes()).hexdigest() if frame_ids is None else None,frame_mapping_origin='generated native map' if frame_ids is None else 'current compiler frame_ids',source_bank=55,resource_alt=0,frame_base=base,frame_count=limit,catalogue_bytes=len(data),catalogue_count=len(rows),tuple_bytes=len(data)-header,native_map_bytes=len(rows)*6,dynamic_RAM_fallback=['CB_Work+$1A','CB_Work+$36'],catalogue=rows)
 (OUT/'boss-cttz-compounds.json').write_text(json.dumps(report,indent=2)+'\n');print(f'CTTZ compound catalogue: {len(rows)} lists, {len(data)} resident bytes, {len(rows)*6} native-map bytes')
if __name__=='__main__':main()

