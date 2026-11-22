from pathlib import Path
import json,collections
fs=json.loads(Path('exports/Chaotix Techno Tower/d8-original-scales-flips.json').read_text())['frames'];b={f['inverse']:f for f in fs if f['flip']==0}
for f in fs:
 if f['flip']!=2 or f['inverse']%32 or f['inverse']==256:continue
 a=b[f['inverse']];p=bytes.fromhex(a['pixels']);q=bytes.fromhex(f['pixels']);w=f['width'];h=f['height'];rows=collections.Counter(y for y in range(h)for x in range(w)if p[(h-1-y)*w+x]!=q[y*w+x]);print(f['inverse'],dict(rows))
