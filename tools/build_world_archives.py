"""Split only generated World native blobs across the available ROM holes."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOW={'World_RowPairs','World_Primary','World_Secondary'}
def main():
 text=(ROOT/'_inc/World Archive.asm').read_text();low=[];high=[];assets=[];lines=text.splitlines(keepends=True);i=0
 while i<len(lines):
  line=lines[i];m=re.match(r'^(\w+):\s*incbin\s+"([^"]+)"',line)
  if m:
   label,file=m.groups();block=line;i+=1
   if i<len(lines)and lines[i].strip()=='even':block+=lines[i];i+=1
   target=low if label in LOW else high;target.append(block);raw=(ROOT/file).read_bytes();assets.append(dict(label=label,file=file,part='low'if label in LOW else'high',bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
  else:high.append(line);i+=1
 assert {a['label']for a in assets if a['part']=='low'}==LOW
 for name,content in(('Low',low),('High',high)):(ROOT/f'_inc/World Archive {name}.asm').write_text('; Generated exact World archive split; normal source archive remains canonical.\n'+''.join(content))
 totals={part:sum(a['bytes']+(a['bytes']&1)for a in assets if a['part']==part)for part in('low','high')};assert totals['low']==23040
 report=dict(binary_bytes=sum(a['bytes']for a in assets),aligned_binary_bytes=totals,assets=assets,low_labels=sorted(LOW),dictionary_headers_in_high=True,asset_bytes_unchanged=True);(ROOT/'32x/generated/world-archive-packing.json').write_text(json.dumps(report,indent=2)+'\n');print('World archive split',totals)
if __name__=='__main__':main()
