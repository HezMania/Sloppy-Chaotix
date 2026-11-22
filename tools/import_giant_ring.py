"""One-time exact Sonic 1 giant-ring art import; normal builds use local files."""
from pathlib import Path
import struct,json,subprocess
from export_sonic_sprites import render
ROOT=Path(__file__).resolve().parents[1]
def main():
 ref=ROOT.parent/'Sonic 1';out=ROOT/'artunc/Objects32X/Giant Ring';out.mkdir(exist_ok=True)
 (out/'Art.bin').write_bytes((ref/'artunc/Giant Ring.bin').read_bytes());(out/'Mappings.asm').write_bytes((ref/'_maps/Giant Ring.asm').read_bytes());(out/'build.asm').write_text(' org 0\n include "artunc/Objects32X/Giant Ring/Mappings.asm"\n')
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(out/'build.asm')+','+str(out/'Mappings.bin')],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 art=(out/'Art.bin').read_bytes();mapping=(out/'Mappings.bin').read_bytes()
 entries=[((min(16,len(art)//32-n)-1)<<12)|n for n in range(0,len(art)//32,16)];cue=bytes([len(entries)])+struct.pack('>'+str(len(entries))+'H',*entries);dplc=struct.pack('>4H',8,8,8,8)+cue
 frames=[];primitives=[];models=[];lookup={}
 for i in range(4):
  pixels,_,pieces=render(mapping,dplc,art,i,cell=64);frames.append(dict(x=-32,y=-32,width=64,height=64,pixels=pixels.hex()))
  parts=[]
  for piece in pieces:
   tile=int(piece['tile_word'],16);base=tile&0x7ff;w=piece['width_tiles'];h=piece['height_tiles'];key=(base,w,h)
   if key not in lookup:
    raw=[]
    for y in range(h*8):
     for x in range(w*8):
      at=(base+(x//8)*h+y//8)*32+(y%8)*4+(x%8)//2
      raw.append((art[at]>>(0 if x&1 else 4))&15)
    lookup[key]=len(primitives);primitives.append(dict(width=w*8,height=h*8,pixels=bytes(raw).hex()))
   parts.append([piece['x'],piece['y'],lookup[key],(tile>>11)&3])
  models.append(parts)
 pal=(ref/'palette/Green Hill Zone.bin').read_bytes()[:32];(out/'Palette.bin').write_bytes(pal)
 print('indices',sorted(set(v for f in frames for v in bytes.fromhex(f['pixels']))),'palette',struct.unpack('>16H',pal))
 (out/'Source.json').write_text(json.dumps(dict(source='Sonic 1 giant ring; original mappings/art and GHZ palette line 1',frames=frames,primitives=primitives,models=models),separators=(',',':'))+'\n')
if __name__=='__main__':main()
