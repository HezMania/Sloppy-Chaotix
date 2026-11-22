"""Live five-level selection, shared collision, switches and gate checks."""
import json,os,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address

ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    starts=((264,1644),(264,1644),(232,1644),(312,2124),(232,1644))
    for act,start in enumerate(starts):
        core.word(0xfe10,0x200+act);core.word(0xfe02,1);core.run(480)
        assert core.word(0xfe10)==0x200+act and core.byte(0xf600)==12
        assert (core.word(0xd010),core.word(0xd014))==start,(act,start)
        assert core.word(0xf5b0)==0x201+act,'Renderer did not receive the level identity'
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    def obj(a,label,x,y,subtype=0):
        blank(a);long(a,address(label));core.word(a+16,x);core.word(a+20,y);core.byte(a+0x2c,subtype)
    def player(x,y):
        core.word(0xd010,x);core.word(0xd014,y)
    # Isolate object interactions from terrain and automatic placement loading.
    core.byte(0xf744,1)
    for slot in range(32,128):blank(0xd000+slot*0x4a)
    for slot in (0,16):
        a=0xd000+slot*0x4a;long(a,address('TTZ_Return'))
        core.byte(a+0x1e,19);core.byte(a+0x1f,9);core.word(a+16,0x100);core.word(a+20,0x600)
    switch=0xd000+60*0x4a;door=switch+0x4a;gate=door+0x4a
    # Use the current camera neighborhood so normal offscreen unloading applies.
    x=core.word(0xf700)+120;y=core.word(0xf704)+96
    obj(switch,'BBZZ_FloorSwitch',x,y);obj(door,'BBZZ_LinkDoor',x+64,y,0)
    core.run(2)
    assert core.byte(0xf570)==0 and core.byte(door+0x22)==2
    player(x-10,y);core.run(10)
    assert core.byte(0xf570)==1 and core.byte(switch+0x22)==1
    assert core.byte(door+0x22)==9,'The linked door did not open fully'
    player(x-64,y-48);core.run(3)
    assert core.byte(switch+0x22)==0 and core.byte(door+0x22)==9,'The source switch latch was lost'
    obj(gate,'BBZZ_RingDoor',x+144,y);core.word(0xfe20,0);core.run(2)
    assert core.byte(gate+0x22)==10
    core.word(0xfe20,50);player(x+144,y);core.run(10)
    assert core.byte(gate+0x22)==17,'The 50-ring gate did not open'
    for a in (switch,door,gate):blank(a)
    lift=switch
    core.word(0xff84,1)
    player(x,y-24);core.word(0xd000+16*0x4a+16,x-24);core.word(0xd000+16*0x4a+20,y-24)
    obj(lift,'BBZZ_TransportLift',x,y,0)
    core.run(2)
    assert core.word(0xf568)==lift and core.word(0xf56a)==lift,'The lift did not capture both players'
    phases=set()
    for _ in range(400):
        core.run(1);phases.add(core.byte(0xf563))
        if core.byte(lift+0x34)==5:break
    assert core.byte(lift+0x34)==5 and core.word(lift+20)==y+704,'Original lift travel/timing failed'
    assert core.word(0xf568)==0 and core.word(0xf56a)==0,'The lift did not release its players'
    assert set(range(1,8))<=phases,('Missing lift color phases',phases)
    blank(lift)
    # The pincer takes one character while the other remains controllable.
    x=core.word(0xf700)+160;y=core.word(0xf704)+80
    player(x-64,y+32);core.word(0xd034,0);core.byte(0xd005,2);core.byte(0xfe2c,1)
    obj(switch,'BBZZ_PincerEnemy',x,y)
    core.run(2)
    assert core.word(0xf568)==switch and core.word(0xf56a)==0,'The pincer capture affected the wrong player'
    core.run(55)
    assert core.word(0xf568)==0 and core.byte(0xd005)==4,'The pincer did not release and damage its captive'
    blank(switch);core.byte(0xd005,2);core.word(0xd034,0);core.byte(0xf56c,0)
    player(0x830,0x310+25);core.byte(0xd02a,0);core.word(0xd018,0);core.word(0xd01a,0)
    core.word(0xf700,0x790);core.word(0xf704,0x260)
    obj(door,'BBZZ_TallDoor',0x880,0x380,0)
    core.run(8)
    assert core.byte(0xf56c)==1,('The tall door floor button did not latch',hex(core.word(0xf700)),hex(core.word(0xf704)),hex(core.word(door+0x40)<<16|core.word(door+0x42)),[(hex(0xd000+i*0x4a),hex(core.word(0xd000+i*0x4a)<<16|core.word(0xd002+i*0x4a)),core.byte(0xd004+i*0x4a),core.byte(0xd02a+i*0x4a)) for i in range(32,64) if core.word(0xd000+i*0x4a)|core.word(0xd002+i*0x4a)])
    core.run(210)
    assert core.word(door+0x34)==192 and core.byte(door+0x22)==192,'The tall door did not complete all opening steps'
    blank(door)
    core.byte(0xd005,2);core.word(0xd034,0)
    player(0xea0,0x400)
    obj(gate,'BBZZ_ZoneExit',0xea0,0x400)
    core.run(4)
    assert (core.word(0xd000+23*0x4a)<<16|core.word(0xd002+23*0x4a))==address('GotThroughCard'),'The Level 5 source exit region did not start results'
    core.run(1400)
    assert core.byte(0xf600)==4,'The last Botanic Base level did not return to the title'
    return dict(levels_booted=5,level_specific_render_banks=True,pressure_switch=True,
                linked_door=True,switch_latch=True,fifty_ring_gate=True,paired_lift_route=True,pincer_capture_and_release=True,tall_door_and_button=True,final_exit=True)

if __name__=='__main__':
    try:
        result=scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')
        print('REPORT '+json.dumps(result),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
