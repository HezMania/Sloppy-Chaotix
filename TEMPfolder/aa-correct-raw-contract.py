import sys,json
from pathlib import Path
sys.path.insert(0,'tools');from export_chaotix_objects import extract
out=Path('exports/Amazing Arena');s=json.loads((out/'sprites.json').read_text())
for b in (21,23,36,95):
 try:
  d=extract((out/'chaotix-original.state').read_bytes(),Path('../chaotix-master'),(b,));s['banks'].update(d['banks']);print(b,len(d['banks'][str(b)]))
 except Exception as e:print('UNLOADED',b,str(e))
(out/'sprites.json').write_text(json.dumps(s,separators=(',',':'))+'\n')
