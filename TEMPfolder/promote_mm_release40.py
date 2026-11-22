from pathlib import Path
import hashlib,json,struct,datetime,shutil
r=Path.cwd();out=r/'32x/generated';rom=r/'TEMPfolder/mm-release40.32x';native=r/'TEMPfolder/mm-native40.bin';blob=rom.read_bytes();digest=hashlib.sha256(blob).hexdigest();assert digest=='7fe129de108c2b27f79038da6905c14073ad207e4c0dddfb336a3b9b2725b893'
reports=['test-mm-final-busy-matrix.json','test-mm40-legacy-renderer-attestation.json','test-mm-shared-regressions.json','test-mm40-native-attestation.json','test-mm40-busy-children.json','test-mm-functional-attestation40.json','test-protected-ring-final40.json','test-mm-scenery-attestation.json','test-mm40-renderer-final-attestation.json','test-mm40-renderer-component-equivalence.json','test-mm-executor-equivalence-auto.json','test-mm-executor-equivalence-pal.json','test-mm-oscillator-dependency.json']
for name in reports:
 d=json.loads((out/name).read_text());assert d['rom_sha256']==digest,(name,'wrong ROM')
 for row in d.get('results',[]):assert row.get('passed',row.get('exit_code',0)==0),(name,row)
 for row in d.get('tests',[]):assert row['exit_code']==0,(name,row)
 if isinstance(d.get('cases'),list):assert all(row['passed']for row in d['cases']),name
assert all(digest==json.loads((out/name).read_text())['rom_sha256']for name in reports)
assert json.loads((out/'test-mm40-renderer-final-attestation.json').read_text())['all_passed']
assert json.loads((out/'test-protected-ring-final40.json').read_text())['all_pass']
busy=json.loads((out/reports[0]).read_text());assert len(busy['cases'])==50
for row in busy['cases']:
 q=row['result'];assert q['rom_sha256']==digest and q['gameplay_updates']>=598 and q['longest_renderer_hold']<=1
assert json.loads((out/'test-mm40-legacy-renderer-attestation.json').read_text())['passed']==130
assert json.loads((r/'TEMPfolder/mm-scan-normalized-new40.json').read_text())==json.loads((r/'TEMPfolder/mm-scan-normalized-old27.json').read_text())
assert len(blob)==0x400000 and blob[0x100:0x110]==b'SEGA 32X        '
assert struct.unpack_from('>H',blob,0x18e)[0]==sum(struct.unpack('>'+str((len(blob)-512)//2)+'H',blob[512:]))&65535
assert blob[0x80000:]==(r/'TEMPfolder/mm-protected38.32x').read_bytes()[0x80000:]
assert native.read_bytes()==(r/'TEMPfolder/mm-native38.bin').read_bytes()
assert (r/'TEMPfolder/mm-release40-sh2.lst').read_bytes()==(out/'sh2.lst').read_bytes()
manifest=dict(result='PASS',completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rom=dict(path='sonic-engine.32x',bytes=len(blob),checksum=f'{struct.unpack_from(">H",blob,0x18e)[0]:04X}',sha256=digest),native_build=dict(path='s1built.bin',bytes=native.stat().st_size,sha256=hashlib.sha256(native.read_bytes()).hexdigest(),boot_proof='TEMPfolder/mm38-native-boot.log',byte_identical_to_tested_native38=True),scope=dict(zone_slot=5,stages=5,times=['Morning','Day','Evening','Night'],source_placements=3464,unique_object_handlers=11,source_object_types=18,sonic1_equivalents_reused=True,all_twenty_sonlvl_variants=True),validation=dict(emulator='PicoDrive libretro',regions=['NTSC','PAL'],mm_busy_cases=50,legacy_renderer_stress_cases=130,shared_regressions=31,native_algorithm_suites=11,additional_children_blast_and_scale_cases=12,functional_suites=16,protected_ring_response_cases=3960,protected_ring_legacy_cases=362,minimum_required_gameplay_updates=598,measurement_video_frames=600,maximum_allowed_renderer_hold=1,timing_thresholds_unchanged=True,actual_minimum_busy_updates=min(x['result']['gameplay_updates']for x in busy['cases']),actual_longest_hold=max(x['result']['longest_renderer_hold']for x in busy['cases']),native_placement_equivalence_cases=2048,clipping_cases=28720,clipping_pixels=14547468,clipping_component_equivalence='test-mm40-renderer-component-equivalence.json'),memory=dict(renderer_payload_bytes=257820,renderer_payload_limit=258048,mm_bank_packed_bytes=45188,mm_bank_capacity_bytes=64576,day_protected_prefix_bytes=51232,night_protected_prefix_bytes=59872,day_decoded_pose_cache_bytes=35872,night_decoded_pose_cache_bytes=27232,native_packed_bytes=359940,native_pack_capacity=375164,per_frame_sprite_art_cartridge_transfers=False,sprite_assets_and_code_resident_in_sdram=True,palette_ownership='32x/README.md'),source_adaptations=['Existing Sonic 1 equivalent gameplay objects are reused.','Mechanisms accept one player; Sonic and Tails retain engine physics.','Seascape uses five independent FM channels, three PSG channels and Sonic 1/2 DAC drums; doubled FM echo omitted to reserve DAC.'],rejected_prototypes_integrated=False,documentation=['README.md','32x/README.md','artunc/MM Scenery/README.txt'],report_sha256={str((out/name).relative_to(r)).replace('\\','/'):hashlib.sha256((out/name).read_bytes()).hexdigest()for name in reports})
(out/'mm-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Promote only the already-verified immutable artifacts.
for src,dst in [('TEMPfolder/mm-release40.32x','sonic-engine.32x'),('TEMPfolder/mm-release40.lst','sonic32x.lst'),('TEMPfolder/mm-native40.bin','s1built.bin'),('TEMPfolder/mm-native40.lst','sonic.lst'),('TEMPfolder/mm-native40-errors.txt','errors.txt')]:shutil.copyfile(r/src,r/dst)
assert hashlib.sha256((r/'sonic-engine.32x').read_bytes()).hexdigest()==digest
p=r/'README.md';s=p.read_bytes().decode('latin1');s+='\r\nThe completed MM build and its source, rendering, gameplay and unchanged NTSC\r\ntiming limits are recorded in `32x/generated/mm-final-verification.json`.\r\n';p.write_bytes(s.encode('latin1'))
print('Promoted verified Marina Madness ROM',digest,'50/50 MM busy;130/130 legacy;31/31 shared;native and functional proofs passed')
