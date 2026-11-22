"""Import the local S3K Knuckles art, six-byte maps and DPLCs without recoloring."""
from pathlib import Path
import struct,json,subprocess
from import_players import table
from export_sonic_sprites import render,png,palette
from build_32x_sonic import pack_sprite_pairs
ROOT=Path(__file__).resolve().parents[1];FOLDER=ROOT/'artunc/Players/Knuckles'

def main():
 FOLDER.mkdir(exist_ok=True)
 (FOLDER/'Life Icon.nem').write_bytes((ROOT.parent/'Sonic 3k/General/Sprites/HUD Icon/Knuckles Life icon.bin').read_bytes())
 ref=ROOT.parent/'Sonic 3k/General/Sprites/Knuckles'
 for kind,source in [('Map','Map - Knuckles.asm'),('DPLC','DPLC - Knuckles.asm')]:
  (FOLDER/(kind+'.asm')).write_bytes((ref/source).read_bytes())
  wrapper=FOLDER/(kind+' build.asm');wrapper.write_text(' org 0\n include "artunc/Players/Knuckles/'+kind+'.asm"\n')
  p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(wrapper)+','+str(FOLDER/(kind+'.bin'))],capture_output=True);assert not p.returncode,p.stdout
 art=(ref/'Art/Knuckles.bin').read_bytes();maps=(FOLDER/'Map.bin').read_bytes();dplc=(FOLDER/'DPLC.bin').read_bytes();count=struct.unpack_from('>H',maps)[0]//2
 converted=[];scripts=[]
 for i in range(count):
  at=struct.unpack_from('>H',maps,i*2)[0];n=struct.unpack_from('>H',maps,at)[0];out=bytearray([n])
  for j in range(n):
   y,size,tile,x=struct.unpack_from('>BBHh',maps,at+2+j*6);assert -128<=x<128
   out.extend(struct.pack('>BBHB',y,size,tile,x&255))
  converted.append(out)
  at=struct.unpack_from('>H',dplc,i*2)[0];n=struct.unpack_from('>H',dplc,at)[0];scripts.append(bytes([n])+dplc[at+2:at+2+n*2])
 maps=table(converted);dplc=table(scripts);records=[]
 (FOLDER/'Art.bin').write_bytes(art);(FOLDER/'Mappings.bin').write_bytes(maps);(FOLDER/'Cues.bin').write_bytes(dplc);(FOLDER/'Palette.bin').write_bytes((ref/'Palettes/Main.bin').read_bytes())
 for i in range(count):
  pixels,_,_=render(maps,dplc,art,i,cell=128);points=[(p%128,p//128)for p,v in enumerate(pixels)if v]
  if not points:records.append(dict(frame=i,x=0,y=0,width=0,height=0,pixels=''));continue
  xs,ys=zip(*points);x=min(xs);y=min(ys);w=max(xs)+1-x;w+=w&1;h=max(ys)+1-y
  raw=bytes(pixels[yy*128+xx]for yy in range(y,y+h)for xx in range(x,x+w));records.append(dict(frame=i,x=x-64,y=y-64,width=w,height=h,pixels=raw.hex(),packed_bytes=len(pack_sprite_pairs(bytes((a<<4)|b for a,b in zip(raw[::2],raw[1::2]))))))
 (FOLDER/'Source.json').write_text(json.dumps(dict(source='Sonic 3K',frames=records),separators=(',',':')))
 print(count,'frames',len(art),'art bytes')
 print([(r['frame'],r['width'],r['height'],r.get('packed_bytes'))for r in records if r['width']*r['height']>1612][:40])
if __name__=='__main__':main()
