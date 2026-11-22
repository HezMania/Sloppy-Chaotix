from pathlib import Path
import hashlib,json,struct,shutil,datetime
R=Path.cwd();G=R/'32x/generated'; SHA='d2c77a32edd717afc6086895b223557bed20b068c267ed0ba8c2e4d603511739'; records={}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p,pinned=True):
 p=R/p; d=json.loads(p.read_text());records[str(p.relative_to(R)).replace('\\','/')]=digest(p)
 if pinned:assert d['rom_sha256']==SHA,p
 return d
def report(n):return read('32x/generated/'+n)
rom=R/'TEMPfolder/cttz-release6.32x'; image=rom.read_bytes();assert digest(rom)==SHA and len(image)==0x400000
assert sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535==struct.unpack_from('>H',image,0x18e)[0]==0xc3de
for stem in ('cttz-release6','cttz-native5'):assert '0 error(s)'in(R/f'TEMPfolder/{stem}-errors.txt').read_text()
boot=(R/'TEMPfolder/cttz-native5-boot.log').read_text();assert 'REPORT 'in boot and '"techno_tower_updates": 120'in boot
busy=report('test-cttz-busy-matrix.json');slopes=report('test-cttz-slope-matrix.json')
assert len(busy['cases'])==50 and len(slopes['cases'])==20
for matrix in (busy,slopes):
 assert (matrix['minimum_updates'],matrix['video_frames'],matrix['maximum_renderer_hold'])==(598,600,1)
 for c in matrix['cases']:
  t=c['result'];assert c['passed'] and t['rom_sha256']==SHA and t['video_frames']==600 and t['gameplay_updates']>=598 and t['presented_frames']>=598 and t['longest_renderer_hold']<=1
for c in busy['cases']:
 t=c['result'];assert t['peak_rings']==32 and t['source_object_frames']>=598 and t['live_player_frames']>=598
for c in slopes['cases']:
 t=c['result'];assert t['normal_physics']and t['real_inputs']and t['grounded_curve_frames']>=20 and t['x_range'][1]-t['x_range'][0]>=128
for reg in ('auto','pal'):
 e=report(f'test-cttz-stage-loading-{reg}.json');assert len(e['variants'])==20 and e['menu']and e['retry']and e['progression']and all(v['entry_updates']>=119 for v in e['variants'])
 m=report(f'test-cttz-menu-{reg}.json');assert m['visible_rows_checked']==30 and m['cttz_time_changes']==20 and all(m[k]for k in ('physical_vram_text','legacy_tower_slot0','default_sonic_and_tails','back'))
 for mode in (1,3):
  for kind in ('08c','090'):
   d=report(f'test-cttz-door-busy-{reg}-{mode}-{kind}.json');assert d['gameplay_updates']>=598 and d['presented_frames']>=598 and d['longest_renderer_hold']<=1 and d['peak_rings']==32 and d['live_player_frames']>=598 and len(d['source_inverse_scales'])==8 and d['queued_door_phases']==list(range(8))and d['normal_input_only_after_seed']
r=report('test-cttz6-renderer-attestation.json');assert r['runtime_source_frozen']and r['all_assets_resident_during_gameplay']
assert r['shader_bytes']==258012<=r['shader_limit']==258048
assert digest(G/'sh2.bin')==r['shader_sha256'] and image[0xa0000:0xa0000+r['shader_bytes']]==(G/'sh2.bin').read_bytes()
assert r['resident_bank_packed_bytes']==62472<=r['resident_bank_allocation']==64576
assert hashlib.sha256(image[r['resident_bank_offset']:r['resident_bank_offset']+62472]).hexdigest()==r['resident_bank_sha256']
for n,v in r['source_and_graphics_reports'].items():assert digest(G/n)==v['sha256'];records['32x/generated/'+n]=v['sha256']
for reg in ('auto','pal'):
 v=r['source_and_graphics_reports'][f'test-cttz-32x-{reg}.json']['result'];assert v['cases']==1938 and v['original_door_scale_flip_cases']==288 and v['all121_d8_scales_four_flips']and v['poisoned_tail']
o=read('exports/Chaotix Techno Tower/release6-object-gameplay-attestation.json');assert o['functional_groups_carried']==48 and o['native_cpu_cases_carried']==6280 and o['fresh_console_source_routes']==120 and o['additional_sequential_source_routes']==48 and o['strict_timing_thresholds_unchanged']
carry=report('test-cttz6-native-code-carry.json');assert all(carry[k]for k in ('all_native_code_and_data_identical','all_permanent_sh2_code_and_data_identical','all_other_zone_banks_identical','all_sound_and_vram_assets_identical'))
for n,h in carry['source_report_sha256'].items():assert digest(R/n)==h;records[n]=h
for v in o['reports'].values():assert digest(Path(v['path']))==v['sha256']
reg=read('32x/generated/test-cttz5-regressions.json',False);assert reg['rom_sha256']==carry['baseline_sha256'] and reg['immutable_bundle_unchanged'] and reg['thresholds_unchanged']
assert len(reg['suites']['shared']['results'])==31 and all(v['passed']for v in reg['suites']['shared']['results'])and reg['suites']['legacy']['passed']==reg['suites']['legacy']['cases']==130
# Final scenery/packing attestation is independently produced after the door suite.
sc=read('exports/Chaotix Techno Tower/release6-scenery-attestation.json')
assert sc['status']=='PASS'
packing=report('test-cttz-final-packing.json');assert packing['status']=='PASS'and packing['cttz_bank']['packed_bytes']==62472 and packing['cttz_bank']['tail_cache_bytes']==2104 and not packing['cttz_bank']['per_frame_cartridge_asset_transfers']
oldsc=read('exports/Chaotix Techno Tower/release5-scenery-attestation.json',False);assert oldsc['status']=='PASS'and oldsc['rom_sha256']==carry['baseline_sha256']
for n,v in oldsc['reports'].items():
 # The packing report is deliberately refreshed for the changed bank; all native scenery proofs stay immutable.
 if n.endswith('test-cttz-final-packing.json'):continue
 assert digest(R/n)==v['sha256'],n
 records[n]=v['sha256']
manifest=dict(result='PASS',completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rom=dict(path='sonic-engine.32x',sha256=SHA,checksum='C3DE',bytes=len(image)),native_build=dict(path='s1built.bin',sha256=digest(R/'TEMPfolder/cttz-native5.bin'),boot_proof='TEMPfolder/cttz-native5-boot.log'),scope=dict(zone_slot=6,stages=5,times=['Morning','Day','Evening','Night'],unique_object_kinds=18,source_placements=2647,legacy_tower_slot=0,bonus_stages=False),memory=dict(renderer_payload_bytes=258012,renderer_capacity=258048,resident_bank_bytes=62472,resident_allocation=64576,decoded_cache_bytes=24632,per_frame_cartridge_asset_transfers=False),validation=dict(busy_cases=50,moving_slope_cases=20,door_opening_busy_cases=8,actual_routes=120,sequential_routes=48,stage_entries=40,physical_menu_rows_per_region=30,native_cpu_cases_carried=6280,functional_groups_carried=48,shared_regressions_carried=31,legacy_renderer_cases_carried=130,minimum_updates=598,video_frames=600,maximum_renderer_hold=1,thresholds_unchanged=True,proof_carry='Native and permanent SH2 code/data and all other zone assets byte-identical to release5; fresh release6 graphics/timing/route proofs.'),report_sha256=records)
for a,b in [('cttz-release6.32x','sonic-engine.32x'),('cttz-release6.lst','sonic32x.lst'),('cttz-release6-errors.txt','errors32x.txt'),('cttz-native5.bin','s1built.bin'),('cttz-native5.lst','sonic.lst'),('cttz-native5-errors.txt','errors.txt')]:shutil.copyfile(R/'TEMPfolder'/a,R/b)
assert digest(R/'sonic-engine.32x')==SHA
(G/'cttz-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Published verified Techno Tower',SHA)
