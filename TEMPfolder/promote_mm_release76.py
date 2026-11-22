from pathlib import Path
import datetime,hashlib,json,shutil,struct
r=Path.cwd();o=r/'32x/generated';sha='489debf096d05f6d63f3f82e472423fd57a53775a80685b4c71a05c16db33358'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def report(name):
 d=json.loads((o/name).read_text());assert d['rom_sha256']==sha,name;return d
image=(r/'TEMPfolder/mm-release76.32x').read_bytes();assert hashlib.sha256(image).hexdigest()==sha
busy=report('test-mm-final-busy-matrix.json');assert len(busy['cases'])==50 and all(v['passed'] and v['result']['gameplay_updates']>=598 and v['result']['longest_renderer_hold']<=1 for v in busy['cases'])
reg=report('test-mm76-regressions.json');assert reg['immutable_bundle_unchanged'] and len(reg['suites']['shared']['results'])==31 and all(v['passed'] for v in reg['suites']['shared']['results']) and reg['suites']['legacy']['passed']==reg['suites']['legacy']['cases']==130
physics=report('test-final-objects-physics-pixels-attestation76.json');assert physics['all_passed'] and physics['final_runtime_trips']==40 and physics['final_native_ownership_cases']==800
cp=report('test-checkpoint76-final-attestation.json');assert cp['assets_resident'] and cp['thresholds_unchanged'] and len(cp['stress_cases'])==12
for v in cp['stress_cases']:assert v['gameplay_updates']>=598 and v['longest_renderer_hold']<=1
for f,h in cp['component_sha256'].items():assert digest(r/f)==h,f
for region in ('auto','pal'):report('test-mm-room-palette-lifetime-'+region+'.json');report('test-mm-gradient-full-'+region+'.json')
bank=report('test-mm76-bank-inventory.json');assert bank['native_pack_bytes']<=bank['native_pack_capacity_bytes'] and bank['runtime_used_bytes']<=bank['resident_copy_bytes']
assert 'REPORT ' in (r/'TEMPfolder/mm76-native-boot.log').read_text()
for kind in ('native','release'):assert '0 error(s)' in (r/f'TEMPfolder/mm-{kind}76-errors.txt').read_text()
checksum=sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535;assert struct.unpack_from('>H',image,0x18e)[0]==checksum==0x5618
old=json.loads((o/'mm-final-verification.json').read_text());old['previous_release_validation']={k:old[k] for k in ('rom','validation','report_sha256')}
native=r/'TEMPfolder/mm-native76.bin'
old.update(completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),result='PASS',rom=dict(path='sonic-engine.32x',bytes=len(image),checksum='5618',sha256=sha),native_build=dict(path='s1built.bin',bytes=native.stat().st_size,sha256=digest(native),boot_proof='TEMPfolder/mm76-native-boot.log'))
old['fixes']+=['Release only owned standing passengers after Marina Madness button trips, restoring gravity and slope movement.','Render supplied checkpoint art on32X with resident RGB555 colors and correct blue, yellow and red crowns.','Retire superseded checkpoint crowns on reverse routes and mid-twirl switches.','Preserve native scattered-ring allocation and movement while reducing ring-loss update cost.','Keep shield and explosion decode caches independent and optimize exact clipped sprite row drawing.']
old['validation']=dict(regions=['NTSC','PAL'],mm_busy_cases=50,shared_regressions=31,legacy_renderer_stress_cases=130,actual_unfrozen_trips=40,native_standing_ownership_cases=800,native_ring_equivalence_cases=4200,shield_pixel_cases=1104,explosion_flip_clip_pixel_cases=640,checkpoint_busy_cases=12,minimum_required_gameplay_updates=598,measurement_video_frames=600,maximum_allowed_renderer_hold=1,timing_thresholds_unchanged=True,actual_minimum_busy_updates=min(v['result']['gameplay_updates']for v in busy['cases']),actual_longest_hold=max(v['result']['longest_renderer_hold']for v in busy['cases']),checkpoint_retry=True,room_palette_routes_per_region=8)
old['memory'].update(renderer_payload_bytes=257660,renderer_payload_capacity=258048,common_pixel_bytes=21348,common_palette_colors=46,checkpoint_raw_bytes=1536,common_rle_workspace_bytes=1560,shield_workspace_bytes=2304,shield_alpha_bytes=384,shield_run_bounds_bytes=192,native_packed_bytes=360138,native_pack_capacity=375092,gameplay_art_cartridge_transfers=False)
names=['test-mm-final-busy-matrix.json','test-mm76-regressions.json','test-final-objects-physics-pixels-attestation76.json','test-checkpoint76-final-attestation.json','test-native-ring-checkpoint-code-attestation76.json','test-mm76-bank-inventory.json','test-mm-checkpoint-scenery.json']
names += [f'test-{kind}-{region}.json' for kind in ('mm-room-palette-lifetime','mm-gradient-full') for region in ('auto','pal')]
old['report_sha256']={'32x/generated/'+n:digest(o/n) for n in names}
for a,b in [('mm-release76.32x','sonic-engine.32x'),('mm-release76.lst','sonic32x.lst'),('mm-native76.bin','s1built.bin'),('mm-native76.lst','sonic.lst'),('mm-native76-errors.txt','errors.txt')]:shutil.copyfile(r/'TEMPfolder'/a,r/b)
(o/'mm-final-verification.json').write_text(json.dumps(old,indent=2)+'\n')
assert digest(r/'sonic-engine.32x')==sha
print('Published verified76',sha)
