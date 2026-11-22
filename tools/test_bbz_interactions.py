"""Bumper strengths, remote pressure control, and the ceiling enemy's full cycle."""
import json,os,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    def obj(a,label,x,y,subtype=0):
        blank(a);long(a,address(label));core.word(a+16,x);core.word(a+20,y);core.byte(a+0x2c,subtype)
    def level(act):
        core.word(0xfe10,0x200+act);core.word(0xfe02,1);core.run(480)
        core.byte(0xf744,1)
        for slot in range(32,128):blank(0xd000+slot*0x4a)
        for slot,height in ((0,19),(16,15)):
            a=0xd000+slot*0x4a;long(a,address('TTZ_Return'))
            core.byte(a+5,2);core.byte(a+0x1e,height);core.byte(a+0x1f,9)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    target=0xd000+60*0x4a;tails=0xd000+16*0x4a
    level(3)
    x,y=0x82e,0xce0;core.word(0xf700,x-160);core.word(0xf704,y-120)
    # Keep this isolated spring fixture free of newly activated source objects.
    core.word(address("v_opl_screen")&65535,(x-160)&0xff80)
    core.word(address("v_bbz_opl_y")&65535,(y-120)&0xff80)
    for subtype,power in ((0,0xf400),(1,0xf600)):
        obj(target,'BBZZ_Bumper',x,y,subtype)
        for p,height in ((0xd000,19),(tails,15)):
            core.word(p+16,x);core.word(p+20,y-8-8-height+1)
            core.word(p+0x18,0);core.word(p+0x1a,0x100);core.byte(p+0x2a,2)
        for _ in range(8):
            core.run(1)
            if core.word(target+0x36):break
        assert core.word(0xd01a)==power and core.word(tails+0x1a)==power,('Bumper launch',subtype,hex(core.word(0xd01a)),hex(core.word(tails+0x1a)))
        assert core.word(target+0x36)>0,(subtype,hex(core.word(target)<<16|core.word(target+2)),core.byte(target+5),core.byte(target+0x22),core.word(target+0x34),core.word(target+20))
        core.run(20);assert core.word(target+0x36)==0
        blank(target);core.run(2) # let any in-flight prior fixture finish before reusing its slot
    level(2);core.word(0xf700,0xf00);core.word(0xf704,0x7a0)
    core.word(tails+16,0xe00);core.word(tails+20,0x700)
    core.word(0xd010,0xf76);core.word(0xd014,0x800)
    obj(target,'BBZZ_RemoteDoor',0xf20,0x840)
    core.run(4);assert not core.byte(0xf57f),'Wrong side activated the wall lever'
    core.word(0xd010,0xf8a);core.word(0xd014,0x800)
    core.run(12);assert core.byte(0xf57f)==1 and core.byte(target+0x22)==9,'Remote door did not open'
    level(2);x,y=0x8b2,0x8e9
    core.word(0xf700,x-160);core.word(0xf704,y-128)
    core.word(0xd010,x);core.word(0xd014,y+100)
    core.word(tails+16,x);core.word(tails+20,y+100)
    obj(target,'BBZZ_Spider',x,y)
    seen=set();completed=False;previous=None
    for tick in range(900):
        core.run(1);phase=core.byte(target+0x34);seen.add(phase)
        if phase==2:
            position=(core.word(target+16),core.word(target+20))
            if previous:
                assert max(abs(a-b) for a,b in zip(position,previous))<20,('Discontinuous rope orbit',previous,position)
            previous=position
        else:previous=None
        if {1,2,3}<=seen and phase==0:completed=True;break
    assert completed,('Incomplete ceiling enemy cycle',seen,core.byte(target+0x34),core.word(target+20))
    return dict(two_bumper_strengths_both_players=True,remote_door=True,directional_lever=True,ceiling_enemy_full_cycle=True,smooth_rope_orbit=True)

if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
