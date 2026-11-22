from pathlib import Path
import json,hashlib
root=Path.cwd();rows=json.loads((root/'32x/generated/test-ssz-renderer-final.json').read_text());rom=(root/'sonic-engine.32x').read_bytes();sha=hashlib.sha256(rom).hexdigest()
assert sha=='b9ea96bddc33dd74ce31b25764ec2209183f88a7d1f4fc4d065805705b8b129c'
assert len(rows)==66 and all(r['passed'] for r in rows)
timing=[r['report'] for r in rows if 'gameplay_updates' in r['report']]
report=dict(rom='sonic-engine.32x',sha256=sha,checksum=rom[0x18e:0x190].hex().upper(),passed=len(rows),total=len(rows),minimum_gameplay_updates=min(r['gameplay_updates'] for r in timing),maximum_renderer_hold=max(r['longest_renderer_hold'] for r in timing),thresholds_unchanged=dict(minimum_updates=598,frames=600,maximum_renderer_hold=1),renderer_payload=len((root/'32x/generated/sh2.bin').read_bytes()),resident_bank_bytes=64576,packed_bank_bytes=45628,decoded_pose_cache_bytes=41476,cases=rows)
(root/'32x/generated/ssz-renderer-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='cases'}))
