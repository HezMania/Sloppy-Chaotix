from pathlib import Path
import sys,json
sys.path.insert(0,'tools');from export_chaotix_objects import extract
r=Path.cwd();p=r/'exports/Chaotix Techno Tower';d=json.loads((p/'sprites.json').read_text());extra=extract((p/'chaotix-original.state').read_bytes(),r.parent/'chaotix-master',(18,36));d['banks'].update(extra['banks']);(p/'sprites.json').write_text(json.dumps(d,separators=(',',':'))+'\n');print({k:len(v)for k,v in extra['banks'].items()})
