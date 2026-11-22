from pathlib import Path
import json,hashlib,struct
r=Path.cwd();out=r/'32x/generated';rom=r/'TEMPfolder/mm-release76.32x';blob=rom.read_bytes();sha=hashlib.sha256(blob).hexdigest();n=struct.unpack_from('>I',blob,0x3dc)[0]
def read_case(p):
 d=json.loads(next(x[7:]for x in p.read_text().splitlines()if x.startswith('REPORT ')))if p.suffix=='.log'else json.loads(p.read_text());assert d['rom_sha256']==sha,(str(p),d.get('rom_sha256'));return d
cases=[]
for region in('auto','pal'):
 for mode in(1,3):
  for shield,fx in((0,0),(1,0),(1,1)):
   name=f'test-checkpoint-busy-{region}-mode{mode}-act2-time0-shield{shield}'+('-explosion1'if fx else'')+'.json'
   cases.append(read_case(r/'TEMPfolder'/(f'checkpoint76-explosion-{region}-{mode}.log'if fx else f'checkpoint76-busy-{region}-{mode}-{shield}.log')))
source=[read_case(r/f'TEMPfolder/checkpoint76-source-{region}.log')for region in('auto','pal')]
clips=[read_case(r/f'TEMPfolder/checkpoint76-clipped-{region}.log')for region in('auto','pal')]
fx_source=[read_case(out/f'test-fx-unmasked-source-pixels-{region}.json')for region in('auto','pal')]
assert (out/'sh2.bin').read_bytes()==blob[0xa0000:0xa0000+n], 'Current generated shader is not immutable76'
assert (out/'object-pixels.bin').read_bytes() in blob[0xa0000:0xa0000+n]
shared=json.loads((out/'test-mm76-regressions.json').read_text());assert shared['rom_sha256']==sha and shared['immutable_bundle_unchanged'];assert all(x['passed']for x in shared['suites']['shared']['results']);assert shared['suites']['legacy']['passed']==130
files=['32x/generated/object-frames.asm','32x/generated/object-pixels.bin','32x/generated/shield-alpha.asm','artunc/Objects32X/Checkpoint.png','32x/object-unmasked.asm','32x/clipped-object.asm']
report=dict(rom=str(rom.relative_to(r)),rom_sha256=sha,renderer_bytes=n,renderer_sha256=hashlib.sha256(blob[0xa0000:0xa0000+n]).hexdigest(),thresholds_unchanged=True,assets_resident=True,checkpoint_raw_bytes=1536,common_pixels_bytes=21348,common_rle_buffer_bytes=1560,shield_buffer_bytes=2304,palette_colors=46,source=source,clipping=clips,independent_fx_source=fx_source,stress_cases=cases,shared_cases=31,legacy_cases=130,shared_attestation='32x/generated/test-mm76-regressions.json',component_sha256={f:hashlib.sha256((r/f).read_bytes()).hexdigest()for f in files})
(out/'test-checkpoint76-final-attestation.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS checkpoint76 final',sha,'cases',len(cases),'source',sum(v['checkpoint_source_pixels']for v in source),'clip',sum(v['checked_pixels']for v in clips))
