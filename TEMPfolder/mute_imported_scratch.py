from pathlib import Path
import json,re
r=Path.cwd();before={p.name:len(re.findall(r'\bdS2Scratch\b',p.read_text()))for p in (r/'sound/s3k/music').glob('Mus*.asm')if 'dS2Scratch'in p.read_text()}
(r/'TEMPfolder/music-scratch-before.json').write_text(json.dumps(before,indent=2))
for name in ('aa','bbz','ssz'):
 p=r/f'tools/build_{name}_music.py';s=p.read_text().replace("'pSplash':'dS2Scratch'", "'pSplash':None").replace("'pElecHiHat':'dS2Scratch'", "'pElecHiHat':None")
 if name=='aa':s=s.replace(" selected={time:SAMPLES[max(notes,key=rank)] for time,notes in events.items()}", " # These PWM cymbal/hi-hat hits have no suitable S1/S2 DAC equivalent.\n # Omit them before collision priority so simultaneous real drums survive.\n audible={time:[n for n in notes if SAMPLES[n] is not None]for time,notes in events.items()}\n selected={time:SAMPLES[max(notes,key=rank)]for time,notes in audible.items()if notes}")
 else:s=s.replace("    selected={time:SAMPLES[max(notes,key=rank)] for time,notes in events.items()}", "    # Mute unsupported cymbal hits instead of substituting the S2 scratch.\n    audible={time:[n for n in notes if SAMPLES[n] is not None]for time,notes in events.items()}\n    selected={time:SAMPLES[max(notes,key=rank)]for time,notes in audible.items()if notes}")
 p.write_text(s)
