from pathlib import Path
import json,hashlib,struct
r=Path.cwd();g=r/'32x/generated';rom=(r/'TEMPfolder/combi-jaws-cleanup.32x').read_bytes();sha=hashlib.sha256(rom).hexdigest();matrix=json.loads((g/'combi-jaws-matrix.json').read_text());stress=json.loads((g/'combi-cleanup-matrix.json').read_text());resources=json.loads((g/'combi-jaws-cleanup-resources.json').read_text())
for d in(matrix,stress,resources):assert d['passed']and d['rom_sha256']==sha
assert len(matrix['cases'])==72
for c in matrix['cases']:assert c['result']['passed']and c['result']['rom_sha256']==sha
n=0
for c in stress['cases']:
 d=c['result'];assert d['passed']and d['rom_sha256']==sha and not d['jaw_mismatches']and not any(d['stale_pixels_after_handoffs'])and d['md_art_unchanged']
 assert set(d['closing_phases'])==set(d['opening_phases'])==set(d['right_jaw_phases'])=={0,1,2,3}
 n+=len(d['repeated_acquisitions'])
assert n==25
baseline=json.loads((g/'combi-cleanup-baseline.json').read_text());assert not baseline['passed']and any(baseline['stale_pixels_after_handoffs'])
report=dict(status='PASS',rom_sha256=sha,checksum=f'{struct.unpack_from(">H",rom,0x18e)[0]:04X}',selected_test_groups=[1,2,3],resources=resources,gameplay_cases=72,repeat_stress_handoffs=n,stale_pixels_after_handoffs=0,all_four_jaw_phases_both_halves=True,prior_build_failed_residue_probe=True,hub_reset_removed=True,emulator='PicoDrive libretro',baseline='combi-cleanup-baseline.json',stress='combi-cleanup-matrix.json',gameplay='combi-jaws-matrix.json',not_verified=['Direct Fusion confirmation: window capture timeout and unreliable modal/input path','NTSC busy/player/object/HUD/ring-loss/slope timing: not selected','Physical hardware','PAL'])
(g/'combi-jaws-cleanup-verification.json').write_text(json.dumps(report,indent=2)+'\n')
(r/'sonic-engine.32x').write_bytes(rom);(r/'sonic32x.lst').write_bytes((r/'TEMPfolder/combi-jaws-cleanup.lst').read_bytes());(r/'errors32x.txt').write_bytes((r/'TEMPfolder/combi-jaws-cleanup-native.txt').read_bytes())
p=r/'32x/CombiCatcher.md';s=p.read_text().replace('Groups1/2/3','Groups 1/2/3').replace('image is258,276','image is 258,276').replace('gap is3,356','gap is 3,356').replace('remains53,676','remains 53,676').replace('with33,428','with 33,428').replace('remains7,992','remains 7,992').replace('All501','All 501').replace('and16 stale','and 16 stale').replace('passed72','passed 72').replace('completed25','completed 25');p.write_text(s+f'\nPublished ROM SHA-256: `{sha}`; checksum `${report["checksum"]}`. Final record: `generated/combi-jaws-cleanup-verification.json`.\n')
print('Published',sha,report['checksum'],'72 gameplay cases;25 stress handoffs')
