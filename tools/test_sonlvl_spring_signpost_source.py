"""Selected SonLVL definition/source-art/placement checks; no gameplay calls."""
from pathlib import Path
import configparser,hashlib,json,struct,subprocess,sys
from collections import Counter
from build_title_art import png_pixels
R=Path(__file__).resolve().parents[1];E=R/'SonLVL INI Files'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p in E.glob('obj*.ini'):
 c=configparser.ConfigParser(interpolation=None,strict=False);c.read(p)
 assert not any(s.upper()in('02','41')for s in c.sections()),('Duplicate spring ID',p)
p=E/'Engine/Previews/common/signpost.spr';raw=p.read_bytes();x,y,w,h=struct.unpack_from('<hhHH',raw);colors=struct.unpack_from('<'+str(w*h)+'H',raw,8)
actual={(x+i%w,y+i//w):v for i,v in enumerate(colors)if v}
_,_,sheet=png_pixels(R/'artunc/Objects32X/Signpost Spin.png',alpha=True)
expected={(sx-24,sy-24):0x8000|((red*31+127)//255)|((green*31+127)//255)<<5|((blue*31+127)//255)<<10 for sy,row in enumerate(sheet)for sx,(red,green,blue,alpha)in enumerate(row[:48])if alpha}
assert actual==expected,'Signpost preview differs from supplied source pixels'
counts=Counter();layouts=0
for p in (R/'objpos').glob('*.bin'):
 d=p.read_bytes()
 if len(d)%6:continue
 layouts+=1
 for i in range(0,len(d),6):
  if d[i:i+2]==bytes.fromhex('ffff'):break
  n=d[i+4]&127;assert n not in(2,65),('Legacy spring placement',p,i);counts[n]+=1
migration=json.loads((R/'32x/generated/spring-id-migration.json').read_text());converted=0
for row in migration['converted']:
 p=R/row['file'];d=bytearray(p.read_bytes());assert sha(p)==row['after_sha256'];n=0
 for i in range(0,len(d),6):
  if d[i:i+2]==bytes.fromhex('ffff'):break
  if d[i+4]&127==4:d[i+4]=(d[i+4]&128)|(2 if p.name=='ttz.bin' else 65);n+=1
 assert n==row['converted']and hashlib.sha256(d).hexdigest()==row['before_sha256'],'Coordinates/subtypes/flags changed'
 converted+=n
# Future preview regeneration must preserve the same definitions/cache version.
files=[*E.glob('*.ini'),E/'Engine/Objects.cs',*E.rglob('*.spr')];before={str(p.relative_to(R)):sha(p)for p in files}
subprocess.run([sys.executable,str(R/'tools/build_sonlvl_objects.py')],cwd=R,check=True)
assert all(sha(R/p)==v for p,v in before.items()),'Editor generation is not stable'
report=dict(selected_test=1,status='PASS',signpost_source_pixels=len(actual),signpost_bounds=[x,y,w,h],canonical_spring_id='04',canonical_spring_records=counts[4],layouts_checked=layouts,converted_records=converted,placement_bytes_other_than_ID_unchanged=True,no_duplicate_spring_definitions=True,regeneration_stable=True,gameplay_and_timing_not_run=True)
(R/'32x/generated/sonlvl-spring-signpost-source.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
