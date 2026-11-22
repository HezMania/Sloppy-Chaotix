import sys,json
from pathlib import Path
sys.path.insert(0,'tools');from export_chaotix_objects import extract
out=Path('exports/Amazing Arena');s=json.loads((out/'sprites.json').read_text());st=(out/'chaotix-original.state').read_bytes()
for b in (18,20):
 d=extract(st,Path('../chaotix-master'),(b,));s['banks'].update(d['banks']);print(b,len(d['banks'][str(b)]))
(out/'sprites.json').write_text(json.dumps(s,separators=(',',':'))+'\n')
p=Path('TEMPfolder/aa-size-audit.py');t=p.read_text().replace("selected['2']=[41]","selected['20']=[41];selected['18']=[0]");p.write_text(t)
