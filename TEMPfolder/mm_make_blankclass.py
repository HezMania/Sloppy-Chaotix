from pathlib import Path
import json,struct
r=Path.cwd();m=json.loads((r/'levels/mm-runtime-chunks.json').read_text());assert m['classified'];bad=[]
for stem,c in m['variants'].items():
 raw=(r/f'map128/{stem} Full.bin').read_bytes();index=(r/f'collide/{stem} Primary.bin').read_bytes()
 for old,new in c['old_to_runtime'].items():
  if new<128 and any(w&0x2000 and index[w&1023]for w, in struct.iter_unpack('>H',raw[int(old)*128:(int(old)+1)*128])):bad.append((stem,old,new))
assert not bad,bad
p=Path('TEMPfolder/mm_blankchunks_profile31.py');s=p.read_text().replace('cmpi.w #128,d1','cmpi.w #$4000,d1');s=s.replace('MM_Blank{dimension}Chunk:\n cmpa.w','MM_Blank{dimension}Chunk:\n cmpi.w #{12 if dimension==\u0027Floor\u0027 else 13},d5\n bne.w {prefix}_Raw\n cmpa.w');s=s.replace('mm-blankchunks-','mm-blankclass-');Path('TEMPfolder/mm_blankclass_profile31.py').write_text(s);print('all10variants primarydecorativechunks have no sidecollision blocks')
