from pathlib import Path
p=Path('tools/test_combi_ntsc.py');s=p.read_text().replace('decoded_both=0,hud_active=0,','decoded_both=0,decoded_primary=0,both_expected=bool(ptr(0xd4a0)),hud_active=0,')
s=s.replace('core.word(0xf586)&16','core.word(0xf58e)&16')
s=s.replace("   r['decoded_both']+=int(","   r['decoded_primary']+=int(bool(w('PackedFrame')&127)and(target!=0 or bool(w('Command')&0x200)))\n   r['decoded_both']+=int(")
s=s.replace("r['peak_rings']==32 and r['submitted_both']>=r['video_frames']-2 and r['decoded_both']>=r['video_frames']-2 and r['model_frames']>=100", "r['peak_rings']==32 and r['decoded_primary']>=r['video_frames']-2 and r['model_frames']>=100\n  if r['both_expected']:r['passed'] &= r['submitted_both']>=r['video_frames']-2 and r['decoded_both']>=r['video_frames']-2")
s=s.replace(" r['passed'] &= r['hud_submission_failures']==0", " if r['name'].startswith('delivered-pair-flat')or r['name'].startswith('delivered-pair-slopes'):r['passed'] &= r['hud_active']>=r['video_frames']-2\n r['passed'] &= r['hud_submission_failures']==0")
p.write_text(s)
