import json,hashlib
from pathlib import Path
r=Path.cwd();p=r/'32x/generated/test-mm-scenery-attestation.json';d=json.loads(p.read_text());rom=r/'TEMPfolder/mm-protected38.32x';sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha=='1a6371803267364377cd5a0e4a62684759493981e8a98acf941462305c12e2d9'
def read(f):return json.loads((r/f).read_text())
# Every final source suite must have completed during this final38 run.
from datetime import datetime
for f in ('32x/generated/test-mm-scenery-report.json','sound/s3k/generated/test-mm-music.json','32x/generated/test-mm-checkpoint-scenery.json','32x/generated/test-mm-stage-loading-auto.json','32x/generated/test-mm-stage-loading-pal.json','32x/generated/test-mm-source-contract.json','32x/generated/test-mm-terrain.json','32x/generated/test-mm-final-packing.json'):
 assert datetime.fromtimestamp((r/f).stat().st_mtime)>=datetime(2026,11,14,18,51),f
d.update(tested_rom=str(rom),rom_sha256=sha,matching_listing=str(r/'TEMPfolder/mm-protected38.lst'),matching_sh2_listing=str(r/'TEMPfolder/mm-protected38-sh2.lst'),native_scenery_both_regions=read('32x/generated/test-mm-scenery-report.json'),music_both_regions=read('sound/s3k/generated/test-mm-music.json'),actual_checkpoint_retry_both_regions=read('32x/generated/test-mm-checkpoint-scenery.json'),stage_selection_loading_retry_progression_both_regions={v:read('32x/generated/test-mm-stage-loading-'+v+'.json') for v in ('auto','pal')},source_contract_and_sonlvl=read('32x/generated/test-mm-source-contract.json'),terrain_original_pixels_and_flags=read('32x/generated/test-mm-terrain.json'))
pack=read('32x/generated/test-mm-final-packing.json');assert pack['verified_rom_sha256']==sha
d['packed_rom_verification']={k:pack[k]for k in('verified_rom_sha256','total_bytes','capacity_bytes','row_atoms','frozen_derived_files_checked_without_writes')}
p.write_text(json.dumps(d,indent=2)+'\n');print('Final38 attestation PASS',sha)
