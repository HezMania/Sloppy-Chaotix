"""Bind completed object/gameplay proofs to one immutable CTTZ release image."""
import hashlib,json,os
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
image=Path(os.environ['CTTZ_TEST_ROM']).resolve()
sha=hashlib.sha256(image.read_bytes()).hexdigest()
reports={}
for region in ('auto','pal'):
 for kind in ('objects','native-contracts','real-route-matrix','real-route-matrix-alt'):
  name=f'test-cttz-{kind.replace("-alt", "")}-{region}'+('-alt'if kind.endswith('-alt')else'')+'.json'
  path=ROOT/'32x/generated'/name
  report=json.loads(path.read_text());assert report['rom_sha256']==sha,(path,report['rom_sha256'],sha)
  if kind=='objects':assert len(report['checks'])==24
  elif kind=='native-contracts':
   assert tuple(report[k]for k in ('dispatch_cases','strict_source_touch_cases','conveyor_full_actor_bytes_cases','source_full_contact_cases'))==(756,1296,576,512)
   assert report['all_d7_values_preserved']
  else:
   assert len(report['routes'])==(12 if kind.endswith('-alt')else 48)
   for route in report['routes']:
    t=route['timing'];assert t['longest_renderer_hold']<=1 and t['gameplay_updates']>=t['video_frames']-2
    assert all(route[k]for k in ('source_placement','native_player_callbacks','scenery_unfrozen','source_metadata_preserved','standing_owner_valid','postrelease_motion'))
  reports[name]=dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
sequential=ROOT/'32x/generated/test-cttz-real-routes-auto.json'
r=json.loads(sequential.read_text());assert r['rom_sha256']==sha and len(r['routes'])==48
assert max(x['timing']['longest_renderer_hold']for x in r['routes'])<=1
reports[sequential.name]=dict(path=str(sequential),sha256=hashlib.sha256(sequential.read_bytes()).hexdigest())
source=ROOT/'exports/Chaotix Techno Tower/object-source-contract.json'
s=json.loads(source.read_text());assert s['source_placements']==2647 and s['all_eighteen_unique_handlers'] and s['shared_s3k_fields_not_used_as_private']
reports[source.name]=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest())
result=dict(rom_path=str(image),rom_sha256=sha,functional_groups=48,native_cpu_cases=6280,fresh_console_source_routes=120,additional_sequential_source_routes=48,strict_timing_thresholds_unchanged=True,reports=reports)
output=ROOT/'exports/Chaotix Techno Tower/object-gameplay-attestation.json'
output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
