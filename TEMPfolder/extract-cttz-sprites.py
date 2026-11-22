import sys,json,struct
from pathlib import Path
sys.path.insert(0,'tools');from export_chaotix_objects import extract
r=Path.cwd();p=r/'exports/Chaotix Techno Tower';blob=(p/'chaotix-original.state').read_bytes();data=extract(blob,r.parent/'chaotix-master',(17,40,45));at=12
while at+5<len(blob):
 k,n=struct.unpack_from('<BI',blob,at);at+=5
 if k==38:data['palette555']=list(struct.unpack('<256H',blob[at:at+n]))
 at+=n
(p/'sprites.json').write_text(json.dumps(data,separators=(',',':'))+'\n');print({b:len(a)for b,a in data['banks'].items()});print('rawdecodedbytes',sum(sum(f['width']*f['height']for f in a)for a in data['banks'].values()))
