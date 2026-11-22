import json,struct
from pathlib import Path
ids={v:k for k,v in json.loads(Path('levels/ssz-object-ids.json').read_text()).items()};rows=[]
for f in Path('objpos').glob('ssz*.bin'):
 raw=f.read_bytes();objects=[]
 for o in range(0,len(raw)-6,6):
  x,y,k,sub=struct.unpack_from('>HHBB',raw,o)
  k&=127
  if k in ids:objects.append(dict(x=x,y=y&4095,kind=ids[k],sub=sub))
 best=[];center=None
 for a in objects:
  for b in objects:
   cx=a['x']+160;cy=b['y']+112
   visible=[p for p in objects if cx-288<=p['x']<=cx+288 and cy-240<=p['y']<=cy+240]
   if len(visible)>len(best):best=visible;center=(cx,cy)
 rows.append(dict(layout=f.stem,count=len(best),center=center,objects=best))
rows.sort(key=lambda x:-x['count']);Path('32x/generated/ssz-source-density-expanded.json').write_text(json.dumps(rows,indent=2))
for r in rows[:8]:print(r)
