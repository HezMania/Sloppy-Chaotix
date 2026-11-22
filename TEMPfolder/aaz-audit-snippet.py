import re,struct,collections,json
from pathlib import Path
ref=Path('../chaotix-master');s=(ref/'src/main.asm').read_text();handlers=re.findall(r'^\s*dc.l\s+(\w+)',s.split('StageObjects:',1)[1],re.M)[:256];ids=collections.Counter()
for f in (ref/'src/stages/amazing_arena').glob('Objects ([1-5], *.bin'):
 for x,y,k,sub in struct.iter_unpack('>4H',f.read_bytes()[:-2]):ids[k]+=1
print([(hex(k),handlers[k//4],n) for k,n in sorted(ids.items())])
for k in sorted(ids):
 label=handlers[k//4];a=s.find('\n'+label+':');print('\n',hex(k),label,s[a:a+850])
