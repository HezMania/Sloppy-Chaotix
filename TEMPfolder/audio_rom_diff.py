from pathlib import Path
x=Path('TEMPfolder/combi-seamless.32x').read_bytes();y=Path('TEMPfolder/combi-seamless-muted.32x').read_bytes();d=[i for i,(a,b)in enumerate(zip(x,y))if a!=b];ranges=[];start=last=d[0]
for i in d[1:]:
 if i-last>64:ranges.append((hex(start),hex(last+1)));start=i
 last=i
ranges.append((hex(start),hex(last+1)));print(ranges)
