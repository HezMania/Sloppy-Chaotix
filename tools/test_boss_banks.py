"""Verify resident original boss sprites, exact palettes, and kernel boundaries."""
import hashlib,json,struct
from pathlib import Path
from build_32x_cttz import decode_cttz
from build_32x_bosses import INITIAL
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def main():
 assert (ROOT/'artunc/Chaotix Boss Arenas/Kai Primary.bin').read_bytes()==bytes(1024),'Kai ring-floor shortcut requires the original all-zero1024-entry primary index'
 results=[]
 for name in ('bbz','ssz','aa','cttz','final','kai'):
  report=json.loads((OUT/f'boss-{name}-render-source.json').read_text())
  source=json.loads((ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
  bank=(OUT/f'boss-{name}-object-bank-packed.bin').read_bytes()
  capacity=72768 if name=='cttz' else 64576
  assert len(bank)==report['bank_bytes']<=capacity
  header=struct.unpack_from('>16I',bank)
  assert header[7]==len(bank) and header[4]<128
  assert all(64<=header[i]<len(bank) for i in (8,9,10,11,12,13,14,15))
  assert header[11]+1024<=len(bank)
  assert header[11]%4==0,(name,'Shared mailbox workspace must be longword aligned')
  colors=struct.unpack_from('>96H',bank,report['palette_base'])
  reference=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
  expected=[sum(((v*31+127)//255)<<shift for v,shift in zip(rgb,(0,5,10)))for rgb in source['palette']]
  for address,start,count in INITIAL.get(name,[]):
   at=address-(0x880000 if address<0x900000 else 0x700000)
   expected[start:start+count]=list(struct.unpack_from('>'+str(count)+'H',reference,at))
  checked=0;transparent=0;observed_row_modes=set()
  for key,f in report['frames'].items():
   assert f['width']*f['height']<=22016,(name,key,'Pose exceeds contiguous resident cache span')
   if name!='kai' and not f.get('raw8')and not f.get('row_indexed')and not f.get('raw_rows'):assert f['width']*f['height']<=max(5632,capacity-len(bank)),(name,key,'Pose exceeds particle-mode contiguous cache span')
   if f.get('row_indexed'):assert f['width']<=256,(name,key,'Indexed rows exceed the private row scratch')
   b,i=map(int,key.split(':'))
   if b==2000:
    if name=='aa':
     assert f.get('raw8'),(name,key,'Common ring should be resident raw data')
     common=json.loads((OUT/'object-frame-report.json').read_text())
     common_pixels=(OUT/'object-pixels.bin').read_bytes()
     x,y,primitive,flip=common['models'][str(i+1)][0]
     at,w,h=common['primitives'][primitive]
     rows=[common_pixels[at+yy*w:at+(yy+1)*w]for yy in range(h)]
     if flip&1:rows=[row[::-1]for row in rows]
     original=b''.join(rows)
     at=report['pixel_base']+f['offset']
     assert bank[at:at+w*h]==original,(name,key,'Raw common ring pixels changed')
     assert(f['width'],f['height'])==(w,h)
     matching=[n for n,primitive in enumerate(report['primitives'])if primitive[0]==f['offset']]
     assert matching and all(struct.unpack_from('>H',bank,report['primitive_base']+n*16+14)[0]==4 for n in matching),(name,key,'Raw descriptor flag missing')
    continue
   slices=report.get('slice_source')
   sliced=slices and (b==slices['bank'] and i==slices['frame'] or b==2000+slices['bank'])
   if sliced:
    full=source['banks'][str(slices['bank'])][slices['frame']]
    raw=bytes.fromhex(full['pixels']);size=full['width']*slices['height'];part=i+1 if b>=2000 else 0
    original=raw[part*size:(part+1)*size]
   else:original=bytes.fromhex(source['banks'][str(25 if b==2025 else b)][i]['pixels'])
   if b==2025:original=bytes(v+96 if v else 0 for v in original)
   stream=bank[report['pixel_base']+f['offset']:]
   if f.get('raw8'):
    matching=[n for n,primitive in enumerate(report['primitives'])if primitive[0]==f['offset']]
    assert matching and all(struct.unpack_from('>H',bank,report['primitive_base']+n*16+14)[0]==4 for n in matching),(name,key,'Raw descriptor flag missing')
    decoded=stream[:f['width']*f['height']]
   elif f.get('raw_rows'):
    matching=[n for n,primitive in enumerate(report['primitives'])if primitive[0]==f['offset']]
    assert matching and all(struct.unpack_from('>H',bank,report['primitive_base']+n*16+14)[0]==5 for n in matching)
    offsets=struct.unpack_from('>'+str(f['height'])+'H',stream)
    assert all(at>=2*f['height'] and at+f['width']<=len(stream) for at in offsets)
    decoded=b''.join(stream[at:at+f['width']]for at in offsets)
   elif f.get('row_indexed'):
    from boss_row_codec import decode_rows
    decoded=decode_rows(stream,f['width'],f['height'])
    observed_row_modes.update(stream[struct.unpack_from('>H',stream,y*2)[0]]for y in range(f['height']))
   elif f.get('packed4'):
    palette=stream[:16];packed=decode_cttz(stream[16:],f['width']*f['height']//2)
    decoded=bytes(palette[n]for v in packed for n in(v>>4,v&15))
   else:
    if f.get('mono_runs'):
     prefix=stream;stream=stream[struct.unpack_from('>H',stream)[0]:]
    decoded=decode_cttz(stream,f['width']*f['height'])
    if f.get('mono_runs'):
     reconstructed=bytearray(len(decoded))
     for y in range(f['height']):
      at=struct.unpack_from('>H',prefix,4+y*2)[0];count=prefix[at];at+=1
      for _ in range(count):
       start,length=prefix[at:at+2];at+=2
       assert start+length<=f['width']
       reconstructed[y*f['width']+start:y*f['width']+start+length]=bytes([prefix[2]])*length
     assert reconstructed==decoded,(name,key,'Monochrome source runs changed the image')
   assert len(original)==len(decoded)
   for before,after in zip(original,decoded):
    assert bool(before)==bool(after),(name,key,'Transparency changed')
    if before:
     assert after==report['source_color_map'][str(before)],(name,key,before,after)
     assert 1<=after<=95
     assert colors[after]&32767==expected[before]&32767,(name,key,'Source RGB555 changed',before)
     checked+=1
    else:transparent+=1
  if name in('bbz','cttz') or name=='ssz'and 'capture_compound_offset'in report:
   assert header[0]==68,'Compound bank extended header must own its capture callback'
   callback=struct.unpack_from('>I',bank,64)[0]
   assert report['kernel_offsets'][0]<=callback<report['kernel_offsets'][1],('Capture callback must be resident K0 code',callback)
  if name=='cttz'or name=='ssz'and 'compound_catalog_offset'in report:
   catalog=report['compound_catalog_offset'];count=struct.unpack_from('>H',bank,catalog)[0]
   offsets=struct.unpack_from('>'+str(count+1)+'H',bank,catalog+2)
   assert count==(24 if name=='ssz' else 32) and offsets[0]==2+2*(count+1)
   assert all(a<=b and (b-a)%4==0 for a,b in zip(offsets,offsets[1:]))
   assert offsets[-1]==report['compound_catalog_bytes']
   assert all(bank[catalog+at+2]<header[4] for a,b in zip(offsets,offsets[1:])for at in range(a,b,4))
  if name=='cttz':
   assert observed_row_modes==set(report['row_codec_modes']),(name,'Compiled decoder/data modes disagree',observed_row_modes)
   tail=capacity-len(bank)
   footprints=[p[1]*p[2]for i,p in enumerate(report['primitives'])if struct.unpack_from('>H',bank,report['primitive_base']+i*16+14)[0]not in(3,4,5)]
   assert max(footprints)<=max(report['particle_first_cache_bytes'],tail),('Particle-active pose exceeds either contiguous span',max(footprints),tail)
   assert all(p[1]<=256 for i,p in enumerate(report['primitives'])if struct.unpack_from('>H',bank,report['primitive_base']+i*16+14)[0]==3),'Indexed row exceeds private scratch'
  if name=='bbz'and 'compound_static_ids'in report:
   at=report['compound_catalog_offset']
   size=report['compound_catalog_bytes'];assert size in(40,72)
   assert bank[at:at+size]==reference[0x33464:0x33484]+reference[0x2d21b4 if size==72 else 0x2d21d4:0x2d21dc], 'BBZ static compound tuples differ from retail'
   assert all(report['frame_ids'][f'24:{i}']==i for i in(0,2,4,6,8))
  if name=='cttz':
   # Direct palette-pair decoding is safe only when the complete immutable
   # encoded stream (not merely its first byte) precedes every private kernel.
   for i,(offset,w,h,*_)in enumerate(report['primitives']):
    flag=struct.unpack_from('>H',bank,report['primitive_base']+i*16+14)[0]
    source=report['pixel_base']+offset
    if flag in(3,4,5)or bank[source]!=1:continue
    assert w*h%2==0
    cursor=source+17;remaining=w*h//2
    while remaining:
     token=bank[cursor];cursor+=1;count=(token&127)+1
     assert count<=remaining
     cursor+=count if token&128 else 1
     remaining-=count
    assert cursor<=report['kernel_offsets'][0],('CTTZ palette stream crosses mutable kernel data',i)
  # Every mutable source index owns an independent CLUT slot: a flash or
  # rotating color cannot accidentally modify an initially identical color.
  ids=[report['source_color_map'][str(i)]for i in range(60,131 if name=='kai' else 128)]
  ids=[i for i in ids if i]
  assert len(ids)==len(set(ids))
  assert len(report['frame_ids'])==header[4]
  for mesh in report['meshes']:
   assert 3<=mesh['count']<=16
   start=mesh['source_address']-0x700000
   vertices=[list(struct.unpack_from('>2h',reference,start+i*4))for i in range(mesh['count'])]
   assert vertices==mesh['vertices'],(name,'Source geometry changed')
  results.append(dict(encounter=name,resident_bytes=len(bank),decoded_cache_bytes=report['decoded_cache_bytes'],models=header[4],source_opaque_pixel_checks=checked,transparent_pixels=transparent,independent_mutable_palette_slots=len(ids),sha256=hashlib.sha256(bank).hexdigest()))
 proof=dict(passed=True,banks=results,scope='Build/resource only. Does not establish gameplay, rendered visual correctness, or NTSC timing.')
 (OUT/'test-boss-banks.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))
if __name__=='__main__':main()



