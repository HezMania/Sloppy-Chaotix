"""Adapt Chaotix Speed Slider music to five FM voices, PSG and S1/S2 DAC drums."""
import json,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOUND=ROOT/'sound/s3k'
SAMPLES={'pElecKick':'dS2Kick','pKick':'dKick','pElecSnare':'dS2Snare','pSnare':'dSnare',
 'pTomHi':'dS2HiTom','pTomMid':'dS2MidTom','pTomLo':'dS2LowTom','pClap':'dS2Clap',
 'pCrash':'dS2Clap','pSplash':None,'pClickHi':'dS2HiClap','pClickLo':'dS2LowClap'}

def number(s):return int(s[1:],16) if s.startswith('$') else int(s)
def parse(text):
    labels={};code=[]
    for line in text.splitlines():
        line=line.split(';')[0].strip()
        if not line:continue
        if line.endswith(':'):labels[line[:-1]]=len(code);continue
        split=line.split(None,1);op=split[0];args=split[1] if len(split)>1 else ''
        if op=='dc.b':
            for value in args.replace('\t',' ').split(','):code.append(('byte',value.strip()))
        else:code.append((op,[v.strip() for v in args.split(',')]))
    return labels,code

def pwm_track(labels,code,start):
    pc=labels[start];stack=[];loops={};note='nRst';duration=0;tick=0;seen={};events=[]
    for _ in range(100000):
        state=(pc,tuple(stack),tuple(sorted((k,v) for k,v in loops.items() if v)),note,duration)
        if state in seen:return dict(events=events,loop_start=seen[state],period=tick-seen[state])
        seen[state]=tick;op,args=code[pc];pc+=1
        if op=='byte':
            value=args
            if value.startswith(('p','n')) or number(value)>=128:
                note=value
                if pc<len(code) and code[pc][0]=='byte' and code[pc][1].startswith(('$','0','1','2','3','4','5','6','7','8','9')) and number(code[pc][1])<128:
                    duration=number(code[pc][1]);pc+=1
            else:duration=number(value)
            assert duration>0,(start,tick,pc)
            if note in SAMPLES:events.append((tick,note))
            tick+=duration
        elif op=='smpsCall':stack.append(pc);pc=labels[args[0]]
        elif op=='smpsReturn':pc=stack.pop()
        elif op=='smpsJump':pc=labels[args[0]]
        elif op=='smpsLoop':
            index,count=number(args[0]),number(args[1]);count=count or 256
            loops[index]=loops.get(index,0) or count;loops[index]-=1
            if loops[index]:pc=labels[args[2]]
        elif op=='smpsFMAlterVol':pass # DAC percussion retains the original S1/S2 sample volumes.
        else:raise AssertionError((start,op,args))
    raise AssertionError(('Unbounded PWM interpreter',start))

def main():
    text=(SOUND/'music/SSZ Source.asm').read_text();labels,code=parse(text)
    tracks=[pwm_track(labels,code,f'SpeedOfSound_PWM{n}') for n in range(1,5)]
    loop_start=max(t['loop_start'] for t in tracks);period=math.lcm(*(t['period'] for t in tracks))
    assert period>0 and period<50000,(loop_start,period)
    events={}
    for track in tracks:
        for time,note in track['events']:
            if time<track['loop_start']:
                if time<loop_start+period:events.setdefault(time,[]).append(note)
            else:
                while time<loop_start+period:
                    events.setdefault(time,[]).append(note);time+=track['period']
    def rank(note):return 4 if 'Snare' in note else 3 if 'Tom' in note else 2 if 'Kick' in note else 1
    # Mute unsupported cymbal hits instead of substituting the S2 scratch.
    audible={time:[n for n in notes if SAMPLES[n] is not None]for time,notes in events.items()}
    selected={time:SAMPLES[max(notes,key=rank)]for time,notes in audible.items()if notes}
    def emit(start,end):
        points=sorted({start,end}|{t for t in selected if start<=t<end});out=[]
        for at,following in zip(points,points[1:]):
            sample=selected.get(at,'nRst');duration=following-at
            while duration:
                size=min(duration,0x7f);out.append(f'        dc.b {sample},${size:02X}');duration-=size;sample='nRst'
        return '\n'.join(out)+'\n'
    # Preserve the original five principal FM parts; FM6 is its delayed echo part.
    head=text[:text.index('SpeedOfSound_PWM1:')]
    head=head.replace('smpsHeaderStartSong 8','smpsHeaderStartSong 3')
    head=re.sub(r'^\s*smpsHeaderFM\s+SpeedOfSound_FM6[^\n]*\n','',head,flags=re.M)
    head=re.sub(r'^\s*smpsHeaderPWM[^\n]*\n','',head,flags=re.M)
    head=head.replace('\tsmpsHeaderFM        SpeedOfSound_FM1','\tsmpsHeaderDAC       SpeedOfSound_DAC\n\tsmpsHeaderFM        SpeedOfSound_FM1',1)
    # The source's short signed portamento runs become long, one-way modulation
    # ramps. Existing vibrato commands elsewhere remain unchanged.
    head=re.sub(r'smpsPitchSlideSpeed\s+(\$[0-9A-F]+)',r'smpsModSet          $01, $01, \1, $7F',head)
    envelopes={'00':'$00','02':'$31','04':'$32','05':'$33','06':'$34','08':'$35','0C':'$36'}
    for old,new in envelopes.items():head=head.replace('cTone_'+old,new)
    voices=text[text.index('SpeedOfSound_Voices:'):]
    percussion='SpeedOfSound_DAC:\n'+emit(0,loop_start)+'SpeedOfSound_DACLoop:\n'+emit(loop_start,loop_start+period)+'        smpsJump SpeedOfSound_DACLoop\n'
    (SOUND/'music/Mus84 - SSZ.asm').write_text('; Generated from the local Chaotix source; percussion uses only S1/S2 samples.\n'+head+percussion+voices)
    envtext=(SOUND/'music/BBZ Source Envelopes.asm').read_text();envlabels=re.findall(r'Z80_ADDR (\w+)',envtext)
    env='; Original Chaotix PSG envelopes used by Speed of Sound.\n'
    for n in (8,12):
        a=envtext.index(envlabels[n-1]+':');b=envtext.find('\n'+envlabels[n]+':',a)
        block=envtext[a:b if b>=0 else None].replace(envlabels[n-1]+':',f'SSZPSG{n}:').replace('dc.b','db')
        if n==12:
            assert '0, 0, 1, 1, 3, 3, 4, 5' in block and '$83' in block
            block='SSZPSG12 = VolEnv_0B ; byte-identical stock envelope'
        env+=block+'\n'
    (SOUND/'generated/ssz-envelopes.asm').write_text(env)
    report=dict(source_song='Speed of Sound',source_music_id=6,source_fm_channels=6,fm_channels=5,psg_channels=3,
                echo_part_omitted='FM6',drums='Original Sonic 1/2 samples',pwm_loops=[{k:v for k,v in t.items() if k!='events'} for t in tracks],
                dac_loop_start=loop_start,dac_loop_ticks=period,dac_events=len(selected),sample_names=sorted(set(selected.values())))
    (SOUND/'generated/ssz-music-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('SSZ music: Speed of Sound; 5 FM + 3 PSG + S1/S2 DAC percussion; loop',period,'ticks')

if __name__=='__main__':main()
