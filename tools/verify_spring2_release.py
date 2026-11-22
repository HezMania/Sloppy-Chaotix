"""Publish gate for the Sonic2 spring port; strict timing limits stay fixed."""
import argparse,hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--release',type=int,required=True);args=p.parse_args();n=args.release
 rom=ROOT/f'TEMPfolder/spring2-release{n}.32x';native=ROOT/f'TEMPfolder/spring2-native{n}.bin';digest=sha(rom);image=rom.read_bytes();evidence={}
 assert len(image)==4194304 and struct.unpack_from('>H',image,398)[0]==sum(struct.unpack('>2096896H',image[512:]))&65535
 def read(rel,pinned=True):
  path=ROOT/rel;r=json.loads(path.read_text());evidence[rel]=sha(path)
  if pinned:assert r['rom_sha256']==digest,(rel,r.get('rom_sha256'))
  return r
 reg=read(f'32x/generated/test-spring2-r{n}-regressions.json');assert reg['immutable_bundle_unchanged'] and reg['thresholds_unchanged']
 assert reg['listing_sha256']==sha(rom.with_suffix('.lst')) and reg['sh2_listing_sha256']==sha(ROOT/f'TEMPfolder/spring2-release{n}-sh2.lst')
 assert len(reg['suites']['shared']['results'])==31 and len(reg['suites']['legacy']['results'])==130
 assert all(v['passed']for s in reg['suites'].values()for v in s['results'])
 for region in('auto','pal'):
  c=read(f'32x/generated/test-spring2-{region}.json');assert c['status']=='PASS' and c['actual_native_calls']>=1826
  eq=read(f'32x/generated/test-spring2-fast-equivalence-{region}.json');assert eq['status']=='PASS' and eq['exact_fast_full_state_vectors']>=27648
  assert eq['full74byte_records_per_vector']==4 and not eq['normalized_gameplay_fields'] and eq['tall_stage_2048_4096_and_16bit_wrap_checked']
 affected=read('32x/generated/test-spring2-final-affected-levels.json');assert affected['all_pass'] and len(affected['cases'])==12 and all(v['returncode']==0 for v in affected['cases'])
 assert affected['affected_level_interaction_groups']==152 and affected['exact_native_reaction_cases']==1980
 assert affected['actual_native_spring_to_legacy_transfer_cases']==120 and affected['valid_existing_owner_rides']==120
 assert affected['actual_stale_partner_bits_released']==60 and affected['baseline7_same_regression_fails']
 for item in affected['reports']+affected['runtime_sources']:
  assert sha(ROOT/item['path'])==item['sha256'],item['path']
 slopes=read('32x/generated/test-island-slope-matrix.json');assert len(slopes['cases'])==20 and all(v['passed']for v in slopes['cases'])
 for case in slopes['cases']:
  r=case['result'];assert r['rom_sha256']==digest and r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1
 world=read(f'32x/generated/test-spring2-r{n}-world-busy.json');assert len(world['cases'])==16 and all(v['passed']for v in world['cases'])
 for case in world['cases']:
  r=case['result'];assert r['rom_sha256']==digest and r['native_updates']>=598 and r['presented_frames']>=598 and r['max_hold']<=1
 renderer_gate=read(f'32x/generated/spring2-release{n}-renderer-attestation.json');assert renderer_gate['passed'] and renderer_gate['thresholds_unchanged']
 assert renderer_gate['gameplay_cartridge_asset_transfers']==0 and renderer_gate['new_RAM_buffers']==0 and renderer_gate['new_palette_owners']==0
 assert renderer_gate['minimum_submitted_bodies']==renderer_gate['minimum_decoded_bodies']==600
 assert renderer_gate['whole_frame_pose_cases_per_region']==592 and renderer_gate['texture_cases_per_region']==648 and renderer_gate['FX_source_cases_per_region']==320
 for item in renderer_gate['proofs']+renderer_gate['tools']:
  assert sha(ROOT/item['path'])==item['sha256'],item['path']
 for region in('auto','pal'):
  read(f'32x/generated/test-ssz-objects-{region}.json')
  reaction=read(f'32x/generated/test-spring2-legacy-reactions-{region}.json');assert reaction['native_cases']==990 and reaction['full_object_and_gameplay_state_equal_to31_and_legacy_scan'] and reaction['buffer_canaries']
 rendering=read(f'32x/generated/spring2-release{n}-spring-renderer.json');assert rendering['passed'] and len(rendering['checks'])==10
 for a in rendering['render_assets_identical']:assert sha(ROOT/a['path'])==a['sha256'],a['path']
 assert len(rendering['render_assets_identical'])==25
 assert all(v['returncode']==0 for v in rendering['checks'])
 busy=[]
 for zone in range(8):
  for mode in(1,3):
   for site in('resident','launch'):
    r=read(f'32x/generated/test-spring2-busy-auto-{zone}-{mode}-{site}.json');busy.append(r)
    assert r['video_frames']==600 and r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1
    assert r['peak_rings']==32 and r['normal_player_frames']>=598 and r['submitted_both_visible']>=598 and r['decoded_both_visible']>=598
    assert r['coherent_samples']>=100
    if site=='resident':assert r['visible_spring_frames']>=100
    else:assert r['visible_spring_frames']>0 and r['peak_spring_visual_timer']>0
 assert (OUT/'sh2.bin').stat().st_size<258048
 for mode in(1,3):
  r=read(f'32x/generated/test-spring2-busy-auto-0-{mode}-launch-left.json');busy.append(r)
  assert r['initial_facing']==1 and r['video_frames']==600
  assert r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_renderer_hold']<=1
  assert r['submitted_both_visible']>=598 and r['decoded_both_visible']>=598 and r['peak_rings']==32
 nativeproof=read('32x/generated/test-spring2-native-build.json',False);assert nativeproof['rom_sha256']==sha(native) and nativeproof['reset_defaults']
 repro=read(f'32x/generated/test-spring2-r{n}-reproducibility.json');assert repro['byte_identical'] and repro['native_byte_identical'] and repro['native_sha256']==sha(native)
 for path in(ROOT/f'TEMPfolder/spring2-release{n}-errors.txt',ROOT/f'TEMPfolder/spring2-native{n}-errors.txt'):
  s=path.read_text();assert re.search(r'^0 error\(s\)',s,re.M) and 'sign extended'not in s.lower()
 report=dict(status='PASS',release=n,rom_sha256=digest,native_rom_sha256=sha(native),checksum=f'{struct.unpack_from(">H",image,398)[0]:04X}',gameplay_source='Sonic2 single-character solid/sloped-solid and spring launch',all_existing_artwork_and_palettes_unchanged=True,default_sonic_and_tails=True,shared_legacy_checks=161,strict_ntsc_busy_cases=len(busy),minimum_busy_updates=min(v['gameplay_updates']for v in busy),minimum_busy_presented_frames=min(v['presented_frames']for v in busy),maximum_busy_hold=max(v['longest_renderer_hold']for v in busy),timing_thresholds_unchanged=True,evidence=evidence)
 (OUT/'spring2-final-verification.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS spring release',n,digest,flush=True)
if __name__=='__main__':main()
