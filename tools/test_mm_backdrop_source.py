"""Compare precomposed MM backdrop directly with captured original SH2 output."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=json.loads((ROOT/'32x/generated/mm-render-source.json').read_text());contract=json.loads((ROOT/'artunc/MM Chaotix/Source.json').read_text());results=[]
 for night,name in ((0,'chaotix-original.state'),(1,'chaotix-original-night.state')):
  state=(ROOT/'exports/Marina Madness'/name).read_bytes();at=12;chunks={}
  while at+5<len(state):
   kind,length=struct.unpack_from('<BI',state,at);at+=5
   if not length:break
   chunks[kind]=state[at:at+length];at+=length
  raw=chunks[37];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];expected=bytes.fromhex(report['backdrop_pixels'][night]);banks=[]
  # A snapshot can catch the other buffer midway through the original's full
  # clear-and-layer draw. Require a complete matching buffer, with >60K source
  # pixels; omit character/HUD pixels outside the backdrop's source range.
  for bank in range(2):
   checked=mismatches=0
   for y in range(224):
    for x in range(320):
     actual=ram[bank*131072+512+y*512+x]
     if 96<=actual<=111 or night and actual==0:
      checked+=1;mismatches+=actual!=expected[y*320+x]
   banks.append((mismatches,checked,bank))
  best=min(banks);assert best[0]==0 and best[1]>60000,(night,banks)
  for i in range(16):
   original=struct.unpack_from('<H',chunks[38],(96+i)*2)[0]&0x7fff
   assert original==contract['palettes'][night*3][i]&0x7fff,('MM original backdrop color',night,i,hex(original))
  results.append(dict(night=bool(night),source_capture=name,complete_framebuffer=best[2],source_pixels=best[1],mismatches=best[0],other_buffer_mismatches=max(b[0]for b in banks),source_palette_colors=16))
 (ROOT/'exports/Marina Madness/backdrop-source-proof.json').write_text(json.dumps(results,indent=2)+'\n');print('Original MM backdrop pixels PASS',sum(r['source_pixels']for r in results),'day/night')
 return results
if __name__=='__main__':main()
