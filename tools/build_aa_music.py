"""Adapt both original Amazing Arena songs to S3K with S1/S2 DAC percussion."""
import json,math,re
from pathlib import Path
from build_ssz_music import parse,number
ROOT=Path(__file__).resolve().parents[1];SOUND=ROOT/'sound/s3k'
SAMPLES={'pElecKick':'dS2Kick','pKick':'dKick','pElecSnare':'dS2Snare','pSnare':'dSnare','pTomHi':'dS2HiTom','pTomMid':'dS2MidTom','pTomLo':'dS2LowTom','pClap':'dS2Clap','pCrash':'dS2Clap','pSplash':None,'pClickHi':'dS2HiClap','pClickLo':'dS2LowClap','pElecHiHat':None,'pBell':'dTimpani','pBongoHi':'dS2HiTom','pBongoLo':'dS2LowTom','pSnap':'dS2Clap'}
def pwm(labels,code,start):
 pc=labels[start];stack=[];loops={};note='nRst';duration=0;tick=0;seen={};events=[];tie=False
 for _ in range(200000):
  state=(pc,tuple(stack),tuple(sorted((k,v) for k,v in loops.items() if v)),note,duration,tie)
  if state in seen:return dict(events=events,loop_start=seen[state],period=tick-seen[state])
  seen[state]=tick;op,args=code[pc];pc+=1
  if op=='byte':
   value=args
   if value=='smpsNoAttack':tie=True;continue
   if value.startswith(('p','n')) or number(value)>=128:
    note=value
    if pc<len(code) and code[pc][0]=='byte' and code[pc][1].startswith(('$','0','1','2','3','4','5','6','7','8','9')) and number(code[pc][1])<128:duration=number(code[pc][1]);pc+=1
   else:duration=number(value)
   assert duration>0
   if note in SAMPLES and not tie:events.append((tick,note))
   tick+=duration;tie=False
  elif op=='smpsCall':stack.append(pc);pc=labels[args[0]]
  elif op=='smpsReturn':pc=stack.pop()
  elif op=='smpsJump':pc=labels[args[0]]
  elif op=='smpsLoop':
   index,count=number(args[0]),number(args[1]);count=count or 256;loops[index]=loops.get(index,0) or count;loops[index]-=1
   if loops[index]:pc=labels[args[2]]
  elif op=='smpsStop':return dict(events=events,loop_start=tick,period=0,ended=True)
  elif op=='smpsFMAlterVol':pass
  else:raise ValueError((start,op,args))
 raise ValueError('Unbounded PWM track')
def song(source,prefix,slot,omitted,zone="AA"):
 text=source.read_text();labels,code=parse(text);tracks=[pwm(labels,code,prefix+'_PWM'+str(n)) for n in range(1,5)]
 start=max(t['loop_start'] for t in tracks);period=math.lcm(*(t['period'] for t in tracks if t['period']))if any(t['period']for t in tracks)else 0;assert period<50000;events={}
 for track in tracks:
  for time,note in track['events']:
   if time<track['loop_start']:
    if time<start+period:events.setdefault(time,[]).append(note)
   else:
    while time<start+period:events.setdefault(time,[]).append(note);time+=track['period']
 def rank(note):return 5 if 'Snare' in note else 4 if 'Tom' in note or 'Bongo' in note else 3 if 'Kick' in note else 2 if 'Bell' in note else 1
 # These PWM cymbal/hi-hat hits have no suitable S1/S2 DAC equivalent.
 # Omit them before collision priority so simultaneous real drums survive.
 audible={time:[n for n in notes if SAMPLES[n] is not None]for time,notes in events.items()}
 selected={time:SAMPLES[max(notes,key=rank)]for time,notes in audible.items()if notes}
 # Fixed 96-tick patterns deduplicate the original long, phase-shifting PWM loop.
 # A boundary without an attack uses SMPS no-attack, preserving the prior sample.
 patterns={};sequence=[]
 def chunk(a,b):
  points=sorted({a,b}|{t for t in selected if a<=t<b});out=[]
  for at,nxt in zip(points,points[1:]):
   note=selected.get(at,'nRst' if at==0 else 'smpsNoAttack');duration=nxt-at
   while duration:
    length=min(duration,127);out.append((note,length));duration-=length;note='smpsNoAttack'
  key=tuple(out)
  if key not in patterns:patterns[key]=f'{prefix}_DACPattern{len(patterns)}'
  return patterns[key]
 for a in range(0,start,96):sequence.append(chunk(a,min(start,a+96)))
 loop=[]
 for a in range(start,start+period,96):loop.append(chunk(a,min(start+period,a+96)))
 head=text[:text.index(prefix+'_PWM1:')].replace('smpsHeaderStartSong 8','smpsHeaderStartSong 3')
 head=re.sub(r'^\s*smpsHeaderFM\s+'+prefix+'_FM'+str(omitted)+r'[^\n]*\n','',head,flags=re.M)
 head=re.sub(r'^\s*smpsHeaderPWM[^\n]*\n','',head,flags=re.M)
 head=head.replace('\tsmpsHeaderFM        '+prefix+'_FM1','\tsmpsHeaderDAC       '+prefix+'_DAC\n\tsmpsHeaderFM        '+prefix+'_FM1',1)
 head=re.sub(r'smpsPitchSlideSpeed\s+(\$[0-9A-F]+)',r'smpsModSet          $01, $01, \1, $7F',head)
 envelopes={'00':'$00','02':'$31','04':'$32','05':'$33','06':'$34','07':'$37','08':'$35','09':'$38','0C':'$36'}
 for old,new in envelopes.items():head=head.replace('cTone_'+old,new)
 voices=text[text.index(prefix+'_Voices:'):]
 percussion=prefix+'_DAC:\n'+''.join('        smpsCall '+p+'\n' for p in sequence)+prefix+'_DACLoop:\n'+''.join('        smpsCall '+p+'\n' for p in loop)+('        smpsJump '+prefix+'_DACLoop\n' if period else '        smpsStop\n')
 for pattern,label in patterns.items():percussion+=label+':\n'+''.join(f'        dc.b {note},${length:02X}\n' for note,length in pattern)+'        smpsReturn\n'
 (SOUND/f'music/Mus{slot:02X} - {zone}.asm').write_text(f'; Generated local original {zone} score; S1/S2 DAC drums.\n'+head+percussion+voices)
 return dict(source=source.name,slot=hex(slot),fm_parts=5,omitted_fm=omitted,psg_parts=3,drums='S1/S2',pwm_loops=[{k:v for k,v in t.items() if k!='events'} for t in tracks],dac_loop_ticks=period,dac_prefix_ticks=start,dac_patterns=len(patterns),samples=sorted(set(selected.values())))
def main():
 reports=[song(SOUND/'music/AA Labyrinth Source.asm','Labyrinth',0x85,6),song(SOUND/'music/AA New Moon Source.asm','NewMoon',0x86,4)]
 text=(SOUND/'music/BBZ Source Envelopes.asm').read_text();labels=re.findall(r'Z80_ADDR (\w+)',text);envelopes='; Exact original AA PSG envelopes7 and9.\n'
 for n in (7,9):
  block=text.split(labels[n-1]+':',1)[1].split(labels[n]+':',1)[0]
  envelopes+=f'AA_PSG{n}:\n'+block.replace('dc.b','db')+'\n'
 (SOUND/'generated/aa-envelopes.asm').write_text(envelopes);(SOUND/'generated/aa-music-report.json').write_text(json.dumps(reports,indent=2)+'\n')
 print('AA music:',[(r['source'],r['dac_loop_ticks'],r['dac_patterns']) for r in reports])
if __name__=='__main__':main()
