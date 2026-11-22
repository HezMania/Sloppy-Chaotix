from pathlib import Path
import hashlib,json,struct,re,shutil,datetime
R=Path.cwd();G=R/'32x/generated';SHA='60214a3f213fd78037a70ae84f36ee7526872d42d74a41cc136d3d8e05493b2c';records={}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(path,pin=True):
 p=Path(path);p=p if p.is_absolute() else R/p;d=json.loads(p.read_text());records[str(p.relative_to(R)).replace('\\','/')]=digest(p)
 if pin:assert d['rom_sha256']==SHA,p
 return d
def report(name):return read(G/name)
def bind_reports(d):
 for name,v in d['reports'].items():
  p=Path(v.get('path',name));p=p if p.is_absolute() else R/p
  assert digest(p)==v['sha256'],p
  records[str(p.relative_to(R)).replace('\\','/')]=v['sha256']
 for name,h in d.get('components',{}).items():assert digest(R/name)==h,name
image=(R/'TEMPfolder/island-release4.32x').read_bytes();assert hashlib.sha256(image).hexdigest()==SHA and len(image)==0x400000
assert sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535==struct.unpack_from('>H',image,0x18e)[0]==0x57e8
for name in ('island-release4','island-native4'):assert '0 error(s)' in (R/f'TEMPfolder/{name}-errors.txt').read_text()
boot=R/'TEMPfolder/island-native4-boot.log';assert 'REPORT 'in boot.read_text() and '"techno_tower_updates": 120' in boot.read_text()
reg=report('test-island4-regressions.json');assert reg['immutable_bundle_unchanged'] and reg['thresholds_unchanged']
assert len(reg['suites']['shared']['results'])==31 and all(c['passed']for c in reg['suites']['shared']['results'])
assert reg['suites']['legacy']['passed']==reg['suites']['legacy']['cases']==130
slope=report('test-island-slope-matrix.json');assert len(slope['cases'])==20 and (slope['minimum_updates'],slope['video_frames'],slope['maximum_renderer_hold'])==(598,600,1)
for c in slope['cases']:
 t=c['result'];assert c['passed'] and t['rom_sha256']==SHA and t['gameplay_updates']>=598 and t['presented_frames']>=598 and t['longest_renderer_hold']<=1
 assert t['grounded_curve_frames']>=20 and t['x_range'][1]-t['x_range'][0]>=128 and t['real_inputs'] and t['normal_physics']
for region in ('auto','pal'):
 d=report(f'test-island-stage-loading-{region}.json');assert len(d['variants'])==5 and all(d[k]for k in ('menu','retry','progression')) and [v['time']for v in d['variants']]==[0,0,2,4,6] and all(v['entry_updates']>=119 for v in d['variants'])
 d=report(f'test-island-menu-{region}.json');assert d['visible_rows_checked']==35 and d['cttz_time_changes']==20 and all(d[k]for k in ('physical_vram_text','legacy_tower_slot0','default_sonic_and_tails','back'))
 d=report(f'test-bbz-transition-chunks-{region}.json');assert d['actual_native_decoder'] and d['existing_chunk_bytes_unchanged'] and len(d['cases'])==5 and all(v['decoded_bytes']==32768 and v['gameplay_updates']>=119 and v['longest_renderer_hold']<=1 for v in d['cases'])
 for act in range(5):
  for mode in (1,3):
   t=report(f'test-island-busy-{region}-{act}-{mode}.json');assert t['video_frames']==600 and t['gameplay_updates']>=598 and t['presented_frames']>=598 and t['longest_renderer_hold']<=1 and t['peak_rings']==32
   assert t['source_object_frames']>=598 and t['live_player_frames']>=598 and t['submitted_both_visible_frames']>=598 and t['decoded_both_visible_frames']>=598
   assert t['normal_player_callbacks'] and t['normal_scenery_and_ai']
 for mode in (1,3):
  t=report(f'test-island-busy-{region}-2-{mode}-break.json');assert t['video_frames']==600 and t['gameplay_updates']>=598 and t['presented_frames']>=598 and t['longest_renderer_hold']<=1
  assert t['peak_original_debris']==4 and t['source_fragment_lifetime_ticks']==90 and t['actual_jump_break'] and t['peak_rings_with_four_strips_and_both_actors']==32 and t['simultaneous_four_strips_both_actors_32_rings_frames']>=30
  assert t['live_player_frames']>=598 and t['normal_player_callbacks'] and t['normal_scenery_and_ai']
 for part in ('scenery','stream'):
  d=report(f'test-island-{part}-{region}.json');assert d['status']=='PASS'
  if part=='scenery':assert d['sections']==5 and d['source_updates_checked']==640 and d['registry_preserved']
  else:assert d['actual_native_dma_calls']==980 and d['original_words_checked']==94080 and d['entire_vram_compared_each_case'] and d['row_column_wraps_and_blank_bounds']
o=read('exports/Isolated Island/release4-object-gameplay-attestation.json');bind_reports(o)
assert o['functional_groups']==20 and o['strict_paired_busy_cases']==20 and o['additional_actual_jump_break_cases']==4 and o['actual_door_walk_cases']==40 and o['actual_door_unload_return_cases']==8 and o['actual_full_stroke_and_exit_lift_cases']==16 and o['all_four_character_modes'] and o['ntsc_and_pal'] and o['timing_thresholds_unchanged']
for v in o['reports'].values():
 p=Path(v['path']);d=json.loads(p.read_text())
 if 'rom_sha256'in d:assert d['rom_sha256']==SHA
 if 'gameplay_updates'in d:assert d['gameplay_updates']>=d['video_frames']-2 and d['presented_frames']>=d['video_frames']-2 and d['longest_renderer_hold']<=1
 if 'no_stale_platform_owner'in d:assert d['no_stale_platform_owner'] and d['lift_range'][1]-d['lift_range'][0]==256
sc=read('exports/Isolated Island/release4-scenery-attestation.json');bind_reports(sc);assert sc['status']=='PASS' and not sc['runtime_source_changed_during_final_proofs'] and sc['editor']['five_sections_each'] and sc['editor']['all_existing_sections_preserved']
assert sc['editor']['all_twenty_native_packed_layout_region_files_unchanged'] and digest(R/sc['editor']['log'])==sc['editor']['log_sha256']
assert sc['music']['slot']=='8D' and sc['music']['all_five_sections'] and sc['source_palette_times']==[0,0,2,4,6]
p=report('test-island-packing.json');assert p['status']=='PASS' and p['native_binary_bytes']==82638
bank=p['resident_bank'];shader=p['main_renderer'];assert bank['bytes']==22092<=bank['allocation']==64576 and bank['decoded_cache']==65012 and not bank['per_frame_cartridge_asset_loading']
at=int(bank['address'],16);assert at%4==0 and hashlib.sha256(image[at:at+22092]).hexdigest()==bank['sha256']
assert shader['bytes']==258024<=shader['budget']==258048 and digest(G/'sh2.bin')==shader['sha256'] and image[0xa0000:0xa0000+258024]==(G/'sh2.bin').read_bytes()
old_sound=report('test-island-existing-sound-banks.json');assert old_sound['old_music_sfx_and_samples_unchanged']
source=read('32x/generated/test-island-source.json',False);assert source['status']=='PASS' and source['sections']==5 and source['added_profiles']==[194,195,196] and source['source_pixel_flag_words']==132864 and source['source_solid_profile_checks']==23946
oldterrain=read('32x/generated/test-cttz-terrain.json',False);assert oldterrain['source_exact'] and oldterrain['existing_level_collision_profiles_identical_to_previous_release'] and oldterrain['shared_collision_checks']==375296
repro=report('test-island-reproducible-source.json');assert repro['current_local_source_reproduces_verified_rom'] and repro['assembly_errors']==0
# The renderer independently binds all pixel/cache/transition and motion-test negative proofs.
r=report('test-island4-renderer-attestation.json')
# Additional renderer-field gates are below once the final independently written attestation exists.
assert r.get('rom_sha256')==SHA
assert r['runtime_sources_frozen'] and r['resident_gameplay_assets'] and not r['per_frame_cartridge_texture_transfers'] and r['bank_rom_long_aligned'] and r['cttz_bank_long_aligned'] and r['original_gate_all8scales_and4flips']
assert r['original_phase_equality_alternation_and_timing_thresholds_unchanged']
for name,v in r['source_reports'].items():
 assert digest(G/name)==v['sha256'],name
 records['32x/generated/'+name]=v['sha256']
controls=report('test-motion-classifier-controls.json');assert len(controls['cases'])==6 and controls['unchanged_phase_and_alternation_assertions'] and controls['source_support_presence_threshold'] and all('EXPECTED_FAILURE' in v['evidence'] for v in controls['cases'])
for region in ('auto','pal'):
 t=report(f'test-island-transitions-{region}.json');assert len(t['cases'])==15 and t['no_serialization_or_cache_flush'] and t['all_seven_old_banks'] and all(v['entry_updates']>=119 for v in t['cases'])
 t=report(f'test-island-indicators-{region}.json');assert len(t['cases'])==8 and all(v['actual_child_callback'] and v['source_pixels']>0 for v in t['cases'])
 support=r['motion_fixture_source_support'][region]['result'];assert len(support)==5 and all(v['frames']==24 and v['tails_sprite_support']==594 and v['tails_max_pixel_error']==0 and v['exact_phase_and_alternation'] for v in support)
for region in ('auto','pal'):
 d=report(f'test-island-32x-{region}.json');assert d['cases']==1008 and d['original_rgb555_pixels']==675080 and d['original_gate_scale_flip_cases']==32 and d['clipped_cases']==216 and d['poisoned_cache'] and d['immutable_prefix_bytes']==22092 and d['cache_boundary_canary_bytes']==128 and d['cache_capacity']==65012 and d['cache_used']<=65012
manifest=dict(result='PASS',completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rom=dict(path='sonic-engine.32x',sha256=SHA,checksum='57E8',bytes=len(image)),native_build=dict(path='s1built.bin',sha256=digest(R/'TEMPfolder/island-native4.bin'),boot_proof='TEMPfolder/island-native4-boot.log'),scope=dict(zone_slot=7,playable_opening_sections=5,source_sections=[0,1,2,3,4],original_phase_times=[0,0,2,4,6],unique_object_kinds=7,source_placements=183,runtime_placements=178,tutorials=False,legacy_tower_slot=0,existing_zone_slots_preserved=True),music=dict(title='Door Into Summer',slot='8D',drums='Sonic1/2',old_music_and_sound_data_unchanged=True),memory=dict(renderer_payload_bytes=258024,renderer_capacity=258048,resident_bank_bytes=22092,resident_allocation=64576,decoded_cache_bytes=65012,cartridge_texture_transfers_during_gameplay=False,shared_collision_profiles_added=[194,195,196]),validation=dict(regions=['NTSC','PAL'],shared_regressions=31,legacy_renderer_regressions=130,moving_slope_cases=20,paired_busy_cases=20,actual_jump_break_busy_cases=4,busy_video_frames=o['busy_video_frames'],busy_native_updates=o['busy_native_updates'],busy_presented_frames=o['busy_presented_frames'],actual_max_busy_hold=o['maximum_hold'],actual_door_walks=40,actual_unload_backtracks=8,actual_full_stroke_lift_routes=16,physical_menu_rows_per_region=35,stage_entries=10,minimum_required_updates=598,measurement_frames=600,maximum_allowed_renderer_hold=1,thresholds_unchanged=True),report_sha256=records)
for a,b in [('island-release4.32x','sonic-engine.32x'),('island-release4.lst','sonic32x.lst'),('island-release4-errors.txt','errors32x.txt'),('island-native4.bin','s1built.bin'),('island-native4.lst','sonic.lst'),('island-native4-errors.txt','errors.txt')]:shutil.copyfile(R/'TEMPfolder'/a,R/b)
assert digest(R/'sonic-engine.32x')==SHA
(G/'island-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Published verified Isolated Island',SHA)
