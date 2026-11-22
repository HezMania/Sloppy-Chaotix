"""Add only five Island sections to both editor profiles, preserving all other levels."""
import json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 meta=json.loads((ROOT/'levels/island-import.json').read_text())['levels'][::2];section=''
 for info in meta:
  n,b=info['level'],info['bounds'];phase=info['source_level'];time=max(0,phase-1);name=('Morning','Day','Evening','Night')[time]
  (ROOT/f'startpos/island{n}.bin').write_bytes(struct.pack('>HH',b[0]+184,b[1]+112))
  section+=f'''\n[Isolated Island Opening {n}]
objlst=obj.ini|obj.rev01.ini|objGHZ.ini|objIsland.ini
levelheightmax=32
tiles=../artunc/Island Shared Terrain.bin
tilecmp=Uncompressed
blocks=../map16/Island Shared Full.bin
blockcmp=Uncompressed
chunks=../map128/Island Shared Full.bin
layout=../levels/island{n}-md.bin
objects=../objpos/island{n}-morning.bin
palette=../palette/Isolated Island {n} {name}.bin:0:0:64
startpos=../startpos/island{n}.bin:Sonic:Level Start
colindfmt=S2
colindcmp=Uncompressed
colind1=../collide/Island Primary.bin
colind2=../collide/Island Secondary.bin
'''
 for name in('SonLVL.ini','SonLVL.rev00.ini'):
  path=ROOT/'SonLVL INI Files'/name;text=path.read_text();old=[s for s in re.findall(r'^\[(.*?)\]',text,re.M)if not s.startswith('Isolated Island Opening ')]
  text=re.sub(r'(?ms)^\[Isolated Island Opening \d+\]\n.*?(?=^\[|\Z)','',text).rstrip()+'\n'+section
  assert [s for s in re.findall(r'^\[(.*?)\]',text,re.M)if not s.startswith('Isolated Island Opening ')]==old
  path.write_text(text)
 print('Both SonLVL profiles preserve existing sections and add5 Island openings with shared editable art/maps')
if __name__=='__main__':main()
