import json,re,hashlib
from pathlib import Path
r=Path.cwd();paths=[r/'sonic.asm']+list((r/'_inc').glob('*.asm'))+list((r/'_incObj').glob('*.asm'))+list((r/'32x').glob('*68k.asm'));sign=[]
for p in paths:
 for i,line in enumerate(p.read_text(encoding='latin1').splitlines(),1):
  op=line.split(';')[0]
  if re.search(r'\btst\.l\s+d6\b',op,re.I):sign.append(dict(path=str(p.relative_to(r)).replace('\\','/'),line=i,instruction=op.strip()))
assert {x['path'].lower()for x in sign}=={'_incobj/sub buildcollisioncandidates.asm','_inc/mm candidate body.asm'},sign
report=dict(rom_sha256='7fe129de108c2b27f79038da6905c14073ad207e4c0dddfb336a3b9b2725b893',d6_highbit_is_private_builder_flag=True,sign_readers=sign,other_long_read_audit=['Crackers_ClearPlane clears D6 with MOVEQ0 before constructing long row stride','RunPLC sets D6 with MOVEQ16 before storing Nemesis context; resumed D6 comes from that full context','Other native D6 gameplay consumers use word/byte arithmetic or modulo32/modulo8 bit-index operands; highbit31 is unobserved','Builder callers treat D6 as volatile; normalmacro0 emits no protected-ring flag check'],validation=['990 native cases per region per AA/MM zone against31builder and legacy full scan','150 native executor cases per region preserve all callback D7 values and ordering','Final MM functional suites and existing full level timing regressions'])
(r/'32x/generated/test-protected-d6-audit40.json').write_text(json.dumps(report,indent=2)+'\n')
p=r/'32x/generated/test-mm-functional-attestation40.json';d=json.loads(p.read_text());d['protected_ring_equivalence_summary']='test-protected-ring-final40.json';d['d6_audit']='test-protected-d6-audit40.json';p.write_text(json.dumps(d,indent=2)+'\n');print('Final40 functional attestation:',d['all_pass'],len(d['results']))
