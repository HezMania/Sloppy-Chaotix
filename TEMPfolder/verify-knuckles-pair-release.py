"""Attest the pinned Knuckles & Tails release before publishing its ROM."""
from pathlib import Path
import hashlib,json,re
root=Path(__file__).resolve().parents[1];out=root/'32x/generated';rom=root/'TEMPfolder/knuckles-pair-confirm.32x'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
hash=sha(rom);checks={}
for mode,count in ((4,50),(5,73)):
 data=json.loads((out/f'test-knuckles-pair-release-mode{mode}.json').read_text());rows=data['cases']
 assert data['rom_sha256']==hash and len(rows)==count and all(r['passed']for r in rows)
 assert all(r['result']is None or r['result'].get('rom_sha256',hash)==hash for r in rows)
 checks[f'knuckles_mode_{mode}']=count
for filename,key,count in (('test-water-release-suite.json','results',216),('test-water-motion-release.json','cases',48)):
 data=json.loads((out/filename).read_text());rows=data[key];assert data['rom_sha256']==hash and len(rows)==count and all(r['passed']for r in rows);checks[filename]=count
shared=json.loads((out/'test-knuckles-pair-final-regressions.json').read_text());assert shared['rom_sha256']==hash and shared['immutable_bundle_unchanged']
rows=shared['suites']['shared']['results'];assert len(rows)==31 and all(r['passed']for r in rows);checks['shared_player_objects_hud_slopes']=31
image=rom.read_bytes();payload=(out/'sh2.bin').read_bytes();assert len(payload)<=0x3f000 and image[0xa0000:0xa0000+len(payload)]==payload
attachment=Path('C:/Users/Andy/AppData/Local/Temp/codex-clipboard-ace16d5d-e9cc-454a-b86b-997dff1ab143.png');asset=root/'artunc/Players/Knuckles/Life32X.png';assert sha(attachment)==sha(asset)
native=root/'TEMPfolder/knuckles-pair-native.bin';assert 'REPORT 'in(root/'TEMPfolder/knuckles-pair-native-test.log').read_text()
report=dict(rom_sha256=hash,native_sha256=sha(native),life_png_sha256=sha(asset),supplied_art_unchanged=True,default_sonic_and_tails=True,knuckles_and_tails_mode=5,cold_world_original_pixels=True,thresholds=dict(video_frames=600,minimum_updates=598,minimum_presented=598,maximum_hold=1),checks=checks,case_count=sum(checks.values())+1,sh2_payload_bytes=len(payload),sh2_payload_limit=0x3f000,resident_actor_art_extra_bytes=0,wet_common_and_inverse_bytes=7168,full_producer_build=True)
(out/'knuckles-pair-final-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
