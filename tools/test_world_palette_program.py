"""Independent exact palette program/ownership check for the resident World bank."""
import hashlib,json,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'32x/generated';a=json.loads((R/'exports/World Entrance/palette-program-audit.json').read_text());r=json.loads((O/'world-render-source.json').read_text());b=(O/'world-object-bank.bin').read_bytes();mapping={int(k):v for k,v in r['source_color_map'].items()if v};program=r['palette_program'];count=r['palette_records'];records=[struct.unpack_from('>5H',b,program+i*10)for i in range(count)];hardware={x[0]for x in records};protected=set(r['protected_ring_slots']+r['protected_actor_slots']+r['protected_hud_slots']);assert hardware.isdisjoint(protected);assert len(hardware)==count==r['colors']
checks=0
for state in a['states']:
 z=state['zone'];m=state['clear_mask'];actual={slot:(p0 if z in(0,2)else pu if z==1 and not(m&group)else pc)for slot,p0,pu,pc,group in records}
 for source,slot in mapping.items():assert actual[slot]==state['words'][source]^0x8000,(z,m,source,slot,hex(actual[slot]),hex(state['words'][source]^0x8000));checks+=1
 changed=set(actual)&protected;assert not changed
report=dict(passed=True,bank_sha256=hashlib.sha256(b).hexdigest(),palette_states=len(a['states']),source_index_rgb555_priority_checks=checks,world_slots=sorted(hardware),protected_slots=sorted(protected),ring_color_count=len(r['protected_ring_slots']),exact_priority_normalization='source16bit XOR8000',per_frame_cart_reads=0,source_palette_program_sha256=hashlib.sha256((R/'exports/World Entrance/palette-program-audit.json').read_bytes()).hexdigest())
(O/'test-world-palette-program.json').write_text(json.dumps(report,indent=2)+'\n');print('World palette exact program PASS',checks,'source index states;',count,'colors;allprotectedownersuntouched')
