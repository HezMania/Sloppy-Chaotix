"""Blue-ring NTSC windows; unchanged >=598/600 updates and <=1 hold."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from functools import lru_cache
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from test_ring_loss import RenderState
from test_mm_32x import coherent_native_source,long,blank
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def main(kind):
    rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    tails_leads=kind=='slopes-tails';slopes=kind.startswith('slopes');busy=kind!='flat'
    c.word(0xff84,3 if tails_leads else 1);c.byte(0xffe3,0);c.byte(0xfff6,0);c.byte(0xff97,0)
    enter_stage(c,0x600 if slopes else 0x200 if busy else 0x100)
    if slopes:
        c.word(0xf700,1976);c.word(0xf704,739);seed_grounded_spawn(c,2136,835)
    else:seed_grounded_spawn(c,c.word(0xd010),c.word(0xd014))
    c.run(60)
    c.word(0xd034,127);c.word(0xd4d4,123);c.byte(0xfe2d,1);c.run(8)
    ptr=lambda a:c.word(a)<<16|c.word(a+2)
    P,Q=0xd000,0xd4a0;flag=address('v_blue_ring')&65535
    def free():return next(a for a in range(0xd940,0xf500,74)if not ptr(a))
    def ambient():
        # Full resident small-ring physics/render load; disable claims so the
        # exact large-ring award can be checked without simultaneous +1 awards.
        for i in range(32):
            a=free();blank(c,a);long(c,a,address('RingLoss'))
            c.byte(a+4,0x44);c.byte(a+5,2);c.byte(a+7,8)
            c.word(a+8,0x180);c.word(a+10,0x27b2);long(c,a+12,address('Map_Ring'))
            c.word(a+16,c.word(0xf700)+16+i*9);c.word(a+20,c.word(0xf704)+80+(i&3)*8)
            c.word(a+0x1e,0x0808);c.word(a+0x1a,0xfd00)
            long(c,a+0x30,0x8000 if i&1 else 0xffff8000)
        c.byte(address('v_ani3_time')&65535,255)
    if busy:ambient()
    meter=RenderState(c);first=meter.sample()[0];previous=first;start=c.word(0xfe04)
    hud_start=c.word(0xf59a);object_start=c.word(0xf59c)
    listing=(ROOT/'32x/generated/sh2.lst').read_text()
    labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('PackedFrame','TailsCommands','Command','DrawTarget','HudFrame')}
    pub=((address('Mars_Publish'),address('Mars_SendStage')),(address('Mars_ReadPose'),address('Mars_TailFrameIDs')))
    r=dict(kind=kind,video_frames=600,longest_hold=0,peak_ambient=0,peak_large=0,large_model_frames=0,sparkle_frames=0,hud_active=0,active_pair_frames=0,submitted_both=0,decoded_both=0,blue_hud_frames=0,curve_frames=0,hold_trace=[])
    held=0;source_visible=bool(c.word(0xf586)&6==6);root=None;stored=None;collected=False;monitor=False;xs=[]
    for frame in range(600):
        c.word(P+0x34,127);c.word(Q+0x34,123)
        if busy:c.byte(address('v_ani3_time')&65535,255)
        if frame==10:
            a=free();blank(c,a);long(c,a,address('PowerUp'));c.byte(a+0x20,10)
            c.word(a+16,c.word(P+16));c.word(a+20,c.word(P+20)-16)
        if frame==110:
            assert c.byte(flag)==1,'Monitor did not arm during normal updates'
            c.word(0xfe20,137);c.byte(0xfe2c,0);original=ptr(P)
            code=struct.pack('>HIHHHIH',0x20bc,original,0x45f8,Q,0x4eb9,address('HurtSonic'),0x4e75)
            for i,v in enumerate(code):c.byte(0xf5c0+i,v)
            long(c,P,0xfffff5c0)
        if frame==190:
            assert root is not None and ptr(root)==address('BlueRing')
            assert c.byte(root+0x28)==0x5a and not c.word(root+0x34),'Pickup delay did not finish'
            collector=Q if kind=='busy' else P
            c.word(collector+0x34,0)
            c.word(root+16,c.word(collector+16));c.word(root+18,0)
            c.word(root+20,c.word(collector+20));c.word(root+22,0)
            c.word(root+24,0);c.word(root+26,0);c.byte(root+4,0xc4)
        if slopes:
            x=c.word(P+16);c.buttons={6 if x>2232 else 7 if x<2040 else next(iter(c.buttons or{7}))}
        c.run(1);now,models=meter.sample()
        held=held+1 if now==previous else 0;previous=now;r['longest_hold']=max(r['longest_hold'],held)
        if held and len(r['hold_trace'])<12:r['hold_trace'].append(dict(frame=frame,held=held,native=c.word(0xfe04)))
        r['hud_active']+=bool(c.word(0xf58e)&16)
        r['active_pair_frames']+=ptr(P)==address('SonicPlayer')and ptr(Q)==address('TailsFollower')
        small=sum(ptr(a)==address('RingLoss')and c.byte(a+5)==2 for a in range(0xd940,0xf500,74));r['peak_ambient']=max(r['peak_ambient'],small)
        large=[a for a in range(0xd940,0xf500,74)if ptr(a)==address('BlueRing')];r['peak_large']=max(r['peak_large'],len(large))
        if root is None and large:root=large[0];stored=c.word(root+0x38);assert stored==137
        if frame>=190 and c.word(0xfe20)==137:collected=True
        r['large_model_frames']+=any(46<=m<=49 for m in models);r['sparkle_frames']+=any(m in(77,78)for m in models)
        sample=coherent_native_source(meter.buffer.raw,c.word(0xf586),pub)
        if sample is not None:source_visible=sample
        r['submitted_both']+=source_visible
        raw=meter.buffer.raw;at=12
        while at+5<len(raw):
            tag,n=struct.unpack_from('<BI',raw,at);at+=5
            if tag==36:
                d=raw[at:at+n]
                def w(name,delta=0):p=labels[name]+delta;return d[p+1]<<8|d[p]
                p=labels['DrawTarget'];target=int.from_bytes(bytes((d[p+1],d[p],d[p+3],d[p+2])),'big')
                if frame in(0,60,109,130,200,400):
                    r.setdefault('pose_samples',[]).append(dict(frame=frame,packed=hex(w('PackedFrame')),tails=hex(w('TailsCommands')),command=hex(w('Command')),target=target,native=hex(c.word(0xf586)),primary=[c.word(P+16),c.word(P+20),c.byte(P+5)],partner=[c.word(Q+16),c.word(Q+20),c.byte(Q+5)],ai=c.word(0xf500)))
                r['decoded_both']+=bool(w('PackedFrame')&127)and bool(w('TailsCommands')&0x200)and(target!=0 or bool(w('Command')&0x200))
                r['blue_hud_frames']+=bool(d[labels['HudFrame']+14]&2)
                break
            at+=n
        if slopes:r['curve_frames']+=not c.byte(P+0x2a)&2 and c.byte(P+0x26)not in(0,255);xs.append(c.word(P+16))
    c.buttons.clear()
    r.update(gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=(previous-first)&0xffffffff,hud_failures=(c.word(0xf59a)-hud_start)&65535,object_failures=(c.word(0xf59c)-object_start)&65535,large_value=stored,collected=collected,collector='Tails follower'if kind=='busy'else'Tails leader'if tails_leads else'Sonic leader',x_range=[min(xs),max(xs)]if xs else None)
    r['passed']=r['gameplay_updates']>=598 and r['presented_frames']>=598 and r['longest_hold']<=1 and not r['hud_failures'] and not r['object_failures']
    r['passed'] &= r['hud_active']>=598 and r['active_pair_frames']>=598 and r['submitted_both']>=598 and r['decoded_both']>=598
    r['passed'] &= r['peak_large']==1 and r['large_model_frames']>=30 and r['sparkle_frames']>=2 and r['blue_hud_frames']>=30 and collected
    if busy:r['passed'] &=r['peak_ambient']==32
    if slopes:r['passed'] &=r['curve_frames']>=100 and max(xs)-min(xs)>=128
    r.update(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),minimum_updates=598,minimum_presentations=598,maximum_hold=1,emulator='PicoDrive NTSC',flash_timer_fixture='Primary127/follower123 retain both visible sprites; released for the chosen collector',loading_excluded=True)
    (ROOT/f'32x/generated/blue-ring-ntsc-{kind}.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r),flush=True)
    assert r['passed'],r

if __name__=='__main__':
    try:main(sys.argv[1])
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
