import json,re
from pathlib import Path
x=json.loads(Path('32x/generated/test-bbz-profile6-auto.json').read_text());labels=[(int(a,16),k)for a,k in re.findall(r'^([0-9A-F]{8})[^\n]*?\b([A-Za-z_][\w]*):',Path('TEMPfolder/world-release6.lst').read_text(),re.M)];labels.sort()
def name(pc):
 pc=int(pc,16);a,k=max((a,k)for a,k in labels if a<=pc);return k+'+'+hex(pc-a)
print('initial',x['profile_initial']);print('native',x['native_stalls']);stalls={v[0]for v in x['native_stalls']}
for r in x['details']:
 if r[0]in stalls:print(r[0],r[3:6],r[6],name(r[6]),r[8],r[-1])
