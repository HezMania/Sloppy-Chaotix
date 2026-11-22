import sys,json
from pathlib import Path
sys.path.insert(0,'tools')
from export_chaotix_objects import extract
root=Path.cwd();out=root/'exports/Amazing Arena';state=(out/'chaotix-original.state').read_bytes();result=None;errors={}
for bank in (0,1,2,4,14,17,40,41,54,60,61,72,96,102):
 try:
  d=extract(state,root.parent/'chaotix-master',(bank,))
  if result is None:result=d
  else:result['banks'].update(d['banks'])
  print(bank,len(d['banks'][str(bank)]),sum(f['width']*f['height'] for f in d['banks'][str(bank)]))
 except Exception as e:errors[str(bank)]=str(e);print('UNDECODED',bank,str(e))
(out/'sprites.json').write_text(json.dumps(result,separators=(',',':'))+'\n');(out/'undecoded-banks.json').write_text(json.dumps(errors,indent=2))
