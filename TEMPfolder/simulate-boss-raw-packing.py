import json
from pathlib import Path
r=json.loads(Path('32x/generated/boss-arena-packing.json').read_text())
holes=[(h['start'],h['limit'])for h in r['holes']]
for delta in(7652,8192):
 data=[dict(a)for a in r['atoms']]
 for a in data:
  if a['label']=='CB_Bank_cttz':a['bytes']+=delta
 curs=[a for a,b in holes];placed=[];failed=None
 for a in sorted(data,key=lambda x:(-x['bytes'],x['label'])):
  align=64 if a['label']=='CB_ArenaRowPairs'else 2;choices=[]
  for i,(lo,hi)in enumerate(holes):
   at=(curs[i]+align-1)&-align
   if at+a['bytes']<=hi:choices.append((hi-at-a['bytes'],i,at))
  if not choices:failed=(a['label'],a['bytes']);break
  _,i,at=min(choices);curs[i]=(at+a['bytes']+1)&~1;placed.append(dict(label=a['label'],start=at,end=at+a['bytes'],bytes=a['bytes']))
 print(dict(delta=delta,fit=failed is None,failed=failed,free=[hi-c for c,(lo,hi)in zip(curs,holes)],cttz=next((x for x in placed if x['label']=='CB_Bank_cttz'),None)))

