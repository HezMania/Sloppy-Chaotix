"""Independent source placement and full-S3K-format audit for the opening."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
KINDS=(0xF4,0xFC,0x1D8,0x98,0x9C,0x100,0x1E0)
reports=[]
for section in range(5):
 raw=(REF/f'src/stages/isolated_island/Objects (Intro, {section}).bin').read_bytes();source=list(struct.iter_unpack('>4H',raw[:-2]));expected=[];omitted=[]
 endpoint={0:3232,1:8032,2:3552,3:864}.get(section)
 for x,y,k,s in source:
  if k in KINDS:o,t=0x60+KINDS.index(k),s&255
  elif k==0x24:o,t=0x0E+((s&255)>>4),((s>>8)<<4)|(s&15)
  elif k==0x10C:o,t=0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,7:14,8:6}[s&255]
  elif k==0x164:o,t=4,s>>8
  elif k==0x1C8:o,t=0x0D,0
  elif k==0x274:
   if s!=0xA8 or x!=endpoint:omitted.append([x,y,k,s]);continue
   o,t=0x2F,s
  else:raise AssertionError(('Missing unique/equivalent',section,hex(k)))
  expected.append((x,y,o|128,t))
 expected.sort(key=lambda r:r[0])
 for time in ('morning','day','sunset','night'):
  p=ROOT/f'objpos/island{section+1}-{time}.bin';blob=p.read_bytes();assert blob[-6:]==bytes.fromhex('ffff00000000');actual=list(struct.iter_unpack('>HHBB',blob[:-6]));assert actual==expected,(section,time)
 reports.append(dict(source_section=section,source_sha256=hashlib.sha256(raw).hexdigest(),source_records=len(source),runtime_records=len(expected),cinematic_records_omitted=omitted,stable_equal_x_order=True))
text=(ROOT/'_inc/Island Objects.asm').read_text()
for k in KINDS:assert f'Island_Obj{k:03X}:'in text
assert not re.search(r'\b(?:move|clr|add|sub|and|or|bset|bclr)\w*\.[bwl][^;\n]*,?\$(?:28|29|2A|2B|2C|2D|46|47|48|49)\(a0\)',text,re.I),'Shared field used as raw object scratch'
result=dict(source_placements=sum(r['source_records']for r in reports),runtime_placements=sum(r['runtime_records']for r in reports),all_time_lists=20,source_zero_and_one_have_distinct_camera_sections=True,all_seven_unique_handlers=True,original_unique_render_hardware='32X',shared_s3k_metadata_not_private=True,sections=reports,adaptations=dict(cinematics='Excluded from playable opening; camera-section endpoints use shared results/progression.',buttons='Either actor; two separate latched pressure events required for each door.',anchor='Recalls follower without introducing Chaotix rubber-band physics.',elevator='Momentary source pressure control, source2px velocity and256px stroke; return bounded at original home.'))
out=ROOT/'exports/Isolated Island/object-source-contract.json';out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
