"""Selected visual/gameplay checks for moving-room button, riders and scenery."""
import hashlib,json,os,struct,sys,traceback
from functools import lru_cache
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from test_mm_32x import long,blank
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def main(act=0,mode=1,index=0):
    rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
    b=(ROOT/f'objpos/mm{act+1}-day.bin').read_bytes()
    records=[struct.unpack_from('>HHBB',b,i)for i in range(0,len(b)-5,6)if b[i+4]&127==0x6c]
    x,y,_,sub=records[index];y&=8191
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,mode);c.byte(0xffe3,0);c.byte(0xfff6,0);c.byte(0xff97,0)
    enter_stage(c,0x500+act)
    ptr=lambda a:c.word(a)<<16|c.word(a+2)
    # Isolate this real layout controller; preserve live player physics,
    # collision, scroll/deformation and the actual level's tile scenery.
    for a in range(0xd940,0xf500,74):blank(c,a)
    for i in range(48):c.byte(0x9f20+i,0)
    c.word(0xf568,0);c.word(0xf56a,0);c.byte(0xf744,0)
    c.word(0xf700,max(0,x-160));c.word(0xf704,max(0,y-112))
    seed_grounded_spawn(c,x,y-24);c.run(2)
    O=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('MM_Obj234')and c.byte(a+44)==sub),None)
    if O is None:
        c.byte(0x9f29,c.byte(0x9f29)&~16)
        O=next(a for a in range(0xd940,0xf500,74)if not ptr(a));blank(c,O);long(c,O,address('MM_Obj234'));c.word(O+16,x);c.word(O+20,y);c.byte(O+44,sub)
    trace=[];phases=[];leader_tag=None
    for tick in range(700):
        if c.byte(O+0x3c)in(3,4,5,6):
            if leader_tag is None:leader_tag=c.byte(0xd02c)
            c.buttons={1}if tick%31==0 else set()
        c.run(1);phase=c.byte(O+0x3c);phases.append(phase)
        if phase==6 and leader_tag is not None:assert c.byte(0xd02c)==leader_tag,'Locked ride accepted leader swap'
        if phase==6:
            ox,oy=c.word(O+16),c.word(O+20);cx,cy=c.word(0xf700),c.word(0xf704);bx,by=c.word(0xf708),c.word(0xf70c)
            trace.append(dict(tick=tick,object=[ox,oy],camera=[cx,cy],background=[bx,by],primary=[c.word(0xd010),c.word(0xd014)],partner=[c.word(0xd4b0),c.word(0xd4b4)],relative=[(ox-cx+bx)&65535,(oy-cy+by)&65535],rider_error=[c.word(0xd010)-ox,c.word(0xd014)+c.byte(0xd01e)+8-oy],partner_error=[c.word(0xd4b0)-ox,c.word(0xd4b4)+c.byte(0xd4be)+8-oy]if mode&1 else None))
        if phase==8:break
    assert trace and phases[-1]==8,('Trip failed',act,mode,sub,phases[-1],len(trace),hex(c.byte(0x9f29)),[c.word(0xd010),c.word(0xd014)], [c.word(O+16),c.word(O+20)])
    c.buttons.clear()
    assert not c.word(0xf568)and not c.word(0xf56a)and not c.byte(0x9f40),'Ride did not release control/camera'
    for t in trace:
        assert max(map(abs,t['rider_error']))<=8,('Primary separated from pad',t)
        if mode&1:assert max(map(abs,t['partner_error']))<=8,('Follower separated from pad',t)
    c.run(20);assert c.byte(O+0x3c)==8,'Completed controller restarted'
    if mode&1:
        before=c.byte(0xd02c);c.word(0xf500,6);c.buttons={1};c.run(2);c.buttons.clear();c.run(4)
        assert c.byte(0xd02c)!=before,'Leader swap did not resume after the trip'
    ranges=[max(t['relative'][i]for t in trace)-min(t['relative'][i]for t in trace)for i in range(2)]
    result=dict(act=act+1,mode=mode,subtype=sub,travel_frames=len(trace),relative_drift=ranges,trace=trace,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),timing_not_selected=True,passed=max(ranges)<=8)
    (ROOT/f'32x/generated/mm-ship-alignment-{sub}-{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items()if k!='trace'}),flush=True)
    assert result['passed'],('Ship/player visual drift',ranges)

if __name__=='__main__':
    try:main(*map(int,sys.argv[1:]))
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
