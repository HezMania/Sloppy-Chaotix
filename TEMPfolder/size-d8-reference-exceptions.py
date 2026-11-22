from pathlib import Path
import json,sys
sys.path.insert(0,'tools');from build_32x_cttz import encode_cttz
r=Path.cwd();frames=json.loads((r/'exports/Chaotix Techno Tower/d8-original-scales.json').read_text())['frames'];q=json.loads((r/'32x/generated/cttz-render-source.json').read_text());m={int(k):v for k,v in q['source_color_map'].items()};tot=0
for f in frames:
 if f['inverse']%32 or f['inverse']==256:continue
 p=bytes(m[x]if x else 0 for x in bytes.fromhex(f['pixels']));n=len(encode_cttz(p));tot+=(n+3)&~3;print(f['inverse'],f['width'],f['height'],n)
print('total',tot)
