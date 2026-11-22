import sys,json
from pathlib import Path
sys.path.insert(0,'tools');from export_chaotix_objects import extract
out=Path('exports/Amazing Arena');s=json.loads((out/'sprites.json').read_text());d=extract((out/'chaotix-original.state').read_bytes(),Path('../chaotix-master'),(18,));s['banks'].update(d['banks'])
b=json.loads(Path('artunc/BBZ Chaotix/sprites.json').read_text());s['banks']['20']=b['banks']['20'];print('bank20frame41',s['banks']['20'][41])
(out/'sprites.json').write_text(json.dumps(s,separators=(',',':'))+'\n');p=Path('TEMPfolder/aa-size-audit.py');t=p.read_text().replace("selected['2']=[41]","selected['20']=[41];selected['18']=[0]");p.write_text(t)
