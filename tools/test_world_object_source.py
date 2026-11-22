"""Independent World placement/program/hardware and native mapping contract."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
raw=(REF/'src/stages/world_entrance/Objects.bin').read_bytes();rows=list(struct.iter_unpack('>4H',raw[:-2]));expected=[]
for x,y,kind,sub in rows:
 assert kind in(0x270,0x274)
 expected.append((x,y,0xE0 if kind==0x270 else 0xE1,sub))
expected.sort(key=lambda r:r[0])
for time in('morning','day','sunset','night'):
 b=(ROOT/f'objpos/world-{time}.bin').read_bytes();assert b[-6:]==bytes.fromhex('ffff00000000');assert list(struct.iter_unpack('>HHBB',b[:-6]))==expected
source=(ROOT/'_inc/World Objects.asm').read_text()
assert not re.search(r'\b(?:move|clr|add|sub|and|or|bset|bclr)\w*\.[bwl][^;\n]*,?\$(?:28|29|2A|2B|2C|2D|46|47|48|49)\(a0\)',source,re.I),'Shared S3K field used as raw private scratch'
programs=[];body=source.split('World_Programs:\n',1)[1].split('World_Hidden:',1)[0]
for line in body.splitlines():
 if line.strip().startswith('dc.l'):programs.extend(line.strip()[5:].split(','))
assert len(programs)==45
for x,y,k,s in rows:
 if k==0x274:assert programs[s//4].strip()+':'in source,('Unimplemented actual placed program',hex(s))
assert 'World_RequestCharacterMode'not in source
assert 'World_DefaultPrizes'not in source
assert 'World_ClawChildTypes:dc.w $40,$44,$5C,$70'in source
assert programs[0x70//4].strip()=='World_ClawArrow' and programs[0x74//4].strip()=='World_Hidden'
md=json.loads((ROOT/'artunc/World Scenery/native-decoration-runtime.json').read_text());converted=json.loads((ROOT/'artunc/World Scenery/native-s1-maps.json').read_text())
report=dict(source_sha256=hashlib.sha256(raw).hexdigest(),source_records=len(rows),runtime_records_each_time=len(expected),times=4,all_original_subtypes_preserved=True,stable_equal_x_order=True,source_program_count=len(programs),decorative_only_no_capture_or_character_request=True,original_idle_children=['40 MD topmount/palette clocks','44 original16px cord','5C raw91 frame2','70 originalblinkingarrow'],shared_s3k_fields_preserved=True,native_source_map_count=len(md['maps']))
(ROOT/'exports/World Entrance/object-source-contract.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
