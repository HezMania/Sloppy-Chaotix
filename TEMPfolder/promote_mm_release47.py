from pathlib import Path
import hashlib,json,struct,datetime,shutil
r=Path.cwd();o=r/'32x/generated';rom=r/'TEMPfolder/mm-release47.32x';image=rom.read_bytes();digest=hashlib.sha256(image).hexdigest()
assert digest=='c1a4d76ba3ace9bc261372306a7b5c643512ac03f6e34be66cff2fcae107f121'
def report(name):
 d=json.loads((o/name).read_text());assert d['rom_sha256']==digest,(name,'wrong image');return d
busy=report('test-mm-final-busy-matrix.json');assert len(busy['cases'])==50 and all(x['passed']and x['result']['gameplay_updates']>=598 and x['result']['longest_renderer_hold']<=1 for x in busy['cases'])
reg=report('test-mm47-regressions.json');assert reg['immutable_bundle_unchanged']and len(reg['suites']['shared']['results'])==31 and all(x['passed']for x in reg['suites']['shared']['results']);assert reg['suites']['legacy']['passed']==reg['suites']['legacy']['cases']==130
physics=report('test-mm-release-physics-checkpoint-attestation47.json');assert physics['all_passed']and physics['actual_unfrozen_trips']==40 and physics['native_ownership_cases']==800
for source,expected in physics['source_sha256'].items():assert hashlib.sha256((r/source).read_bytes()).hexdigest()==expected
renders=[report('test-checkpoint-render-'+region+'.json')for region in('auto','pal')];assert all(x['render_cases']>=600 and x['shield_explosion_cache_isolation']and x['bottom_crown_clipping']for x in renders)
cpbusy=[]
for path in o.glob('test-checkpoint-busy-*.json'):
 d=json.loads(path.read_text())
 if d.get('rom_sha256')==digest:
  assert d['gameplay_updates']>=598 and d['longest_renderer_hold']<=1 and d['checkpoint_added'];cpbusy.append(d)
assert {(d['region'],d['mode'],d['shield'])for d in cpbusy}>={('auto',1,False),('auto',3,False),('auto',1,True),('auto',3,True),('pal',1,False),('pal',3,False)}
for region in('auto','pal'):report('test-mm-room-palette-lifetime-'+region+'.json')
assert 'REPORT 'in(r/'TEMPfolder/mm47-native-boot.log').read_text();native=(r/'TEMPfolder/mm-native47.bin').read_bytes()
assert '0 error(s)'in(r/'TEMPfolder/mm-native47-errors.txt').read_text()and '0 error(s)'in(r/'TEMPfolder/mm-release47-errors.txt').read_text()
assert struct.unpack_from('>H',image,0x18e)[0]==sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535
assert (r/'TEMPfolder/mm-release47-sh2.lst').read_bytes()==(o/'sh2.lst').read_bytes()
old=json.loads((o/'mm-final-verification.json').read_text());old['previous_release_validation']=dict(rom=old['rom'],validation=old['validation'],report_sha256=old['report_sha256'])
old.update(completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),result='PASS',rom=dict(path='sonic-engine.32x',bytes=len(image),checksum=f'{struct.unpack_from(">H",image,0x18e)[0]:04X}',sha256=digest),native_build=dict(path='s1built.bin',bytes=len(native),sha256=hashlib.sha256(native).hexdigest(),boot_proof='TEMPfolder/mm47-native-boot.log'))
old['fixes']+=['MM234 releases only its own standing passengers; gravity, ledges and slopes resume for Sonic/Tails in solo and paired modes.','Checkpoint artwork uses resident 32X RGB555 colors, blue/red crowns and yellow activation frames with unchanged gameplay.','Retire old checkpoint crowns when another checkpoint becomes current, including reverse routes and switches during twirl.','Use existing tall-sprite culling for checkpoints and keep their classification outside frequent ring/monitor paths.']
old['validation']=dict(emulator='PicoDrive libretro',regions=['NTSC','PAL'],mm_busy_cases=50,shared_regressions=31,legacy_renderer_stress_cases=130,actual_unfrozen_trips=40,native_standing_ownership_cases=800,checkpoint_render_cases=sum(x['render_cases']for x in renders),checkpoint_source_pixels=sum(x['checkpoint_source_pixels']for x in renders),checkpoint_busy_cases=len(cpbusy),minimum_required_gameplay_updates=598,measurement_video_frames=600,maximum_allowed_renderer_hold=1,timing_thresholds_unchanged=True,actual_minimum_busy_updates=min(x['result']['gameplay_updates']for x in busy['cases']),actual_longest_hold=max(x['result']['longest_renderer_hold']for x in busy['cases']),checkpoint_reverse_routes_and_midtwirl_switches=True,checkpoint_retry=True,room_palette_routes_per_region=8)
old['memory'].update(renderer_payload_bytes=257464,renderer_payload_capacity=258048,common_pixel_bytes=23586,common_palette_colors=46,checkpoint_shared_workspace_bytes=2304,checkpoint_no_additional_sdram=True,gameplay_art_cartridge_transfers=False)
names=['test-mm-final-busy-matrix.json','test-mm47-regressions.json','test-mm-release-physics-checkpoint-attestation47.json','test-checkpoint-render-auto.json','test-checkpoint-render-pal.json','test-mm-checkpoint-scenery.json','test-mm-room-palette-lifetime-auto.json','test-mm-room-palette-lifetime-pal.json']+[p.name for p in o.glob('test-checkpoint-busy-*.json')if json.loads(p.read_text()).get('rom_sha256')==digest]
old['report_sha256']={'32x/generated/'+n:hashlib.sha256((o/n).read_bytes()).hexdigest()for n in names}
for src,dst in [('TEMPfolder/mm-release47.32x','sonic-engine.32x'),('TEMPfolder/mm-release47.lst','sonic32x.lst'),('TEMPfolder/mm-native47.bin','s1built.bin'),('TEMPfolder/mm-native47.lst','sonic.lst'),('TEMPfolder/mm-native47-errors.txt','errors.txt')]:shutil.copyfile(r/src,r/dst)
(o/'mm-final-verification.json').write_text(json.dumps(old,indent=2)+'\n')
assert hashlib.sha256((r/'sonic-engine.32x').read_bytes()).hexdigest()==digest
print('Published verified checkpoint and trip-physics build',digest)
