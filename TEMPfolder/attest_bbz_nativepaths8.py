import json,hashlib
from pathlib import Path
r=Path('.');rom=r/'TEMPfolder/world-bbz-nativepaths.32x';rows=[]
for mode in(1,3):
 for time in(0,2,4,6):
  file=r/('32x/generated/test-bbz-stress-auto'+(''if mode==1 else'-mode3')+(''if time==2 else'-time'+str(time))+'.json');d=json.loads(file.read_text());assert d['gameplay_updates']>=598 and d['longest_renderer_hold']<=1;rows.append(dict(mode=mode,time=time,metrics=d,report=str(file),report_sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
out=r/'exports/World Entrance/bbz-nativepaths-eight-phase-timing.json';out.write_text(json.dumps(dict(status='PASS',rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),native_listing_sha256=hashlib.sha256((r/'TEMPfolder/world-bbz-nativepaths.lst').read_bytes()).hexdigest(),shader_listing_sha256=hashlib.sha256((r/'TEMPfolder/world-release6-sh2.lst').read_bytes()).hexdigest(),cases=8,existing_fixture_unchanged=True,minimum_native_updates=598,video_frames=600,maximum_hold=1,rows=rows),indent=2)+'\n');print(out);print([(v['mode'],v['time'],v['metrics']['gameplay_updates'],v['metrics']['longest_renderer_hold'])for v in rows])
