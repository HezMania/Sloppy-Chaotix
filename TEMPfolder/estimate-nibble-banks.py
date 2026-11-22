import sys,json
from pathlib import Path
sys.path.insert(0,'tools');from build_32x_ssz import rle,unrle
for prefix in ('ssz','aa'):
 d=json.loads(Path(f'32x/generated/{prefix}-render-source.json').read_text());bank=Path(f'32x/generated/{prefix}-object-bank.bin').read_bytes();seen=set();old=total=frames=0
 for f in d['frames'].values():
  off=f['offset'];n=f['width']*f['height']
  if off in seen:continue
  seen.add(off);raw=unrle(bank[d['pixel_base']+off:],n);normal=1+len(rle(raw));old+=len(rle(raw));packed=normal
  colors=sorted(set(raw)|{0})
  if len(colors)<=16 and len(raw)%2==0:
   lookup={v:i for i,v in enumerate(colors)};pairs=bytes((lookup[a]<<4)|lookup[b] for a,b in zip(raw[::2],raw[1::2]));packed=17+len(rle(pairs))
   if packed<normal:frames+=1
  total+=min(normal,packed)
 print(prefix,'old',old,'mixed',total,'saved',old-total,'nibbleframes',frames)
