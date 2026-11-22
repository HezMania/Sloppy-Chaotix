import re
from pathlib import Path
s=Path('_inc/World Objects.asm').read_text();defined=set(re.findall(r'^(World_\w+):',s,re.M));refs=set(re.findall(r'\bWorld_\w+\b',s));included='\n'.join(Path(p).read_text()for p in('_inc/World Object Pointers.asm','_inc/World S1 Native Maps.asm','_inc/World Object Data.asm'));defined.update(re.findall(r'^(World_\w+):',included,re.M));print('External World symbols',sorted(refs-defined));print('Has Flash constant', 'WORLD_Frame_Flash' in Path('32x/generated/world-object-ids.asm').read_text())
