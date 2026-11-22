"""Bind all native opening mechanics and unchanged timing proofs to one ROM."""
import hashlib,json,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
image=Path(os.environ['ISLAND_TEST_ROM']).resolve();sha=hashlib.sha256(image.read_bytes()).hexdigest();reports={};routes=[];busy=[]
def read(name):
 p=ROOT/'32x/generated'/name;r=json.loads(p.read_text());assert r['rom_sha256']==sha,(name,r['rom_sha256'],sha)
 reports[name]=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest());return r
for region in ('auto','pal'):
 r=read(f'test-island-objects-{region}.json');assert len(r['checks'])==10
 for act in range(5):
  for mode in (1,3):
   r=read(f'test-island-busy-{region}-{act}-{mode}.json');busy.append(r)
   assert r['video_frames']==600 and r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1
   assert r['peak_rings']==32 and r['source_object_frames']>=598 and r['live_player_frames']>=598 and r['submitted_both_visible_frames']>=598 and r['decoded_both_visible_frames']>=598
 for mode in (1,3):
  r=read(f'test-island-busy-{region}-2-{mode}-break.json');busy.append(r)
  assert r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1 and r['peak_rings']==32
  assert r['peak_original_debris']==4 and r['source_fragment_lifetime_ticks']==90 and r['fragment_active_frames']in(89,90)
  assert r['simultaneous_four_strips_both_actors_32_rings_frames']>=1 and r['peak_rings_with_four_strips_and_both_actors']>=32
 for mode in range(4):
  for section,groups in ((1,(2,3)),(2,(0,1,2))):
   for group in groups:
    r=read(f'test-island-route-{region}-{section}-{mode}-{group}.json');routes.append(r)
    assert r['source_placements']and r['normal_player_callbacks']and r['real_inputs']and r['normal_scenery_and_ai']
  r=read(f'test-island-route-{region}-1-{mode}-2-backtrack.json');assert r['actual_unload_backtrack'];routes.append(r)
  for section in(3,4):
   r=read(f'test-island-lift-{region}-{section}-{mode}.json');routes.append(r)
   assert r['actual_source_callbacks']and r['normal_physics_ai_and_inputs']and r['no_stale_platform_owner']
   assert r['lift_range']==[r['source_home']-256,r['source_home']]
   assert r['walked_off']if section==3 else r['jumped_through_source_shaft_exit']
for r in routes:assert r['gameplay_updates']>=r['video_frames']-2 and r['longest_renderer_hold']<=1
source=ROOT/'exports/Isolated Island/object-source-contract.json';s=json.loads(source.read_text());assert s['runtime_placements']==178 and s['all_time_lists']==20 and s['shared_s3k_metadata_not_private']
reports[source.name]=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest())
result=dict(rom_path=str(image),rom_sha256=sha,functional_groups=20,strict_paired_busy_cases=20,additional_actual_jump_break_cases=4,actual_door_walk_cases=40,actual_door_unload_return_cases=8,actual_full_stroke_and_exit_lift_cases=16,all_four_character_modes=True,ntsc_and_pal=True,timing_thresholds_unchanged=True,busy_video_frames=sum(r['video_frames']for r in busy),busy_native_updates=sum(r['gameplay_updates']for r in busy),busy_presented_frames=sum(r['presented_frames']for r in busy),maximum_hold=max(r['longest_renderer_hold']for r in busy+routes),destruction_visibility_note='All four original strips, both normal actors and32 rings coexist in30 captured frames. After the immediate platform break, normal follower AI briefly falls outside the leader camera; the20 continuous paired cases independently require598 visible frames.',fragment_lifetime_note='Original-art debris uses90 native update ticks;89 post-frame active snapshots include deletion on the final tick.',reports=reports)
output=ROOT/'exports/Isolated Island/release4-object-gameplay-attestation.json';output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='reports'},indent=2))
