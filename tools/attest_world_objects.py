"""Bind all owned World gameplay/source/timing proofs to one immutable ROM."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 path=Path(sys.argv[1]).resolve();image=path.read_bytes();sha=hashlib.sha256(image).hexdigest();reports=[]
 def take(name):
  p=ROOT/'32x/generated'/name;d=json.loads(p.read_text());assert d['rom_sha256']==sha,(name,d['rom_sha256'],sha);reports.append(dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()));return d
 native=responses=sat=pieces=0;routes=[];roundtrips=0;busy=[]
 for region in('auto','pal'):
  d=take(f'test-world-native-contracts-{region}.json');native+=sum(d['checks'].values());assert d['native_d7_preserved']
  d=take(f'test-world-protected-ring-candidates-{region}.json');responses+=d['native_cases'];assert d['full_object_and_gameplay_state_equal_to31_and_legacy_scan']and d['buffer_canaries']
  d=take(f'test-world-md-sat-{region}.json');sat+=d['actual_native_SAT_cases'];pieces+=d['original_piece_positions_sizes_patterns'];assert d['queued_pointer_semantics_verified']
  for mode in range(4):
   d=take(f'test-world-objects-{region}-{mode}.json');assert d['actual_physical_bumper_stop']and d['down_does_not_capture_or_change_mode']and d['captured_B_does_not_enter_debug']and d['normal_actual_destination_entry']
   active=max(int(v)for k,v in d['phase_renderer_holds'].items()if int(k)<15);assert active<=1,('Actual cold roulette presentation hold',region,mode,active);routes.append(dict(region=region,mode=mode,max_active_hold=active,destination=d['destination_engine_zone']))
   d=take(f'test-world-backtracking-{region}-{mode}.json');roundtrips+=d['full_unload_and_reload_roundtrips'];assert d['source_parent_and_four_children_exactly_once']
  for time in(0,2,4,6):
   for mode in(1,3):
    d=take(f'test-world-objects-{region}-{mode}-time{time}.json');active=max(int(v)for k,v in d['phase_renderer_holds'].items()if int(k)<15);assert active<=1 and d['actual_physical_bumper_stop']and d['normal_actual_destination_entry'];routes.append(dict(region=region,mode=mode,time=time,max_active_hold=active,destination=d['destination_engine_zone']))
  for mask in(27,23):
   for mode in(1,3):
    d=take(f'test-world-objects-{region}-{mode}-time4-mask{mask}.json');assert not mask>>d['destination_source_index']&1 and d['normal_actual_destination_entry'];active=max(int(v)for k,v in d['phase_renderer_holds'].items()if int(k)<15);assert active<=1;routes.append(dict(region=region,mode=mode,time=4,completed_mask=mask,max_active_hold=active,destination=d['destination_engine_zone']))
  for time in(0,2,4,6):
   for mode in(1,3):
    for site in('cabinet','roulette'):
     d=take(f'test-world-busy-{region}-{time}-{mode}-{site}.json');assert d['video_frames']==600 and d['native_updates']>=598 and d['presented_frames']>=598 and d['max_hold']<=1 and d['peak_lost_rings']==32 and d['original_render_frames']>=100 and d['submitted_both_visible']>=598 and d['decoded_both_visible']>=598;busy.append(d)
 # Paired Day reports also satisfy the all-mode baseline. Count that same
 # physical run once, while retaining all four modes and all time variants.
 unique_routes={}
 for route in routes:
  route.setdefault('time',2)
  unique_routes[(route['region'],route['mode'],route['time'],route.get('completed_mask',0))]=route
 routes=list(unique_routes.values());assert len(routes)==28
 proof=ROOT/'exports/World Entrance/source-pop-cpu-contract.json';source=json.loads(proof.read_text());assert source['actual_original_raw_command_packets_verified']==132 and source['uniform_x_y_every_call']
 static=ROOT/'exports/World Entrance/object-source-contract.json';contract=json.loads(static.read_text());assert contract['source_records']==42 and contract['runtime_records_each_time']==42 and contract['times']==4 and contract['shared_s3k_fields_preserved']
 result=dict(rom_path=str(path),rom_sha256=sha,all_owned_checks_pass=True,source_placements=42,all_time_placement_lists=4,source_original_pop_cpu_and_emitter_calls=132,native_68000_contract_cases=native,full_gameplay_reaction_equivalence_cases=responses,actual_MD_SAT_geometry_cases=sat,original_MD_pieces_checked=pieces,actual_cold_physical_roulette_routes=routes,normal_unload_return_roundtrips=roundtrips,busy_cases=len(busy),busy_video_frames=sum(d['video_frames']for d in busy),minimum_native_updates=min(d['native_updates']for d in busy),minimum_presented_frames=min(d['presented_frames']for d in busy),longest_busy_hold=max(d['max_hold']for d in busy),all_busy_source_objects_and_both_players_visible=True,all_busy_peak_lost_rings=32,combi_catcher='Original inactive decorative machine only; no capture or character selection.',adaptations=['Current Sonic/Tails native physics and character modes.','Engine fade replaces original post-selection cinematic ride-out.','Current hub music retained instead of roulette-only1B/29 cues.','Finished final-boss transfer replaced by replaying all five attractions.','World lifetime follows the reused native placement-loader frontier to preserve backtracking.'],reports=reports,source_reference_proofs=[dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())for p in(proof,static)])
 name=path.stem.replace('world-','');out=ROOT/f'exports/World Entrance/{name}-object-gameplay-attestation.json';out.write_text(json.dumps(result,indent=2)+'\n');print(out);print(json.dumps({k:v for k,v in result.items()if k not in('reports','source_reference_proofs','actual_cold_physical_roulette_routes')}))
if __name__=='__main__':main()
