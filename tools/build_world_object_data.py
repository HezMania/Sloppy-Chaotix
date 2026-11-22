"""Copy exact original World decorative motion records; references stay read-only."""
import re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
rom=(REF/'out/chaotix.32x').read_bytes();listing=(REF/'out/chaotix.lst').read_text(errors='replace')
def offset(label):return int(re.search(r'^([0-9A-F]{8}) +'+label+':',listing,re.M)[1],16)-0x700000
parts=[]
for label,size,name in(('unk_9BECD6',14*6,'Clouds'),('unk_9BEC96',8*8,'Stars')):
 raw=rom[offset(label):offset(label)+size];(ROOT/f'misc/World {name}.bin').write_bytes(raw);parts.append(f'World_Source{name}: incbin "misc/World {name}.bin"')
(ROOT/'_inc/World Object Data.asm').write_text('; Exact original asset-bank decorative motion records.\n'+'\n'.join(parts)+'\n even\n')
print('World source fast-star84bytes/drifting-cloud64bytes copied exactly.')
