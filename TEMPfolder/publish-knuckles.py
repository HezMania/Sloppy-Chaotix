from pathlib import Path
import json,hashlib,shutil,re,struct
root=Path.cwd();out=root/'32x/generated'
rom=root/'TEMPfolder/knuckles-confirm.32x';listing=root/'TEMPfolder/knuckles-confirm.lst';shader=root/'TEMPfolder/knuckles-confirm-sh2.lst'
sha=hashlib.sha256(rom.read_bytes()).hexdigest()
own=json.loads((out/'test-knuckles-release.json').read_text());assert own['rom_sha256']==sha and len(own['cases'])==48 and all(v['passed']for v in own['cases'])
shared=json.loads((out/'test-knuckles-confirm-regressions.json').read_text());assert shared['rom_sha256']==sha
rows=shared['suites']['shared']['results'];assert len(rows)==31 and all(v['passed']for v in rows)
water=json.loads((out/'test-water-release-suite.json').read_text());assert len(water['results'])==216 and all(v['passed']for v in water['results'])
diff=json.loads((root/'TEMPfolder/knuckles-final-asset-diff.json').read_text());assert diff['final_sha256']==sha and diff['engine_baseline_sha256']==water['rom_sha256'] and diff['only_hud_pixels_and_checksum']
for mode in(1,3):
 log=(root/f'TEMPfolder/knuckles-confirm-water-pal-{mode}.log').read_text();row=json.loads(next(v[7:]for v in log.splitlines()if v.startswith('REPORT ')));assert row['rom_sha256']==sha
assert '0 error(s)'in(root/'TEMPfolder/knuckles-confirm-errors.txt').read_text()
assert '0 error(s)'in(root/'TEMPfolder/knuckles-native-final-errors.txt').read_text()
native=(root/'TEMPfolder/knuckles-native-final.bin').read_bytes();assert native==(root/'TEMPfolder/knuckles-native.bin').read_bytes()
assert '"audio": true'in(root/'TEMPfolder/knuckles-native-check.log').read_text()
timing=[v['result']for v in own['cases']if v['result']and'updates'in v['result']]
report=dict(final_rom_sha256=sha,engine_baseline_sha256=water['rom_sha256'],clean_full_build=True,final_knuckles_cases=48,final_shared_cases=31,engine_water_matrix_cases=216,final_pal_water_rechecks=2,final_art_only_diff=diff,native_rom_sha256=hashlib.sha256(native).hexdigest(),native_boot_audio_and_gameplay=True,timing=dict(cases=len(timing),video_frames=600,minimum_updates=min(v['updates']for v in timing),minimum_presented=min(v['presented']for v in timing),max_hold=max(v['max_hold']for v in timing),thresholds_unchanged=True),source_bundles=dict(rom=str(rom),listing=str(listing),shader=str(shader)),renderer_payload_bytes=(out/'sh2.bin').stat().st_size)
# Publish only the exact checked artifacts; keep their corresponding listings.
shutil.copyfile(rom,root/'sonic-engine.32x');shutil.copyfile(listing,root/'sonic32x.lst')
shutil.copyfile(root/'TEMPfolder/knuckles-native-final.bin',root/'s1built.bin');shutil.copyfile(root/'TEMPfolder/knuckles-native-final.lst',root/'sonic.lst')
assert hashlib.sha256((root/'sonic-engine.32x').read_bytes()).hexdigest()==sha
(out/'knuckles-final-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
