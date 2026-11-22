from pathlib import Path
p=Path('tools/verify_combi_seamless_music.py');s=p.read_text().replace('import struct,json,re,hashlib','import struct,json,re,hashlib,math')
a=s.index('# The AA $85 control');b=s.index('control=(ROOT/',a)
s=s[:a]+'''# Compare the complete $85 DAC schedule before and after mapping changes.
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
'''+s[b:]
s=s.replace('control_85_no_muted_voice=True','control_85_entire_dac_schedule_unchanged=True')
p.write_text(s)
