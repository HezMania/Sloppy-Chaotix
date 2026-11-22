from pathlib import Path
import json,collections
frames=json.loads(Path('exports/Chaotix Techno Tower/d8-original-scales-flips.json').read_text())['frames'];base={f['inverse']:f for f in frames if f['flip']==0};counts=collections.Counter();worst={}
for f in frames:
 b=base[f['inverse']];p=bytes.fromhex(b['pixels']);a=bytes.fromhex(f['pixels']);w=b['width'];h=b['height'];expect=bytes(p[(h-1-y if f['flip']&2 else y)*w+(w-1-x if f['flip']&1 else x)]for y in range(h)for x in range(w));n=sum(x!=y for x,y in zip(a,expect));counts[f['flip']]+=n>0;worst[f['flip']]=max(n,worst.get(f['flip'],0))
print('nonmirrorCases',counts,'maxpixelErrors',worst)
