"""Decode retail Sonic 2's Saxman song and adapt its SMPS commands to S3K."""
import hashlib,json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT.parent/'Sonic 2/sound/music/Supersonic.bin'
BASE=0x1380

def saxman(src):
    end=2+int.from_bytes(src[:2],'little');at=2;out=bytearray()
    assert end==len(src)
    while at<end:
        bits=src[at];at+=1
        for bit in range(8):
            if at>=end:break
            if bits&(1<<bit):out.append(src[at]);at+=1
            else:
                lo,hi=src[at:at+2];at+=2
                offset=(((hi&0xf0)<<4)|lo)+0x12;offset&=0xfff
                for i in range((hi&15)+3):out.append(out[offset+i] if offset+i<len(out) else 0)
    return bytes(out)

def main():
    source=SOURCE.read_bytes();data=saxman(source)
    ptr=lambda at:int.from_bytes(data[at:at+2],'little')-BASE
    voice=ptr(0);fm,psg,div,tempo=data[2:6]
    assert (fm,psg)==(6,3)
    heads=[];at=6
    for n in range(fm):heads.append((('DAC' if n==0 else f'FM{n}'),ptr(at),data[at+2:at+4]));at+=4
    for n in range(psg):heads.append((f'PSG{n+1}',ptr(at),data[at+2:at+6]));at+=6
    code={};kinds={};todo=[(p,'DAC' if n=='DAC' else 'PSG' if n.startswith('PSG') else 'FM')for n,p,_ in heads]
    one={0xe0:'smpsPan',0xe1:'smpsDetune',0xe2:'smpsNop',0xe5:'smpsChanTempoDiv',0xe6:'smpsAlterVol',0xe8:'smpsNoteFill',0xe9:'smpsChangeTransposition',0xea:'smpsSetTempoMod',0xeb:'smpsSetTempoDiv',0xec:'smpsPSGAlterVol',0xef:'smpsFMvoice',0xf3:'smpsPSGform',0xf5:'smpsPSGvoice'}
    zero={0xe3:'smpsReturn',0xe4:'smpsFade',0xe7:'dc.b $E7',0xed:'smpsClearPush',0xee:'smpsStopSpecial',0xf1:'smpsModOn',0xf2:'smpsStop',0xf4:'smpsModOff',0xf9:'smpsMaxRelRate'}
    drums=set();envs=set();ops=set()
    while todo:
        pos,kind=todo.pop()
        while pos not in code:
            assert at<=pos<voice,(hex(pos),voice)
            start=pos;op=data[pos];pos+=1;ops.add(op if op>=0xe0 else 0)
            if op<0xe0:
                if kind=='DAC' and op>0x80:
                    assert op<=0x91,hex(op)
                    drums.add(op);text=f'dc.b dS2'+['Kick','Snare','Clap','Scratch','Timpani','HiTom','VLowClap','HiTimpani','MidTimpani','LowTimpani','VLowTimpani','MidTom','LowTom','FloorTom','HiClap','MidClap','LowClap'][op-0x81]
                else:text=f'dc.b ${op:02X}'
            elif op in one:
                val=data[pos];pos+=1
                macro=one[op]
                if kind=='PSG' and op==0xe6:macro='smpsPSGAlterVolS2'
                if op==0xf5:
                    envs.add(val);val=0x27+val if val else 0
                text=f'{macro} ${val:02X}'
                if op==0xe0:text+=', $00'
            elif op in zero:text=zero[op]
            elif op==0xf0:
                text='smpsModSet '+','.join(f'${x:02X}'for x in data[pos:pos+4]);pos+=4
            elif op in (0xf6,0xf7,0xf8):
                args=''
                if op==0xf7:args=','.join(f'${x:02X}'for x in data[pos:pos+2])+',';pos+=2
                target=ptr(pos);pos+=2
                todo.append((target,kind))
                text={0xf6:'smpsJump',0xf7:'smpsLoop',0xf8:'smpsCall'}[op]+' '+args+f'SuperMusic_{target:04X}'
            else:raise ValueError((hex(start),hex(op)))
            code[start]=(pos,text);kinds[start]=kind
            if op in (0xe3,0xe4,0xf2,0xf6):break
    # Every source stream byte is visited once; branch destinations therefore
    # cannot silently point into a note's operand or omitted data.
    cursor=at
    for start,(end,_)in sorted(code.items()):
        assert start==cursor,(start,cursor)
        cursor=end
    assert cursor==voice
    # Source PSG envelopes 4/9 are exactly Sonic 1 envelopes 4/9, including
    # their last-value hold. Reuse the existing converted Z80 copies.
    assert (ROOT/'sound/psg/psg4.bin').read_bytes()==bytes([0,0,2,3,4,4,5,5,5,6,128])
    assert (ROOT/'sound/psg/psg9.bin').read_bytes()==bytes([*range(16),128])
    lines=['; Generated from the original Sonic 2 Supersonic.bin.','SuperMusic_Header:',' smpsHeaderStartSong 2',' smpsHeaderVoice SuperMusic_Voices',f' smpsHeaderChan {fm},{psg}',f' smpsHeaderTempo ${div:02X},${tempo:02X}']
    for name,p,args in heads:
        suffix=','.join(f'${x:02X}'for x in args)
        if name.startswith('PSG') and args[-1]:
            envs.add(args[-1]);suffix=','.join(f'${x:02X}'for x in (*args[:-1],0x27+args[-1]))
        lines.append(f' smpsHeader'+('PSG' if name.startswith('PSG')else 'DAC' if name=='DAC'else 'FM')+f' SuperMusic_{p:04X},'+suffix)
    for p,(_,text)in sorted(code.items()):lines.extend((f'SuperMusic_{p:04X}:',' '+text))
    voices=data[voice:];assert len(voices)%25==0
    converted=bytearray()
    for v in range(0,len(voices),25):
        raw=voices[v:v+25];algorithm=raw[0]&7;converted.append(raw[0])
        for group in range(6):
            row=bytearray(raw[1+group*4:5+group*4]);row[1],row[2]=row[2],row[1]
            if group==5:
                masks=[algorithm==7,algorithm>=4,algorithm>=5,True]
                row=bytearray((x&127)|(128 if carrier else 0)for x,carrier in zip(row,masks))
            converted.extend(row)
    lines.append('SuperMusic_Voices:')
    for p in range(0,len(converted),25):lines.append(' dc.b '+','.join(f'${x:02X}'for x in converted[p:p+25]))
    (ROOT/'sound/s3k/music/MusD7 - Super Sonic.asm').write_text('\n'.join(lines)+'\n')
    report=dict(source=str(SOURCE),sha256=hashlib.sha256(source).hexdigest(),decoded_bytes=len(data),voice_offset=voice,voices=len(voices)//25,commands=len(code),source_commands=sorted(ops),source_dac_notes=sorted(drums),source_envelopes=sorted(envs),external_command='0xD7',internal_song='0x23',source_fm_channels=5,source_psg_channels=3,source_dac_channels=1)
    (ROOT/'sound/s3k/generated/super-music-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report)
if __name__=='__main__':main()
