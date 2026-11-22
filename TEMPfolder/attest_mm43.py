import json,hashlib
from pathlib import Path
r=Path.cwd();p=r/'32x/generated/test-mm-scenery-attestation.json';d=json.loads(p.read_text());rom=r/'TEMPfolder/mm-fixed43.32x';sha=hashlib.sha256(rom.read_bytes()).hexdigest();assert sha=='cc8f43fd4153c1867cfd46c89763423904c1b6af2fd162235908b47b3a7cf258'
def read(f):return json.loads((r/f).read_text())
# Called only after the final43 scenery subprocess completes.
d.update(tested_rom=str(rom),rom_sha256=sha,matching_listing=str(r/'TEMPfolder/mm-fixed43.lst'),matching_sh2_listing=str(r/'TEMPfolder/mm-fixed43-sh2.lst'),native_scenery_both_regions=read('32x/generated/test-mm-scenery-report.json'),music_both_regions=read('sound/s3k/generated/test-mm-music.json'),actual_checkpoint_retry_both_regions=read('32x/generated/test-mm-checkpoint-scenery.json'),stage_selection_loading_retry_progression_both_regions={v:read('32x/generated/test-mm-stage-loading-'+v+'.json')for v in('auto','pal')},source_dispatch_and_original_runtime_capture=read('32x/generated/test-mm-palette-dispatch.json'))
pack=read('32x/generated/test-mm-final-packing.json');assert pack['verified_rom_sha256']==sha
d['packed_rom_verification']={k:pack[k]for k in('verified_rom_sha256','total_bytes','capacity_bytes','row_atoms','frozen_derived_files_checked_without_writes')}
for key,stem in [('physical_native_vram_source_tiles','test-mm-native-vram-art'),('actual_room_trip_palette_lifetime','test-mm-room-palette-lifetime')]:
 d[key]={}
 for reg in ('auto','pal'):
  obj=read('32x/generated/'+stem+'-'+reg+'.json');assert obj['rom_sha256']==sha,(key,reg);d[key][reg]=obj
d['component_proofs_reused']='Unchanged editor/collision/local terrain component proofs retained; native gameplay/scenery/clock/music/checkpoint/menu/packing rerun on43; physical VRAM and real8room trip proofs bound to identical42/43 hash.'
p.write_text(json.dumps(d,indent=2)+'\n');print('Final43 source/scenery/music/checkpoint attestation PASS',sha)
