"""Add one World Entrance editor section without changing existing levels."""
import json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 meta=[dict(level=1,bounds=json.loads((ROOT/'levels/world-import.json').read_text())['bounds'],source_level=2)];section=''
 for info in meta:
  n,b=info['level'],info['bounds'];phase=info['source_level'];time=max(0,phase-1);name=('Morning','Day','Evening','Night')[time]
  (ROOT/f'startpos/world.bin').write_bytes(struct.pack('>HH',b[0]+184,b[1]+112))
  section+=f'''\n[World Entrance]
objlst=obj.ini|obj.rev01.ini|objGHZ.ini|objWorld.ini
levelheightmax=32
tiles=../artunc/World Shared Terrain.bin
tilecmp=Uncompressed
blocks=../map16/World Shared Full.bin
blockcmp=Uncompressed
chunks=../map128/World Shared Full.bin
layout=../levels/world.bin
objects=../objpos/world-day.bin
palette=../palette/World Entrance {name}.bin:0:0:64
startpos=../startpos/world.bin:Sonic:Level Start
colindfmt=S2
colindcmp=Uncompressed
colind1=../collide/World Primary.bin
colind2=../collide/World Secondary.bin
'''
 for name in('SonLVL.ini','SonLVL.rev00.ini'):
  path=ROOT/'SonLVL INI Files'/name;text=path.read_text();old=[s for s in re.findall(r'^\[(.*?)\]',text,re.M)if not s.startswith('World Entrance')]
  text=re.sub(r'(?ms)^\[World Entrance\]\n.*?(?=^\[|\Z)','',text).rstrip()+'\n'+section
  assert [s for s in re.findall(r'^\[(.*?)\]',text,re.M)if not s.startswith('World Entrance')]==old
  path.write_text(text)
 print('Both SonLVL profiles preserve existing sections and add World Entrance with shared editable art/maps')
if __name__=='__main__':main()
