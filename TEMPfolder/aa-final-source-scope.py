from pathlib import Path
import re,collections,struct,json
s=Path('../chaotix-master/src/main.asm').read_text()
for label in ('sub_8B610E','sub_8B5DB2','sub_8B5E46'):
 a=s.index('\n'+label+':');print(s[a:a+650])
# Original parent-density including all stage-specific logic/render objects.
common={0x24,0x30,0x54,0x58,0x5c,0x60,0x10c,0x164,0x1c8};rows=[]
for p in Path('../chaotix-master/src/stages/amazing_arena').glob('Objects ([1-5], *.bin'):
 objects=[dict(x=x,y=y,kind=hex(k),subtype=sub) for x,y,k,sub in struct.iter_unpack('>4H',p.read_bytes()[:-2]) if k not in common and k not in(4,12,0x274)]
 best=[];cx=cy=0
 for a in objects:
  for b in objects:
   visible=[q for q in objects if a['x']<=q['x']<=a['x']+320 and b['y']<=q['y']<=b['y']+224]
   if len(visible)>len(best):best=visible;cx=a['x'];cy=b['y']
 rows.append(dict(source_file=p.name,max_parent_origins=len(best),camera=[cx,cy],objects=best))
Path('exports/Amazing Arena/source-density.json').write_text(json.dumps(rows,indent=2))
print('DENSITY',[(r['source_file'],r['max_parent_origins']) for r in rows])
