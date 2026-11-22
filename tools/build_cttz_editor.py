"""Maintain all twenty editable Techno Tower variants in SonLVL."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 meta=json.loads((ROOT/'levels/cttz-import.json').read_text())['levels'];p=ROOT/'SonLVL INI Files/SonLVL.ini'
 text=p.read_text().replace('[Techno Tower Zone]','[Legacy Tower]');marker='\n[Chaotix Techno Tower Level 1 - Morning]'
 if marker in text:text=text[:text.index(marker)]
 for n in range(1,6):
  b=meta[(n-1)*2]['bounds'];(ROOT/f'startpos/cttz{n}.bin').write_bytes(struct.pack('>HH',b[0]+184,b[1]+112))
  for t,time in enumerate(('Morning','Day','Evening','Night')):
   variant='MD'if t<3 else'SN';stem=f'CTTZ{n}-{variant}';objtime=('morning','day','sunset','night')[t]
   text+=f'''
[Chaotix Techno Tower Level {n} - {time}]
objlst=obj.ini|obj.rev01.ini|objGHZ.ini|objCTTZ.ini
levelheightmax=32
tiles=../artnem/{stem} Terrain.bin
blocks=../map16/{stem} Full.bin
blockcmp=Uncompressed
chunks=../map128/{stem} Full.bin
layout=../levels/{stem.lower()}.bin
objects=../objpos/cttz{n}-{objtime}.bin
palette=../palette/Chaotix Techno Tower {n} {time}.bin:0:0:64
startpos=../startpos/cttz{n}.bin:Sonic:Level Start
colindfmt=S2
colindcmp=Uncompressed
colind1=../collide/{stem} Primary.bin
colind2=../collide/{stem} Secondary.bin
'''
 p.write_text(text)
 alternate=ROOT/'SonLVL INI Files/SonLVL.rev00.ini'
 old=alternate.read_text().replace('[Techno Tower Zone]','[Legacy Tower]')
 if marker in old:old=old[:old.index(marker)]
 alternate.write_text(old+text[text.index(marker):])
if __name__=='__main__':main()
