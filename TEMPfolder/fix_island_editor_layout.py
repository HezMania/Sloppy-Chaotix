from pathlib import Path
import struct,hashlib
p=Path('tools/import_island.py');s=p.read_text().replace('def main():','''def editor_layout(fg,bg,base):
 data=bytearray(layout(fg,bg,base))
 for row in range(len(bg),64):struct.pack_into('>H',data,10+row*4,0)
 return bytes(data)
def main():''').replace('=layout(*planes,0x8000)','=editor_layout(*planes,0x8000)').replace('=layout([[0]*len(planes[0][0])','=editor_layout([[0]*len(planes[0][0])');p.write_text(s)
for folder in('levels','levels/regions'):
 for path in Path(folder).glob('island[1-5]-[ms][dn].bin'):
  raw=bytearray(path.read_bytes());h=struct.unpack_from('>H',raw,6)[0]
  for row in range(h,64):struct.pack_into('>H',raw,10+row*4,0)
  path.write_bytes(raw)
p=Path('tools/build_island_stage_config.py');s=p.read_text().replace("f'levels/island{n}-{v.lower()}.bin'","f'levels/island{n}-md.bin'").replace("f'levels/regions/island{n}-{v.lower()}.bin'","f'levels/regions/island{n}-md.bin'");p.write_text(s)
files=list(Path('artunc').glob('Island*Packed*.kos'));before={str(f):hashlib.sha256(f.read_bytes()).hexdigest()for f in files};Path('TEMPfolder/island-native-layouts-before.json').write_text(__import__('json').dumps(before))
