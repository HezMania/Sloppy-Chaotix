"""Real monitor rewards, full timer expiry, overlap, refresh and music restore."""
import ctypes as C
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address

ROOT=Path(__file__).resolve().parents[1]
P1=0xd000


def scenario(region,hybrid=True):
    em.test_rom=lambda:(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()
    symbol=address if hybrid else em.address
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    symbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())}
    romsymbols={k:int(v,16) for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())}
    c.dll.retro_serialize_size.restype=C.c_size_t
    size=c.dll.retro_serialize_size();state=C.create_string_buffer(size)
    def sound():
        assert c.dll.retro_serialize(state,size)
        raw=state.raw;p=12
        while p+5<size:
            k,n=struct.unpack_from('<BI',raw,p);p+=5
            if k==4:
                assert n==8192
                return raw[p:p+n]
            p+=n
        raise AssertionError('No Z80 RAM snapshot')
    def field(name):return sound()[symbols[name]]
    def music(zone):
        raw=sound();number=(0x82,0x81,0x83,0x84,0x85)[zone>>8]
        if zone>>8==4 and c.byte(0xf56c)&1:number=0x86
        lo=0x8000|(romsymbols[f'Music{number:02X}']&0x7fff)
        hi=0x8000|(romsymbols[{0x81:'Music82',0x82:'Music83',0x83:'Music84',0x84:'Music85',0x85:'Music86',0x86:'Music87'}[number]]&0x7fff)
        for i in range(1,6):
            p=struct.unpack_from('<H',raw,symbols['zTracksStart']+i*symbols['TrackSize']+3)[0]
            assert lo<=p<hi,('Wrong restored level music',hex(zone),i,hex(p),hex(lo),hex(hi))
    def long(a,v):c.word(a,v>>16);c.word(a+2,v)
    def blank(a):
        for i in range(0x4a):c.byte(a+i,0)
    def reload(mode,zone):
        c.word(0xff84,mode);c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480)
        assert c.byte(P1+5)==2 and c.byte(0xf600)==12
        c.byte(0xf7c8,1) # Lock movement, retaining the real player update/display/timers.
        c.byte(0xf744,1)
        for a in range(0xd940,0xf500,0x4a):blank(a)
        c.run(8)
        # Finish any callback interrupted by the initial fixture clear, then
        # restore the allocator invariant: every free object slot is zeroed.
        for a in range(0xd940,0xf500,0x4a):blank(a)
    def award(kind):
        obj=P1+60*0x4a;blank(obj);long(obj,symbol('Monitor'))
        c.byte(obj+0x2c,kind);c.byte(obj+0x47,250)
        c.byte((address('v_objstate')&65535)+252,0)
        c.word(obj+16,c.word(P1+16)+96);c.word(obj+20,c.word(P1+20))
        c.run(2);c.byte(obj+5,4) # Normal broken-monitor callback spawns its rising content.
        timer=0x38 if kind==3 else 0x36
        previous=c.word(P1+timer)
        for _ in range(70):
            c.run(1);value=c.word(P1+timer)
            if kind not in (3,5):
                if field('zFadeToPrevFlag')==7:break
            elif value>previous and value>=1199:break
            previous=value
        else:raise AssertionError(('Monitor reward did not activate',kind,value,hex(c.word(0xfe10)),c.word(0xff84),hex(c.word(obj)),hex(c.word(obj+2)),c.byte(obj+5),c.word(0xfe04)))
        if kind in (3,5):
            assert 1199<=value<=1200
            assert c.word(P1+0x34)==0,'Power-up overwrote damage-flash time'
            assert c.word(P1+0x32)==0,'Power-up overwrote player control/jump fields'
            assert c.byte(0xfe2e if kind==3 else 0xfe2d)==1
        return value
    def expire(kind):
        timer=0x38 if kind==3 else 0x36;flag=0xfe2e if kind==3 else 0xfe2d
        remaining=c.word(P1+timer);start=c.word(0xfe04)
        c.run(max(0,remaining-4))
        assert c.byte(flag)==1 and 1<=c.word(P1+timer)<=6,'Power-up ended early'
        for _ in range(10):
            c.run(1)
            if not c.byte(flag):break
        else:raise AssertionError(('Power-up did not expire',kind))
        elapsed=(c.word(0xfe04)-start)&65535
        assert abs(elapsed-remaining)<=1,('Countdown rate',kind,elapsed,remaining)
        assert c.word(P1+timer)==0
        c.run(8)
        if kind==3:
            assert [c.word(a) for a in (0xf760,0xf762,0xf764)]==[0x600,0xc,0x80]
            assert field('zTempoSpeedup')==0,'Music stayed sped up'
        else:
            assert all(c.word(P1+i*0x4a)==c.word(P1+i*0x4a+2)==0 for i in range(8,12)), 'Stars outlived invincibility'
        return elapsed
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    results=[]
    for mode,zone in ((0,0),(1,0x100),(2,0x200),(3,0x204),(1,0x201),(2,0x202),(3,0x203),(1,0x300),(3,0x304),(0,0x400),(3,0x404)):
        for kind in (3,5):
            reload(mode,zone);award(kind);c.run(8)
            if kind==3:assert field('zTempoSpeedup')==3
            elapsed=expire(kind);music(zone)
            results.append(dict(mode=mode,level=zone,powerup=kind,remaining_ticks=elapsed))
    # Collecting another shoe monitor refreshes only that timer.
    reload(1,0x200);award(5);c.run(180);award(3);c.run(300)
    inv_before=c.word(P1+0x36);award(3)
    assert c.word(P1+0x36)<inv_before and c.word(P1+0x38)>=1199
    # Pause preserves both countdowns; resuming uses normal gameplay ticks.
    c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
    timers=(c.word(P1+0x36),c.word(P1+0x38));c.run(120)
    assert timers==(c.word(P1+0x36),c.word(P1+0x38))
    c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
    expire(5);assert c.byte(0xfe2e)==1;music(0x200)
    assert field('zTempoSpeedup')==3,'Invincibility expiry cancelled still-active shoes tempo'
    expire(3);music(0x200)
    # A 1-up that overlaps expiry must not restore the saved fast tempo later.
    reload(3,0x204);award(3);c.run(1100);award(2)
    assert c.byte(0xfe2e)==1 and field('zFadeToPrevFlag')==7
    expire(3);c.run(360)
    assert field('zTempoSpeedup')==0,'1-up restored expired Speed Shoes tempo'
    music(0x204)
    # Shoes collected during a 1-up affect the returning song, not the jingle.
    reload(2,0x200);award(2);award(3)
    assert field('zFadeToPrevFlag')==7 and field('zTempoSpeedup')==0
    assert field('zTempoSpeedupSave')==3
    c.run(360);assert field('zTempoSpeedup')==3;music(0x200)
    expire(3)
    # Reverse the award order, refresh invincibility, and expire shoes first.
    reload(0,0x100);award(3);c.run(180);award(5)
    assert field('zTempoSpeedup')==3,'Invincibility start cancelled shoe tempo'
    c.run(300);shoe_before=c.word(P1+0x38);award(5)
    assert c.word(P1+0x38)<shoe_before and c.word(P1+0x36)>=1199
    expire(3);assert c.byte(0xfe2d)==1
    expire(5);music(0x100)
    # A queued level-song restore also survives invincibility expiring in a 1-up.
    reload(1,0x200);award(5);c.run(1100);award(2)
    expire(5);c.run(360);music(0x200)
    # The AA power switch changes the song while shoes retain their timer and tempo.
    reload(1,0x400);award(3);c.byte(0xf56c,1);c.run(96)
    assert field('zTempoSpeedup')==3,'AA power transition cancelled shoe tempo'
    expire(3);music(0x400)
    # Level entry explicitly clears both active effects and their music speed.
    award(3);award(5);reload(3,0)
    assert not c.byte(0xfe2d) and not c.byte(0xfe2e)
    assert c.word(P1+0x36)==c.word(P1+0x38)==0
    assert field('zTempoSpeedup')==0
    assert [c.word(a) for a in (0xf760,0xf762,0xf764)]==[0x600,0xc,0x80]
    music(0)
    report=dict(region=region,hybrid=hybrid,full_expirations=results,repeat_refresh=True,
                independent_overlap=True,pause=True,one_up_during_expiry=True,
                shoes_during_one_up=True,invincibility_expiry_during_one_up=True,
                level_reload_clears_effects=True,
                normal_speed_and_music_restored=True,unrelated_player_fields_preserved=True)
    (ROOT/f'32x/generated/test-powerup-timers-{region}-{"32x" if hybrid else "md"}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto','md' not in sys.argv)),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
