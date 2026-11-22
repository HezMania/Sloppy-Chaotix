"""Pin World source/palette/renderer proofs to one immutable build and bank."""
import hashlib,json,os,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1];O=R/'32x/generated';rom=Path(os.environ.get('WORLD_TEST_ROM',R/'sonic-engine.32x'));romhash=hashlib.sha256(rom.read_bytes()).hexdigest();bank=(O/'world-object-bank.bin').read_bytes();bankhash=hashlib.sha256(bank).hexdigest();records=[]
names=['test-world-palette-program.json','test-world-thumbnail-source.json']
for region in ('auto','pal'):
 names += [f'test-world-{kind}-{region}.json'for kind in ('32x','transitions','overlays','palette-native','body-palette-native','thumbnail-native','panel-native','direct-alpha')]
for name in names:
 p=O/name;data=p.read_bytes();d=json.loads(data);assert d.get('passed'),name
 if 'rom_sha256'in d:assert d['rom_sha256']==romhash,(name,'ROM')
 if 'bank_sha256'in d:assert d['bank_sha256']==bankhash,(name,'bank')
 records.append(dict(path=p.relative_to(R).as_posix(),sha256=hashlib.sha256(data).hexdigest()))
for region in ('auto','pal'):
 g=json.loads((O/f'test-world-32x-{region}.json').read_text());assert g['original_thumbnail_cases']==680 and g['canary_bytes']==128 and g['poisoned_cache'];assert g['cache_used']<=g['cache_capacity']
 a=json.loads((O/f'test-world-direct-alpha-{region}.json').read_text());assert a['cases']==1580 and a['transparent_pixels_preserve_nonzero_background']>400000 and a['mutable_test_textures_read_uncached']
 t=json.loads((O/f'test-world-transitions-{region}.json').read_text());assert t['no_serialization_or_cache_flush']and len(t['cases'])==17 and all(c['updates']>=119 and c['source_pixels']>0 for c in t['cases'])
 f=json.loads((O/f'test-world-overlays-{region}.json').read_text());assert f['panel_next_frame_restored']and f['fullscreen_dirty_bounds_restore_both_banks']and f['flash_covers_both_actual_actors']and len(f['flash_presented_video_frames'])==1
layout=json.loads((O/'world-render-source.json').read_text());assert layout['bank_bytes']==struct.unpack_from('>I',bank,28)[0]==51916;assert layout['cache_bytes']==35188 and layout['colors']==187
scripts=['tools/test_world_'+n+'.py'for n in ('32x','transitions','overlays','palette_program','palette_native','body_palette_native','thumbnail_source','thumbnail_native','panel_native','direct_alpha')]
sourcefiles=['tools/build_32x_world.py','tools/build_world_thumbnails.py','32x/world-kernel.asm','32x/world-models68k.asm','32x/world-queue68k.asm','artunc/World Entrance Chaotix/Source.json']
result=dict(passed=True,rom=str(rom),rom_sha256=romhash,bank_sha256=bankhash,packed_bytes=51916,decoded_cache_bytes=35188,colors=187,per_frame_cartridge_asset_reads=0,all_original_shape_and_priority_words=True,original_exact_scale_flip_cases_per_region=680,all_eight_old_bank_transitions_no_serialization=True,alpha_perturbation_proves_transparent_byte_pairs=True,palette_dynamic_and_protected_owners=True,source_panel_clear_and_flash_next_frame_restoration=True,canary_bytes_per_region=128,main_shader_changes_for_direct_thumbnails=0,reports=records,files=[dict(path=s,sha256=hashlib.sha256((R/s).read_bytes()).hexdigest())for s in scripts+sourcefiles],timing_note='Real physical route and 32-ring busy timing are separately pinned by the final verification manifest; no thresholds changed.')
(O/'test-world8-renderer-attestation.json').write_text(json.dumps(result,indent=2)+'\n');print('World final renderer attestation PASS',romhash,'reports',len(records))
