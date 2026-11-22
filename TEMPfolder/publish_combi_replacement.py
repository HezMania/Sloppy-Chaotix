from pathlib import Path
import json,hashlib,struct
r=Path.cwd();g=r/'32x/generated';rom=(r/'TEMPfolder/combi-replace.32x').read_bytes();sha=hashlib.sha256(rom).hexdigest();matrix=json.loads((g/'combi-replacement-matrix.json').read_text());assert len(matrix)==72 and all(x['passed']for x in matrix)
reports=[]
for row in matrix:
 f=g/f"test-combi-replace-{row['leader']}-{row['choice']}-{row['kind']}-{row['time']}.json"
 d=json.loads(f.read_text());assert d['passed'] and d['rom_sha256']==sha;reports.append(str(f.relative_to(r)))
resources=json.loads((g/'combi-replacement-resources.json').read_text());assert resources['rom_sha256']==sha
musicfiles=[p for p in g.glob('*combi*music*.json')if sha in p.read_text()];assert musicfiles, 'Missing final music evidence'
report=dict(status='PASS',selected_test_groups=[1,2,3],rom='sonic-engine.32x',rom_sha256=sha,checksum=f'{struct.unpack_from(">H",rom,0x18e)[0]:04X}',build_errors=0,full_renderer_build=True,solo_cases=24,ordered_pair_cases=42,manually_swapped_leader_cases=6,resources=resources,case_reports=reports,music_reports=[str(p.relative_to(r))for p in musicfiles],visual_review=['Attached retail video','Lower camera and prizes across four times','All seven cord phases and delivery states','No character names','Knuckles red with blue Sonic previews after a same-hub reload'],not_verified=['NTSC busy/player/object/HUD/ring-loss/slope timing (not selected)','Interactive Fusion/ares','Physical hardware','PAL','Complete original nine-slot staging and cinematics'])
(g/'combi-replacement-verification.json').write_text(json.dumps(report,indent=2)+'\n')
(r/'sonic-engine.32x').write_bytes(rom);(r/'sonic32x.lst').write_bytes((r/'TEMPfolder/combi-replace.lst').read_bytes());(r/'errors32x.txt').write_bytes((r/'TEMPfolder/combi-replace-build.txt').read_bytes())
with (r/'32x/CombiCatcher.md').open('a')as f:f.write(f'\nCurrent ROM SHA-256: `{sha}`; checksum `${report["checksum"]}`.\n')
print('Published',sha,report['checksum'],'cases',len(matrix))
