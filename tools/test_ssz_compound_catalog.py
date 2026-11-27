"""Independent retail-byte/frame-map proof for resident SSZ compound catalogue."""
import hashlib,json,re,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1];G=R/'32x/generated'
def main():
 report=json.loads((G/'boss-ssz-compounds.json').read_text());data=(G/'boss-ssz-compounds.bin').read_bytes();rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes()
 text=(G/'boss-frame-maps.asm').read_text().split('CB_SSZFrameMap:',1)[1].split('CB_AAFrameMap:',1)[0];maps=[tuple(map(int,m))for m in re.findall(r'dc.w\s+(-?\d+),(\d+)',text)];base,limit=maps[86]
 count=struct.unpack_from('>H',data)[0];assert count==len(report['catalogue'])==24
 offsets=struct.unpack_from('>'+str(count+1)+'H',data,2);assert offsets[0]==2+2*(count+1)and offsets[-1]==len(data)
 parts=0;missing=0
 for i,row in enumerate(report['catalogue']):
  a=int(row['source_address'],16);assert a<0xff0000
  at=a-(0x880000 if a<0x900000 else 0x700000);expected=[];original=[]
  for n in range(64):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,at+n*4);original.append([y,x,frame,flags])
   if frame<limit:
    expected.append([y,x,base+frame,flags&127])
    if frame==34:
     extra=int(re.search(r'CB_SSZSplitSecond: equ (\d+)',(G/'boss-frame-maps.asm').read_text())[1]);expected.append([y,x,extra,flags&127])
   else:missing+=1
   if flags&128:break
  else:raise AssertionError('No retail terminator')
  if expected:expected[-1][3]|=128
  assert original==row['original'] and expected==row['mapped']
  actual=[list(struct.unpack_from('>bbBB',data,p))for p in range(offsets[i],offsets[i+1],4)]
  assert actual==expected and row['valid_parts']==len(actual)
  parts+=len(actual)
 out=dict(passed=True,catalogues=count,mapped_parts=parts,missing_original_frames=missing,retail_bytes_exact=True,actual_native_frame_map=True,dynamic_RAM_excluded=True,catalogue_bytes=len(data),source_rom_sha256=hashlib.sha256(rom).hexdigest(),gameplay_or_speed_proof=False)
 (G/'test-ssz-compound-catalog.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
