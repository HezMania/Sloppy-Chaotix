"""Selected Super music source, playback, looping, interruptions and lifecycle."""
import ctypes as C,json,os,re,struct,subprocess,sys,traceback,wave
import test_super_sonic as t
from test_super_gameplay import call,swap

def zram(c):
    c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n)
    assert c.dll.retro_serialize(b,n);at=12
    while at+5<n:
        kind,size=struct.unpack_from('<BI',b.raw,at);at+=5
        if kind==4:return b.raw[at:at+size]
        at+=size
    raise AssertionError('No Z80 state')

def sound(c,command,sfx=False):
    original=c.word(0xd000)<<16|c.word(0xd002)
    code=f''' org $FFFFA300
 move.l #${original:X},(a0)
 movem.l d0-d7/a0-a6,-(sp)
 move.w #${command:X},d0
 jsr (${t.address('PlaySound_Special'if sfx else 'PlaySound'):X}).l
 movem.l (sp)+,d0-d7/a0-a6
 jmp (${original:X}).l
'''
    stem=t.OUT/f'super-music-event-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
    p=subprocess.run([str(t.ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,v)
    t.put(c,0xd000,0xffffa300);c.run(4)

def main():
    symbols={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(t.ROOT/'sound/s3k/driver.h').read_text())}
    songs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(t.ROOT/'sound/s3k/boss-rom.h').read_text())}
    low=0x8000|(songs['MusicD7']&0x7fff);end=0x8000|(songs['MusicD7End']&0x7fff)
    first=symbols['zTracksStart'];stride=symbols['TrackSize']
    pc=lambda z,i:struct.unpack_from('<H',z,first+i*stride+3)[0]
    def playing(c):
        z=zram(c)
        assert z[symbols['zCurrentTempo']]==6,('Super tempo',z[symbols['zCurrentTempo']])
        assert all(z[first+i*stride]&128 and low<=pc(z,i)<end for i in range(7)),[(i,pc(z,i))for i in range(9)]
        assert all(not z[first+i*stride]&128 for i in (7,8)),'Retail silent PSG tracks started'
        return z
    c=t.boot(0,1,0x200,2);t.transform(c,999);playing(c)
    audio=bytearray();samples=set();pcs=set();wraps=0;previous=None
    listing=(t.ROOT/'sound/s3k/boss-rom.lst').read_text()
    def loc(name):
        m=re.search(r'/\s*([0-9A-Fa-f]+) :[^\n]*'+name+':',listing);assert m,name
        return 0x8000|(int(m[1],16)&0x7fff)
    # The lead's last jump goes from the main phrase back to its opening rest.
    leadstart=loc('SuperMusic_0030');leadrest=loc('SuperMusic_0035');leadend=loc('SuperMusic_0082')
    c.audio.clear()
    for tick in range(900):
        c.word(0xfe20,999);c.run(8);z=playing(c);now=pc(z,1)
        if previous is not None and previous>=leadend and leadstart<=now<=leadrest:wraps+=1
        previous=now;samples.add(z[first+13]);pcs.add(now)
        if len(audio)<44100*4*30:audio.extend(c.audio[:44100*4*30-len(audio)])
        c.audio.clear()
        if wraps>=2 and tick>250:break
    assert wraps>=2 and len(pcs)>=12,(wraps,len(pcs))
    assert samples<={0x80,0xa0,0xa1},samples
    pcm=struct.unpack('<'+'h'*(len(audio)//2),audio);assert max(pcm)-min(pcm)>1000,'Silent Super music'
    with wave.open(str(t.ROOT/'sound/s3k/generated/super-sonic-preview.wav'),'wb')as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(audio)
    for command in(0xb5,0xac,0xa1):sound(c,command,True);c.run(120);playing(c)
    sound(c,0x88);c.run(300);playing(c)
    sound(c,0x87);playing(c)
    swap(c);playing(c);swap(c);playing(c)
    sound(c,0x92);assert zram(c)[symbols['zCurrentTempo']]!=6
    call(c,'Water_RestoreMusic');playing(c)
    c.word(0xfe20,1);c.word(0xf7f6,1);c.run(12);assert not c.byte(0xf7f4)
    z=zram(c);assert not low<=pc(z,1)<end,'Super music did not revert'
    t.enter_stage(c,0x800);t.transform(c,999);playing(c);call(c,'Super_Revert');z=zram(c);assert not low<=pc(z,1)<end
    report=dict(rom_sha256=t.hashlib.sha256(t.ROM.read_bytes()).hexdigest(),passed=True,lead_loops=wraps,lead_positions=len(pcs),DAC_samples=sorted(samples),original_five_FM_one_PSG=True,original_two_silent_PSG=True,ring_hit_checkpoint_interruptions=True,one_up_return=True,invincibility_override=True,water_restore=True,swaps=True,ring_expiry_restore=True,hub_restore=True)
    (t.ROOT/'sound/s3k/generated/test-super-music.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
    try:main()
    except BaseException:traceback.print_exc();sys.stdout.flush();os._exit(1)
    sys.stdout.flush();os._exit(0)
