"""Fail closed before publishing World Entrance; timing limits are fixed."""
import argparse,hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--release',required=True,type=int);a=p.parse_args();n=a.release
 rom=ROOT/f'TEMPfolder/world-release{n}.32x';listing=rom.with_suffix('.lst');shader=ROOT/f'TEMPfolder/world-release{n}-sh2.lst';native=ROOT/f'TEMPfolder/world-native{n}.bin'
 digest=sha(rom);image=rom.read_bytes();assert len(image)==4194304
 assert struct.unpack_from('>H',image,0x18e)[0]==sum(struct.unpack('>2096896H',image[512:]))&65535
 evidence={}
 def read(rel,pinned=True):
  path=ROOT/rel;r=json.loads(path.read_text());evidence[rel]=sha(path)
  if pinned:assert r.get('rom_sha256')==digest,(rel,r.get('rom_sha256'),digest)
  return r
 def component(rel):
  r=read(rel);assert r.get('status')=='PASS' or r.get('passed') is True or r.get('all_owned_checks_pass') is True,rel
  # Check the exact report contents, not merely the top-level declaration.
  for item in r.get('reports',[])+r.get('runtime_reports',[]):
   name=item.get('path',item.get('file'));assert name
   assert sha(ROOT/name)==item['sha256'],(rel,name,'Report changed')
  return r
 regression=read(f'32x/generated/test-world{n}-regressions.json')
 assert regression['listing_sha256']==sha(listing) and regression['sh2_listing_sha256']==sha(shader)
 assert regression['immutable_bundle_unchanged'] and regression['thresholds_unchanged']
 assert len(regression['suites']['shared']['results'])==31
 assert len(regression['suites']['legacy']['results'])==130
 assert all(v['passed']for suite in regression['suites'].values()for v in suite['results'])
 slopes=read('32x/generated/test-island-slope-matrix.json');assert len(slopes['cases'])==20
 for case in slopes['cases']:
  r=case['result'];assert case['passed'] and r['rom_sha256']==digest
  assert r['video_frames']==600 and r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1
 scenery=component(f'exports/World Entrance/release{n}-scenery-attestation.json')
 renderer=component(f'32x/generated/test-world{n}-renderer-attestation.json')
 assert renderer['per_frame_cartridge_asset_reads']==0 and renderer['palette_dynamic_and_protected_owners']
 assert renderer['all_eight_old_bank_transitions_no_serialization']
 assert renderer['bank_sha256']==sha(ROOT/'32x/generated/world-object-bank.bin')
 objects=component(f'exports/World Entrance/release{n}-object-gameplay-attestation.json')
 assert objects['native_68000_contract_cases']==9072 and objects['full_gameplay_reaction_equivalence_cases']==1980
 assert objects['busy_cases']==32 and objects['minimum_native_updates']==600 and objects['minimum_presented_frames']==600
 assert objects['longest_busy_hold']==0 and objects['normal_unload_return_roundtrips']==32
 assert len(objects['actual_cold_physical_roulette_routes'])>=28
 assert all(v['max_active_hold']<=1 for v in objects['actual_cold_physical_roulette_routes'])
 busy=[];routes=[]
 for region in ('auto','pal'):
  menu=read(f'32x/generated/test-world-menu-{region}.json')
  assert menu['visible_rows_checked']==36 and menu['cttz_time_changes']==20 and menu['world_time_changes']==4
  assert menu['default_sonic_and_tails'] and menu['back']
  progression=read(f'32x/generated/test-world-progression-{region}.json')
  assert len(progression['destinations'])==25 and all(v['returned']for v in progression['destinations'])
  assert progression['deferred_zone_commit'] and progression['checkpoint_isolation'] and progression['completed_set_replay']
  hub=read(f'32x/generated/test-world-hub-presentation-{region}.json')
  assert hub['hub_untimed_at_timeout_boundary'] and hub['ordinary_stage_hud_and_timer_return']
  cpu=read(f'32x/generated/test-world-native-contracts-{region}.json');assert cpu['native_d7_preserved']
  assert sum(cpu['checks'].values())>=4536
  assert cpu['checks']['evening_all31_progress_masks_5_indices_16_seeds_exact_RNG_draws']==2480
  assert cpu['checks']['zero_eligible_progress_guard_without_rng_draw_or_state_change']==1
  reaction=read(f'32x/generated/test-world-protected-ring-candidates-{region}.json');assert reaction['native_cases']>=990
  for mode in range(4):
   route=read(f'32x/generated/test-world-objects-{region}-{mode}.json');routes.append(route)
   assert route['actual_physical_bumper_stop'] and route['normal_actual_destination_entry'] and route['down_does_not_capture_or_change_mode']
   assert route['source_slowdown_ticks']==180 and route['maximum_route_renderer_hold']<=1
   back=read(f'32x/generated/test-world-backtracking-{region}-{mode}.json')
   assert back['full_unload_and_reload_roundtrips']==4 and back['source_parent_and_four_children_exactly_once']
  for time in (0,2,4,6):
   for mode in (1,3):
    cold=read(f'32x/generated/test-world-objects-{region}-{mode}-time{time}.json')
    assert cold['maximum_route_renderer_hold']<=1 and cold['normal_actual_destination_entry']
    assert cold['actual_physical_bumper_stop'] and cold['actual_background_ready_bounds']
    for site in ('cabinet','roulette'):
     r=read(f'32x/generated/test-world-busy-{region}-{time}-{mode}-{site}.json');busy.append(r)
     assert r['video_frames']==600 and r['native_updates']>=598 and r['presented_frames']>=598 and r['max_hold']<=1
     assert r['peak_lost_rings']==32 and r['normal_player_frames']==600 and r['original_render_frames']>=100
     assert r['submitted_both_visible']>=598 and r['decoded_both_visible']>=598
 packing=read('32x/generated/test-world-packing.json')
 assert packing['main_renderer']['bytes']<258048 and packing['resident_bank']['bytes']<=64576
 assert packing['resident_bank']['per_frame_cartridge_asset_loading'] is False
 native_report=read('32x/generated/test-world-native-build.json',False);assert native_report['rom_sha256']==sha(native) and native_report['reset_defaults']
 repro=read(f'32x/generated/test-world{n}-reproducibility.json')
 assert repro['byte_identical'] and repro['native_byte_identical'] and repro['native_sha256']==sha(native)
 for path in (ROOT/f'TEMPfolder/world-release{n}-errors.txt',ROOT/f'TEMPfolder/world-native{n}-errors.txt'):
  data=path.read_text();assert re.search(r'^0 error\(s\)',data,re.M) and 'sign extended'not in data
 report=dict(status='PASS',release=n,rom_sha256=digest,rom_bytes=len(image),checksum=f'{struct.unpack_from(">H",image,0x18e)[0]:04X}',listing_sha256=sha(listing),shader_listing_sha256=sha(shader),native_rom_sha256=sha(native),default_sonic_and_tails=True,world_slot=8,original_roulette_attraction_zones=[2,3,4,6,5],destinations=25,times=['Morning','Day','Evening','Night'],combi_catcher='decorative',shared_legacy_checks=161,moving_slope_cases=20,strict_hub_busy_cases=len(busy),busy_video_frames=sum(v['video_frames']for v in busy),minimum_busy_native_updates=min(v['native_updates']for v in busy),minimum_busy_presented_frames=min(v['presented_frames']for v in busy),maximum_busy_hold=max(v['max_hold']for v in busy),timing_thresholds_unchanged=True,source_bugfix='World palette program transition resets controller clocks rather than corrupting palette RAM',hub_presentation='Original untimed hub without the attraction HUD',memory=packing,evidence=evidence)
 (OUT/'world-final-verification.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS World release',n,digest,flush=True)
if __name__=='__main__':main()
