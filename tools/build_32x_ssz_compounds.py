"""Build resident SSZ compound tuples from original retail lists and exact frame map."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
DIRECT=[]
ARRAYS=('CB_off_9D2EC6','CB_off_9D2F38','CB_off_9D2F58')
def main(frame_ids=None):
 source=(ROOT/'_inc/Chaotix Boss Source.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes();names=set(DIRECT)
 for root in ARRAYS:names.update(re.findall(r'CB_unk_([0-9A-F]+)',source.split(root+':',1)[1].split('\nCB_',1)[0]))
 if frame_ids is None:
  text=(OUT/'boss-frame-maps.asm').read_text().split('CB_SSZFrameMap:',1)[1].split('CB_AAFrameMap:',1)[0]
  frame_map=[tuple(map(int,m))for m in re.findall(r'dc.w\s+(-?\d+),(\d+)',text)];assert len(frame_map)==128
  base,limit=frame_map[86];assert base>=0
  mapping={i:base+i for i in range(limit)}
 else:
  mapping={int(k.split(':')[1]):v for k,v in frame_ids.items() if k.startswith('86:')}
  base=min(mapping.values());limit=len(mapping)
 split_second=(frame_ids['2086:0'] if frame_ids is not None else json.loads((OUT/'boss-ssz-render-source.json').read_text())['slice_source']['models'][1])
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
    # The initial whitelist intentionally excludes sliced frame34.
    # Its legacy near-cap reservation differs from ordinary single models.
    assert frame!=34, 'SSZ sliced compounds require a separate capacity proof'
    model=mapping[frame];assert 0<=model<127
    mapped.append([y,x,model,flags&127])
  if mapped:mapped[-1][3]|=128
  rows.append(dict(id=len(rows),source_address=hex(address),native_pointer='CB_unk_'+h,source_bank=86,resource_alt=0,original=original,mapped=mapped,valid_parts=len(mapped)))
 assert len(rows)<=128
 header=2+2*(len(rows)+1);data=bytearray(header);struct.pack_into('>H',data,0,len(rows))
 for i,row in enumerate(rows):
  struct.pack_into('>H',data,2+i*2,len(data))
  for part in row['mapped']:data.extend(struct.pack('>bbBB',*part))
 struct.pack_into('>H',data,2+len(rows)*2,len(data));assert len(data)<65536
 (OUT/'boss-ssz-compounds.bin').write_bytes(data)
 asm='; Original source pointer order is preserved by the native importer. Bank86/resource0 only.\nCB_SSZCompoundMapCount equ '+str(len(rows))+'\nCB_SSZCompoundMap:\n'
 for row in rows:asm+=' dc.l '+row['native_pointer']+'\n dc.w $%04X\n'%((row['id']<<8)|row['valid_parts'])
 (OUT/'boss-ssz-compound-sources.asm').write_text(asm)
 report=dict(split_model_source_frame=34,split_second_model=split_second,source_rom_sha256=hashlib.sha256(rom).hexdigest(),source_frame_map_sha256=hashlib.sha256((OUT/'boss-frame-maps.asm').read_bytes()).hexdigest() if frame_ids is None else None,frame_mapping_origin='generated native map' if frame_ids is None else 'current compiler frame_ids',source_bank=86,resource_alt=0,frame_base=base,frame_count=limit,catalogue_bytes=len(data),catalogue_count=len(rows),tuple_bytes=len(data)-header,native_map_bytes=len(rows)*6,dynamic_RAM_fallback=['Unknown ROM and all RAM lists'],catalogue=rows)
 (OUT/'boss-ssz-compounds.json').write_text(json.dumps(report,indent=2)+'\n');print(f'SSZ compound catalogue: {len(rows)} lists, {len(data)} resident bytes, {len(rows)*6} native-map bytes')
if __name__=='__main__':main()

