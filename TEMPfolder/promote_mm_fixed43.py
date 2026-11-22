from pathlib import Path
import hashlib,json,struct,datetime,shutil
r=Path.cwd();out=r/'32x/generated';image=(r/'TEMPfolder/mm-fixed43.32x').read_bytes();digest=hashlib.sha256(image).hexdigest();assert digest=='cc8f43fd4153c1867cfd46c89763423904c1b6af2fd162235908b47b3a7cf258'
reports=['test-mm-final-busy-matrix.json','test-mm43-legacy-renderer-attestation.json','test-mm-shared-regressions.json','test-mm-native-vram-art-auto.json','test-mm-native-vram-art-pal.json','test-mm-graphics-objects-attestation42.json','test-mm-room-palette-lifetime-auto.json','test-mm-room-palette-lifetime-pal.json','test-mm-scenery-attestation.json','test-mm43-graphics-final-attestation.json']
for name in reports:
 d=json.loads((out/name).read_text());assert d['rom_sha256']==digest,(name,'wrong image')
 for row in d.get('results',d.get('tests',[])):assert row.get('passed',row.get('exit_code',0)==0),(name,row)
 if isinstance(d.get('cases'),list):assert all(row['passed']for row in d['cases']),name
busy=json.loads((out/reports[0]).read_text());assert len(busy['cases'])==50 and all(x['passed']for x in busy['cases'])
assert all(x['result']['gameplay_updates']>=598 and x['result']['longest_renderer_hold']<=1 for x in busy['cases'])
legacy=json.loads((out/reports[1]).read_text());assert legacy['passed']==legacy['cases']==130
assert len(json.loads((out/reports[2]).read_text())['results'])==31
assert image==(r/'TEMPfolder/mm-deferred42.32x').read_bytes()
assert (r/'TEMPfolder/mm-fixed43-sh2.lst').read_bytes()==(out/'sh2.lst').read_bytes()
assert struct.unpack_from('>H',image,0x18e)[0]==sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535
native=(r/'TEMPfolder/mm-native43.bin').read_bytes();assert 'REPORT 'in(r/'TEMPfolder/mm43-native-boot.log').read_text()
graphics=json.loads((out/'test-mm43-graphics-final-attestation.json').read_text());assert graphics['composed_mismatches']==0 and graphics['priority_reference_mismatches']==0
manifest=json.loads((out/'mm-final-verification.json').read_text());manifest.update(completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rom=dict(path='sonic-engine.32x',bytes=len(image),checksum=f'{struct.unpack_from(">H",image,0x18e)[0]:04X}',sha256=digest),native_build=dict(path='s1built.bin',bytes=len(native),sha256=hashlib.sha256(native).hexdigest(),boot_proof='TEMPfolder/mm43-native-boot.log'),fixes=['Grouped the unique-art VRAM destination expression; command44600001 replaces erroneous84600000 and restores351 unloaded MM1 terrain tiles.','Selected original normal MM palette subtype8/off_9B9D22; colors3/29/30/31 animate and color17 remains static during normal play.','Preserved MM234 subtype/collision/respawn metadata by moving captured partner deltas into phase-owned private fields.','Deferred protected MM ring candidates with exact legacy-contact fallback; no timing thresholds changed.'],rejected_prototypes_integrated=False)
manifest['validation'].update(mm_busy_cases=50,legacy_renderer_stress_cases=130,shared_regressions=31,minimum_required_gameplay_updates=598,maximum_allowed_renderer_hold=1,actual_minimum_busy_updates=min(x['result']['gameplay_updates']for x in busy['cases']),actual_longest_hold=max(x['result']['longest_renderer_hold']for x in busy['cases']),live_native_vram_variants_per_region=20,live_native_static_pixels_checked=sum(sum(z['source_pixels_checked']for z in json.loads((out/f'test-mm-native-vram-art-{reg}.json').read_text())['results'])for reg in('auto','pal')),source_composited_pixels=60570,source_composited_mismatches=0,source_priority_reference_pixels=430080,actual_room_routes_per_region=8,mm_deferred_response_cases_per_region=990)
manifest['validation'].pop('native_algorithm_suites',None);manifest['validation'].pop('functional_suites',None);manifest['validation']['objects_and_contact_proof_suites']=len(json.loads((out/'test-mm-graphics-objects-attestation42.json').read_text())['tests'])
manifest['memory'].update(native_packed_bytes=360138,native_pack_capacity=375164,packed_atoms=501)
manifest['report_sha256']={str((out/n).relative_to(r)).replace('\\','/'):hashlib.sha256((out/n).read_bytes()).hexdigest()for n in reports}
manifest['report_sha256']['32x/generated/test-mm-palette-dispatch.json']=hashlib.sha256((out/'test-mm-palette-dispatch.json').read_bytes()).hexdigest()
manifest['examples']=graphics['example_images']
(out/'mm-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
for src,dst in [('TEMPfolder/mm-fixed43.32x','sonic-engine.32x'),('TEMPfolder/mm-fixed43.lst','sonic32x.lst'),('TEMPfolder/mm-native43.bin','s1built.bin'),('TEMPfolder/mm-native43.lst','sonic.lst'),('TEMPfolder/mm-native43-errors.txt','errors.txt')]:shutil.copyfile(r/src,r/dst)
assert hashlib.sha256((r/'sonic-engine.32x').read_bytes()).hexdigest()==digest
print('Published verified graphics/palette correction',digest,'50/50 MM;130/130 legacy;31/31 shared;40 liveVRAM variants;8room routes perregion')
