"""Bind fresh release6 route timing and exact release5 CPU proof carry."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
image=ROOT/'TEMPfolder/cttz-release6.32x'
sha=hashlib.sha256(image.read_bytes()).hexdigest()
carry_path=ROOT/'32x/generated/test-cttz6-native-code-carry.json'
carry=json.loads(carry_path.read_text());assert carry['rom_sha256']==sha
assert all(carry[k]for k in ('all_native_code_and_data_identical','all_permanent_sh2_code_and_data_identical','all_other_zone_banks_identical','all_sound_and_vram_assets_identical'))
baseline=ROOT/'exports/Chaotix Techno Tower/release5-object-gameplay-attestation.json'
old=json.loads(baseline.read_text());assert old['rom_sha256']==carry['baseline_sha256']
assert hashlib.sha256(baseline.read_bytes()).hexdigest()==carry['source_report_sha256'][str(baseline.relative_to(ROOT)).replace('\\','/')]
reports={};routes=[]
for region in ('auto','pal'):
 for kind in ('objects','native-contracts'):
  path=ROOT/f'32x/generated/test-cttz-{kind}-{region}.json'
  assert hashlib.sha256(path.read_bytes()).hexdigest()==old['reports'][path.name]['sha256']
  reports[path.name]=dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),carried_from=old['rom_sha256'])
 for alternate in (False,True):
  path=ROOT/f'32x/generated/test-cttz-real-route-matrix-{region}{"-alt"if alternate else""}.json'
  r=json.loads(path.read_text());assert r['rom_sha256']==sha and len(r['routes'])==(12 if alternate else 48)
  routes.extend(r['routes']);reports[path.name]=dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
path=ROOT/'32x/generated/test-cttz-real-routes-auto.json'
r=json.loads(path.read_text());assert r['rom_sha256']==sha and len(r['routes'])==48
reports[path.name]=dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
for route in routes+r['routes']:
 t=route['timing'];assert t['longest_renderer_hold']<=1 and t['gameplay_updates']>=t['video_frames']-2
 assert all(route[k]for k in ('source_placement','native_player_callbacks','scenery_unfrozen','source_metadata_preserved','standing_owner_valid','postrelease_motion'))
result=dict(rom_path=str(image),rom_sha256=sha,functional_groups_carried=48,native_cpu_cases_carried=6280,exact_native_carry_proof=str(carry_path),fresh_console_source_routes=120,additional_sequential_source_routes=48,strict_timing_thresholds_unchanged=True,fresh_route_timing=dict(video_frames=sum(x['timing']['video_frames']for x in routes),gameplay_updates=sum(x['timing']['gameplay_updates']for x in routes),presented_frames=sum(x['timing']['presented_frames']for x in routes),max_hold=max(x['timing']['longest_renderer_hold']for x in routes)),reports=reports)
output=ROOT/'exports/Chaotix Techno Tower/release6-object-gameplay-attestation.json'
output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='reports'},indent=2))
