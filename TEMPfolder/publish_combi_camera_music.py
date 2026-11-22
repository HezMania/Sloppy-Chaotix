from pathlib import Path
import json,hashlib,struct
r=Path.cwd();g=r/'32x/generated';rom=(r/'TEMPfolder/combi-seamless-muted.32x').read_bytes();sha=hashlib.sha256(rom).hexdigest()
resources=json.loads((g/'combi-seamless-music-resources.json').read_text());catcher=json.loads((g/'combi-seamless-matrix.json').read_text());music=json.loads((g/'music-scratch-matrix.json').read_text())
for d in(resources,catcher,music):assert d['passed']and d['rom_sha256']==sha
assert len(catcher['cases'])==72 and len(music['cases'])==12
for c in catcher['cases']:assert c['result']['passed']and c['result']['rom_sha256']==sha
for c in music['cases']:
 d=json.loads((g/f"test-music-scratch-{c['slot']}.json").read_text());assert d['passed']and d['rom_sha256']==sha and d['scratch_sample_absent']
repeated=[]
for l,x in((0,1664),(1,1440)):
 d=json.loads((g/f'test-combi-repeated-{l}-2-pair-0-{x}.json').read_text());assert d['passed']and d['rom_sha256']==sha;repeated.append(d)
cue=json.loads((g/'test-combi-original-music.json').read_text());assert cue['passed']and cue['rom_sha256']==sha
report=dict(status='PASS',rom='sonic-engine.32x',rom_sha256=sha,checksum=f'{struct.unpack_from(">H",rom,0x18e)[0]:04X}',selected_catcher_groups=[1,2,3],selected_music_groups=[1,2],resources=resources,catcher_case_count=72,repeated_acquisitions=sum(len(x['repeated_acquisitions'])for x in repeated),catcher_evidence='combi-seamless-matrix.json',music_case_count=12,music_evidence='music-scratch-matrix.json',scratch_free_track_8b=True,control_85_percussion_schedule_unchanged=True,catcher_cue=cue,not_verified=['NTSC timing of this revised handoff/renderer (not selected)','Interactive Fusion/ares','Physical hardware','PAL'])
(g/'combi-camera-scratch-verification.json').write_text(json.dumps(report,indent=2)+'\n')
(r/'sonic-engine.32x').write_bytes(rom);(r/'sonic32x.lst').write_bytes((r/'TEMPfolder/combi-seamless-muted.lst').read_bytes());(r/'errors32x.txt').write_bytes((r/'TEMPfolder/combi-muted-native.txt').read_bytes())
with(r/'32x/CombiCatcher.md').open('a')as f:f.write(f'\nCombined camera/music release: SHA-256 `{sha}`; checksum `${report["checksum"]}`. Final summary: `generated/combi-camera-scratch-verification.json`.\n')
with(r/'sound/s3k/PercussionMapping.md').open('a')as f:f.write(f'\nPublished ROM SHA-256: `{sha}`; checksum `${report["checksum"]}`.\n')
p=r/'32x/CombiCatcher.md';p.write_text(p.read_text().replace('are two additional resident words used only by this transaction','are two additional 32-bit state values used only by this transaction'))
print('Published',sha,report['checksum'],'Catcher cases',72,'Audio cases',12,'Repeated catches',report['repeated_acquisitions'])
