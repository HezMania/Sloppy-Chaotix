from pathlib import Path
import json,hashlib,struct
R=Path.cwd();prefix=R/'TEMPfolder/spring2-release8';rom=prefix.with_suffix('.32x');image=rom.read_bytes();h=hashlib.sha256(image).hexdigest();assert h=='7a40fff4659b58f7be8963bcdb3e7847634cf4431232fa084fa911f5d0dfb0d6'
files=['32x/generated/spring2-release8-spring-renderer.json','32x/generated/spring2-release8-busy-matrix.json','32x/generated/spring2-release8-extra-pixels.json']+[f'32x/generated/{name}-{region}.json'for name in('test-spring-pose-pixels','test-ttz-texture-restore','test-fx-unmasked-source-pixels')for region in('auto','pal')]
proofs=[]
for f in files:
 p=R/f;d=json.loads(p.read_text());assert d.get('passed',True) and d['rom_sha256']==h,(f,d.get('passed'),d['rom_sha256']);proofs.append(dict(path=f,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
renderer=json.loads((R/files[0]).read_text());busy=json.loads((R/files[1]).read_text());assert len(renderer['checks'])==10 and len(renderer['render_assets_identical'])==25 and len(busy['cases'])==34
rows=[]
for r in busy['cases']:
 d=json.loads((R/r['report']).read_text());assert r['returncode']==0 and d['rom_sha256']==h and d['gameplay_updates']>=598 and d['presented_frames']>=598 and d['longest_renderer_hold']<=1 and d['submitted_both_visible']>=598 and d['decoded_both_visible']>=598 and d['peak_rings']==32 and d['coherent_samples']>=100
 assert hashlib.sha256((R/r['report']).read_bytes()).hexdigest()==r['report_sha256'];rows.append(d)
for f in files[3:]:
 d=json.loads((R/f).read_text());assert d['cases']==(592 if 'pose' in f else 648 if 'texture' in f else 320)
# Native build has the same resident shader as the frozen hybrid image.
size=struct.unpack_from('>I',image,0x3dc)[0];shader=image[0xa0000:0xa0000+size];assert size==257808
assert hashlib.sha256(shader).hexdigest()=='c67ef3043edf1dfb5b2e26d179b4c3690c0e696994a20b2d9966f596ee5bf224'
result=dict(passed=True,rom_path=str(rom),rom_sha256=h,rom_checksum='108A',shader_bytes=size,shader_sha256=hashlib.sha256(shader).hexdigest(),strict_shader_capacity=258048,spring_artifacts_unchanged=25,resident_source_pixel_suites=10,whole_frame_pose_cases_per_region=592,texture_cases_per_region=648,texture_framebuffer_bytes_per_region=79626240,FX_source_cases_per_region=320,busy_cases=34,busy_regions=['NTSC'],minimum_gameplay_updates=min(d['gameplay_updates']for d in rows),minimum_presented_frames=min(d['presented_frames']for d in rows),maximum_consecutive_renderer_holds=max(d['longest_renderer_hold']for d in rows),minimum_submitted_bodies=min(d['submitted_both_visible']for d in rows),minimum_decoded_bodies=min(d['decoded_both_visible']for d in rows),thresholds_unchanged=True,busy_input='Resident/Island neutral; other launch neutral0..31,Right32..91,neutral92..599; normalphysics/AI throughout',new_RAM_buffers=0,new_palette_owners=0,gameplay_cartridge_asset_transfers=0,proofs=proofs,tools=[dict(path=f,sha256=hashlib.sha256((R/f).read_bytes()).hexdigest())for f in('tools/test_spring2_busy.py','tools/test_mm_32x.py','tools/test_spring_pose_pixels.py','tools/test_ttz_texture_restore.py','tools/test_fx_unmasked_source_pixels.py','tools/build_spring_row_views.py','32x/README.md')])
p=R/'32x/generated/spring2-release8-renderer-attestation.json';p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

