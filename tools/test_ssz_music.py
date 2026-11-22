"""Exercise Speed Slider music, complete percussion loops, rings and 1-up restore."""
import json,os,re,struct,subprocess,sys,traceback,wave
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def instrumented_rom():
    rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());base=0x7ff00
    assert rom[base:base+256]==bytes([255])*256
    source=f''' org ${base:X}
 moveq #0,d0
 move.b ($FFFFF5C0).w,d0
 beq.s snapshot
 clr.b ($FFFFF5C0).w
 jsr (${address('PlaySound'):X}).l
snapshot:
 tst.b ($FFFFF5C1).w
 beq.s done
 clr.b ($FFFFF5C1).w
 move.w #$100,($A11100).l
waitbus:
 btst #0,($A11100).l
 bne.s waitbus
 lea ($A01BF0).l,a0
 lea ($FFFFA000).w,a1
 move.w #$40F,d0
copy:
 move.b (a0)+,(a1)+
 dbf d0,copy
 move.w #0,($A11100).l
done:
 rts
'''
    folder=ROOT/'sound/s3k/generated';(folder/'ssz-test-hook.asm').write_text(source)
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-','sound/s3k/generated/ssz-test-hook.asm,sound/s3k/generated/ssz-test-hook.bin'],cwd=ROOT,capture_output=True)
    assert not p.returncode,p.stdout
    raw=(folder/'ssz-test-hook.bin').read_bytes();assert len(raw)<=256
    rom[base:base+len(raw)]=raw
    struct.pack_into('>I',rom,address('VBla_Music')+2,base)
    struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-0x200)//2)+'H',rom[0x200:]))&65535)
    return bytes(rom)

def scenario(region):
    emulator.test_rom=instrumented_rom
    emulator.address=address
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    symbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())}
    romsymbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
    start,end=(0x8000|romsymbols[n]&0x7fff for n in ('Music84','Music87'))
    assert romsymbols['Music84']!=romsymbols['Music81']
    def field(state,name):return state[symbols[name]-0x1bf0]
    first=symbols['zTracksStart']-0x1bf0;stride=symbols['TrackSize']
    def ptr(state,i):return struct.unpack_from('<H',state,first+i*stride+3)[0]
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    for act in range(5):
        core.word(0xfe10,0x300+act);core.word(0xfe02,1);core.run(480)
        snap=core.snapshot();assert field(snap,'zCurrentTempo')==0x4c,('SSZ song not selected',act)
        assert all(start<=ptr(snap,i)<end for i in range(9)),('Track outside SSZ music bank',act)
    # Stop player movement but leave the real music and effects driver running.
    ret=emulator.address('TTZ_Return')
    for slot in (0,16):
        a=0xd000+slot*0x4a;core.word(a,ret>>16);core.word(a+2,ret)
    core.command(0x84,3);core.audio.clear()
    dac_samples=set();lead=set();last=None;wraps=0
    allowed={0x80,0x81,0x82,0xa0,0xa1,0xa2,0xa3,0xa5,0xab,0xac,0xae,0xb0}
    for _ in range(1250):
        core.run(8);snap=core.snapshot();pointer=ptr(snap,0)
        if last is not None and pointer<last:wraps+=1
        last=pointer
        assert all(snap[first+i*stride]&128 for i in range(9)),'A music track stopped before its loop'
        assert all(start<=ptr(snap,i)<end for i in range(9)),'Invalid music pointer'
        assert all(0x2c<=snap[first+i*stride+9]<=0x30 for i in range(9)),'Track call stack overflow'
        note=snap[first+13];assert note in allowed,('Non-S1/S2 drum',hex(note))
        dac_samples.add(note);lead.add(ptr(snap,1))
        if wraps>=2:break
    assert wraps>=2 and len(lead)>30 and {0x81,0x82}<=dac_samples,(wraps,len(lead),dac_samples)
    pcm=struct.unpack('<'+'h'*(len(core.audio)//2),core.audio)
    assert max(pcm)-min(pcm)>1000,'Music audio was silent'
    with wave.open(str(ROOT/f'sound/s3k/generated/ssz-music-{region}.wav'),'wb') as output:
        output.setnchannels(2);output.setsampwidth(2);output.setframerate(44100);output.writeframes(bytes(core.audio[:44100*4*20]))
    for _ in range(20):
        core.command(0xb5,3);snap=core.snapshot()
        assert all(not snap[first+i*stride]&4 for i in (1,2,3)),'Rings stole a melody channel'
    core.run(160);core.command(0x88,300);snap=core.snapshot()
    assert field(snap,'zCurrentTempo')==0x4c,'1-up did not restore SSZ music'
    assert all(start<=ptr(snap,i)<end for i in range(9)),'1-up restored another song'
    core.command(0x87,3)
    display=emulator.address('Sonic_Display');core.word(0xd000,display>>16);core.word(0xd002,display)
    core.byte(0xfe2d,1);core.word(0xd036,1);core.run(8)
    assert field(core.snapshot(),'zCurrentTempo')==0x4c,'Invincibility restored another song'
    return dict(region=region,invincibility_restores_ssz=True,all_five_levels_select_ssz=True,complete_dac_loops=wraps,
                s1_s2_samples=sorted(hex(v) for v in dac_samples if v!=0x80),melody_positions=len(lead),rings_preserve_melody=True,one_up_restores_ssz=True)

if __name__=='__main__':
    try:
        if len(sys.argv)>1:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        report={}
        for region in ('auto','pal'):
            result=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
            assert result.returncode==0,result.stdout+result.stderr
            report[region]=json.loads(next(s[7:] for s in result.stdout.splitlines() if s.startswith('REPORT ')))
        (ROOT/'sound/s3k/generated/test-ssz-music.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
