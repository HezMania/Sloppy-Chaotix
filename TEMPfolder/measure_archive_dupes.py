from pathlib import Path
import sys,re,hashlib
sys.path.insert(0,'tools')
from build_mm_archive_packing import parse
r=Path.cwd();seen={};saved=0;dups=[]
for zone in ('SSZ','AA'):
 for a in parse(r/f'_inc/{zone} Compressed Archive.asm'):
  lines=[v for v in a.lines if v.strip() and v.strip()!='even']
  if len(lines)!=1:continue
  m=re.search(r'incbin "([^"]+)"',lines[0])
  if not m:continue
  b=(r/m[1]).read_bytes();h=hashlib.sha256(b).hexdigest()
  if h in seen:saved+=a.size;dups.append((a.label,seen[h],a.size))
  else:seen[h]=a.label
print('Dedup saves',saved,dups[:20])
