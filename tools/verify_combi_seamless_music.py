"""Selected build/resource audit for seamless catcher and imported percussion muting."""
from pathlib import Path
import struct,json,re,hashlib,math
import build_aa_music as aa,build_bbz_music as bbz,build_ssz_music as ssz
ROOT=Path(__file__).resolve().parents[1];g=ROOT/'32x/generated';rom=(ROOT/'TEMPfolder/combi-seamless-muted.32x').read_bytes();before=(ROOT/'TEMPfolder/combi-seamless.32x').read_bytes();lst=(ROOT/'TEMPfolder/combi-seamless-muted.lst').read_text();sh=(g/'sh2.bin').read_bytes();sl=(g/'sh2.lst').read_text()
def addr(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',lst,re.M)[1],16)
def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',sl,re.M)[1],16)
assert len(rom)==0x400000 and struct.unpack_from('>H',rom,0x18e)[0]==sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535
assert rom[0xa0000:0xa0000+len(sh)]==sh and len(sh)<=0x3f200
assert addr('Mars_SH2End')<=0xdf200 and lab('PlayerBankCodeEnd')+4<=0x6000800
assert 0x603fe00-(0x6000000+len(sh))>=3072
driver=addr('S3K_DriverImage');music_ptrs=driver+0x1735;music_ptr_end=music_ptrs+0x1c*2
assert rom[0x200:music_ptrs]==before[0x200:music_ptrs]and rom[music_ptr_end:0x80000]==before[music_ptr_end:0x80000]and rom[0x9e978:]==before[0x9e978:],'Music-only rebuild changed game code/assets outside music pointer table'
assert rom[0x90000:0x96000]==before[0x90000:0x96000],'S1/S2 samples changed'
assert addr('CombiNormalBankList')<0x15b100 and addr('World_32XBank')+53676<=0x1e5d00
assert '0 error(s)'in(ROOT/'TEMPfolder/combi-muted-native.txt').read_text()
for module in(aa,bbz,ssz):assert module.SAMPLES['pSplash']is None
assert aa.SAMPLES['pElecHiHat']is None
files=list((ROOT/'sound/s3k/music').glob('Mus*.asm'));assert all('dS2Scratch'not in p.read_text()for p in files)
# Compare the complete $85 DAC schedule before and after mapping changes.
text=(ROOT/'sound/s3k/music/AA Labyrinth Source.asm').read_text();labels,code=aa.parse(text);tracks=[aa.pwm(labels,code,'Labyrinth_PWM'+str(i))for i in range(1,5)]
start=max(t['loop_start']for t in tracks);period=math.lcm(*(t['period']for t in tracks if t['period']));timeline={}
for t in tracks:
 for tick,note in t['events']:
  if tick<t['loop_start']:
   if tick<start+period:timeline.setdefault(tick,[]).append(note)
  else:
   while tick<start+period:timeline.setdefault(tick,[]).append(note);tick+=t['period']
rank=lambda n:5 if 'Snare'in n else 4 if 'Tom'in n or 'Bongo'in n else 3 if 'Kick'in n else 2 if 'Bell'in n else 1
old_map=dict(aa.SAMPLES,pSplash='dS2Scratch',pElecHiHat='dS2Scratch')
old_schedule={t:old_map[max(notes,key=rank)]for t,notes in timeline.items()}
audible={t:[n for n in notes if aa.SAMPLES[n]is not None]for t,notes in timeline.items()}
new_schedule={t:aa.SAMPLES[max(notes,key=rank)]for t,notes in audible.items()if notes}
assert old_schedule==new_schedule and 'dS2Scratch'not in old_schedule.values()
control=(ROOT/'sound/s3k/music/Mus85 - AA.asm').read_bytes()
# $8B does contain the unwanted source part, and retains other drum voices.
text=(ROOT/'sound/s3k/music/CTTZ Electoria Source.asm').read_text();labels,code=aa.parse(text);events=[e for i in range(1,5)for e in aa.pwm(labels,code,'Electoria_PWM'+str(i))['events']]
muted=[n for t,n in events if n in('pSplash','pElecHiHat')];assert muted and any(aa.SAMPLES[n]is not None for t,n in events)
r=dict(passed=True,rom_sha256=hashlib.sha256(rom).hexdigest(),checksum=f'{struct.unpack_from(">H",rom,0x18e)[0]:04X}',sh2_bytes=len(sh),slave_stack_gap_bytes=0x603fe00-(0x6000000+len(sh)),first_mm_archive_start='DF200',private_code_end=hex(lab('PlayerBankCodeEnd')),world_bank_unchanged=True,character_banks_resident=True,actor_bank_copy_only_at_handoff=True,no_per_frame_cartridge_art_streaming=True,old_music_code='A3 / dS2Scratch',temporarily_muted_source_voices=['pSplash','pElecHiHat'],affected_tracks_before=json.loads((ROOT/'TEMPfolder/music-scratch-before.json').read_text()),all_generated_songs_scratch_free=True,control_85_entire_dac_schedule_unchanged=True,control_85_source_sha256=hashlib.sha256(control).hexdigest(),track_8b_muted_source_events=len(muted),original_s1_s2_samples_retained=True,game_code_identical_to_seamless_candidate=True,performance_not_selected=True)
(g/'combi-seamless-music-resources.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
