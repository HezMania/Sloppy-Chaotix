"""Verify encounter music from retail trigger IDs and the one-based Z80 table."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master/src'
main=(REF/'main.asm').read_text()
index=(REF/'sound/music_index.asm').read_text()
songs=re.findall(r'^\s*DEFINE_SONG\s+(\w+)',index,re.M)
maptext=(ROOT/'_inc/Chaotix Boss Music.asm').read_text()
lookup=maptext.split('CB_OriginalMusicMap:',1)[1]
lookup=[int(v[1:],16)for row in re.findall(r'dc\.b\s+([^\n]+)',lookup)for v in row.split(',')]
rows=[]
def add(encounter,label,original,command,song):
 if label.startswith('loc_8AD')or label.startswith('loc_8AE')or label=='loc_8BBC6C':
  match=re.search(r'^'+label+r':\s*(.*?)(?=^\w+:)',main,re.M|re.S)
  assert match and re.search(r'#MUSIC_'+f'{original:X}'+r'\s*,d0',match[1],re.I) and 'PlayMusic' in match[1]
 assert songs[original-1]==song,(encounter,original,songs[original-1])
 assert lookup[original]==command
 line=main[:main.index(label+':')].count('\n')+1
 rows.append(dict(encounter=encounter,original_trigger=label,original_main_line=line,source_music_id=original,table_index=original-1,retail_song=song,engine_command=command))
add('Egg Barrier','loc_8AE450',0x17,0x9c,'Mus_SodaPop')
add('Botanic Base boss','loc_8AD66C',0x18,0x9d,'Mus_Pendulum')
add('Speed Slider boss','loc_8AD6D4',0x16,0x9e,'Mus_ChildsSong')
add('Amazing Arena boss','loc_8ADBFA',0x19,0x9f,'Mus_SilverScreen')
add('Techno Tower boss','loc_8AE0A0',0x15,0xd4,'Mus_CrystalNightmare')
add('Selector','PlayStageMusic',0x1b,0x98,'Mus_ChaoticWorld')
add('Metal Sonic Kai','PlayStageMusic',0x24,0xd5,'Mus_OrientalLegend')
add('Transformation cue','loc_8BBC6C',0x1c,0xd6,'Mus_Surprise')
stage=main.split('PlayStageMusic:',1)[1].split('UpdatePwm:',1)[0]
assert re.search(r'dc\.b\s+MUSIC_1b\s+dc\.b\s+MUSIC_24',stage,re.I)
driver=(REF/'sound/z80/driver.asm').read_text();play=driver.split('PlayMusic:',1)[1]
assert re.search(r'or\s+a.*?ret\s+z.*?dec\s+a',play,re.S)
commands=[int(v[1:],16)for v in re.search(r'CB_MusicCommands:\s*dc\.b\s*([^\n]+)',maptext)[1].split(',')]
assert commands==[0x9c,0x9d,0x9e,0x9f,0xd4,0x98,0xd5]
paths=['main.asm','sound/music_index.asm','sound/z80/driver.asm']
report=dict(passed=True,retail_source_sha256={p:hashlib.sha256((REF/p).read_bytes()).hexdigest()for p in paths},one_based_ids_proved_by_z80_dec_a=True,selector_attraction7_level1=True,kai_attraction7_level2=True,routes=rows,scope='Retail main-fight entry and transformation routing; audio playback checks remain separate')
(ROOT/'sound/s3k/generated/boss-music-provenance.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
