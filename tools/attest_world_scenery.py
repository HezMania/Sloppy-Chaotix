"""Bind World native/scenery/audio and BBZ compatibility proofs to one release."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--release',type=int,required=True);a=p.parse_args();name=f'world-release{a.release}';rom=ROOT/f'TEMPfolder/{name}.32x';digest=sha(rom);reports=[]
 for stem in('test-world-art-vram','test-world-scenery','test-world-stream','test-bbz-dictionary','test-bbz-transition-chunks'):
  for region in('auto','pal'):
   file=ROOT/f'32x/generated/{stem}-{region}.json';data=json.loads(file.read_text());assert data['rom_sha256']==digest,(file,data.get('rom_sha256'),digest);reports.append(dict(file=str(file.relative_to(ROOT)),sha256=sha(file),data=data))
 file=ROOT/'32x/generated/test-world-packing.json';data=json.loads(file.read_text());assert data['rom_sha256']==digest;reports.append(dict(file=str(file.relative_to(ROOT)),sha256=sha(file),data=data))
 music=ROOT/'sound/s3k/generated/test-world-music.json';md=json.loads(music.read_text());assert all(md[r]['rom_sha256']==digest and len(md[r]['songs'])==4 and all(s['complete_dac_superloops']>=2 for s in md[r]['songs'].values())for r in('auto','pal'));reports.append(dict(file=str(music.relative_to(ROOT)),sha256=sha(music),data=md))
 cases=[]
 for mode in(1,3):
  for time in(0,2,4,6):
   file=ROOT/('32x/generated/test-bbz-stress-auto'+(''if mode==1 else'-mode3')+(''if time==2 else'-time'+str(time))+'.json');data=json.loads(file.read_text());assert data['gameplay_updates']>=598 and data['presented_frames']>=598 and data['longest_renderer_hold']<=1;assert data['shield_active_frames']>=100 and data['enemy_render_frames']>=100 and data['explosion_active_frames']>=100;cases.append(dict(mode=mode,time=time,file=str(file.relative_to(ROOT)),sha256=sha(file),data=data))
 refs=[]
 for file in('32x/generated/test-world-source.json','32x/generated/test-bbz-dictionary-host.json','exports/World Entrance/original-native-scenery-oracle.json','exports/World Entrance/original-native-palette-oracle.json','exports/World Entrance/original-native-return-camera-oracle.json','exports/World Entrance/original-palette-kind-reset-audit.json','exports/World Entrance/bg-redraw-source-audit.json','exports/World Entrance/collision-ownership.json'):
  path=ROOT/file;refs.append(dict(file=file,sha256=sha(path),data=json.loads(path.read_text())))
 log=ROOT/f'TEMPfolder/world{a.release}-sonlvl.log';assert log.exists();text=log.read_text(encoding='utf-16'if log.read_bytes().startswith(b'\xff\xfe')else'utf-8-sig');assert 'SonLVL.ini World Entrance loaded1132 shared tiles'in text and'SonLVL.rev00.ini World Entrance loaded1132 shared tiles'in text
 sources=[]
 for file in('artunc/World Scenery/README.txt','artunc/World Scenery/source.json','artunc/World Scenery/native-decoration-source.json','artunc/World Scenery/native-decoration-runtime.json','levels/world-import.json','levels/world-runtime.json','_inc/World Config.asm','_inc/World Scenery.asm','_inc/World Stream.asm','_inc/World Archive Low.asm','_inc/World Archive High.asm','_inc/World Scenery Archive.asm','SonLVL INI Files/SonLVL.ini','SonLVL INI Files/SonLVL.rev00.ini','SonLVL INI Files/objWorld.ini','sound/s3k/generated/world-music-report.json'):
  path=ROOT/file;sources.append(dict(file=file,bytes=path.stat().st_size,sha256=sha(path)))
 result=dict(status='PASS',component='World native scenery/art/audio/editor and BBZ compatibility',release=a.release,rom_sha256=digest,rom_bytes=rom.stat().st_size,native_listing_sha256=sha(ROOT/f'TEMPfolder/{name}.lst'),shader_listing_sha256=sha(ROOT/f'TEMPfolder/{name}-sh2.lst'),runtime_reports=reports,bbz_strict_eight_cases=dict(video_frames=600,minimum_native_and_presented=598,max_hold=1,thresholds_unchanged=True,cases=cases),reference_oracles=refs,editor=dict(actual_api_profiles_loaded=2,log=str(log.relative_to(ROOT)),sha256=sha(log)),source_files=sources,selected_prototype_bugfix='Reset private palette clocks instead of originalA0palette-memory corruption; ordinaryprograms verified by12288originalCPUcalls',scope_notes=['Original World hub7/0 only; noFinalStage7/2 or narrative takeover7/1','Sourcehubreturnrestarts at originalstart; no persistent or simulated walking history','Worldnativeanimations absent in source; all32Xassets remainresident','CompleteWorld busy timing/routes/shaderpixels and project161regressions belong to the separate root/objects/renderer gates'])
 target=ROOT/f'exports/World Entrance/release{a.release}-scenery-attestation.json';target.write_text(json.dumps(result,indent=2)+'\n');print('PASS',target,digest)
if __name__=='__main__':main()
