"""Tails-led mode: selection, real follower behavior, artwork and interactions."""
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address, pixels, verify_tails_pixels
from test_32x import hud_matches
from test_ring_loss import RenderState
from build_title_art import png_pixels
from png_indexed import read
from build_32x_sonic import REMOVED

ROOT=Path(__file__).resolve().parents[1]
P1=0xd000;P2=P1+16*0x4a;TAIL=P1+17*0x4a


def scenario(region,hybrid=True):
    em.test_rom=lambda:(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()
    symbol=address if hybrid else em.address
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def long(a,v=None):
        if v is None:return c.word(a)<<16|c.word(a+2)
        c.word(a,v>>16);c.word(a+2,v)
    def blank(a):
        for n in range(0x4a):c.byte(a+n,0)
    def tap(button):
        c.buttons.add(button);c.run(2);c.buttons.clear();c.run(24)
    def reload(level=0):
        c.buttons.clear();c.buttons2.clear();c.word(0xff84,3);c.word(0xfe10,level);c.word(0xfe02,1);c.run(480)
    def identity():
        assert c.byte(P1+0x2c)==1 and c.byte(P2+0x2c)==0,'Wrong leader/follower species'
        assert long(P1+12)==symbol('Map_Tails') and long(P2+12)==symbol('Map_Sonic')
        assert long(TAIL)==symbol('TailsTail')
    def hook(label,actor=P1,source=P2):
        old=long(actor)
        data=struct.pack('>HIHHHIH',0x20bc,old,0x45f8,source,0x4eb9,symbol(label),0x4e75)
        for i,v in enumerate(data):c.byte(0xf5c0+i,v)
        long(actor,0xfff5c0);c.run(4)
    c.run(720);assert c.word(0xff84)==1
    tap(5);tap(3);assert c.word(0xa822)==2
    tap(4)
    for expected in (2,3,0,1,2,3):tap(7);assert c.word(0xff84)==expected
    for expected in (2,1,0,3):tap(6);assert c.word(0xff84)==expected
    c.save_frame(f'tails-sonic-menu-{region}.png')
    tap(0);tap(3);c.run(480);identity()
    assert c.byte(P1+0x1e)==15 and c.byte(P2+0x1e)==19
    c.run(8);assert (c.word(TAIL+16),c.word(TAIL+20))==(c.word(P1+16),c.word(P1+20))
    if hybrid:
        sheet=png_pixels(ROOT/'artunc/HUD 32X.png',alpha=True)[2]
        assert hud_matches(c,sheet,64,104,200,width=56),'Tails lives name/icon missing'
        assert c.word(0xf586)&6==6
    c.buttons.add(7);c.run(90);c.buttons.clear();c.run(60)
    assert c.word(P2+16)>0x180 and abs(c.word(P1+16)-c.word(P2+16))<64
    c.save_frame(f'tails-sonic-gameplay-{region}.png')
    c.buttons2.add(6);c.run(20);c.buttons2.clear();assert c.word(0xf502)>500
    c.run(610);assert not c.word(0xf502)
    c.word(P2+16,0x4000);c.run(650)
    assert abs(c.word(P1+16)-c.word(P2+16))<64,'Sonic did not return to Tails'
    identity()
    # Debug remains attached to the controlled Tails and restores his mapping.
    tap(0);assert c.word(0xfe08)
    tap(0);assert not c.word(0xfe08) and long(P1+12)==symbol('Map_Tails')
    # Partner damage must not spend the leader's rings/lives.
    reload();c.word(0xfe20,17);c.word(P2+0x34,0)
    hook('HurtSonic',P2,P1)
    assert c.byte(P2+5)==4 and c.word(0xfe20)==17 and c.byte(P1+5)==2
    reload();c.word(0xfe20,99);c.byte(0xfe2c,0);c.word(P1+0x34,0)
    c.word(P2+0x34,120) # Keep the follower from collecting the burst during this assertion.
    hook('HurtSonic')
    c.run(8);assert not c.word(0xfe20) and c.byte(P1+5)==4,(c.word(0xfe20),c.byte(P1+5),c.word(P1+0x34))
    # Solids and both spring implementations must also act on Sonic's slot.
    interactions=[]
    for label,subtype in (('PurpleRock',0),('BasicPlatform',0),('TTZSpring',2),('Springs',0),('TTZSpikes',21)):
        reload()
        for a in range(0xd940,0xf500,0x4a):blank(a)
        c.word(0xf502,600);c.word(P1+16,0x180);c.word(P2+16,0xcd);c.word(P2+20,0xe00)
        c.word(P2+0x18,0);c.word(P2+0x1a,0x100);c.word(P2+0x1c,0)
        c.byte(P2+0x2a,2);c.byte(P2+0x33,0);c.byte(P2+0x2d,0)
        obj=0xd940;long(obj,symbol(label));c.byte(obj+0x2c,subtype)
        c.word(obj+16,0xcd);c.word(obj+20,0xe00 if label=='TTZSpikes' else 0xe20)
        c.word(0xfe20,17);c.run(12)
        if label in ('PurpleRock','BasicPlatform'):
            assert c.byte(P2+0x2a)&8 and c.word(P2+0x1a)==0,label
        elif label=='TTZSpikes':
            assert c.byte(P2+5)==4 and c.word(0xfe20)==17,label
        else:assert c.word(P2+0x1a)>0xe000,label
        interactions.append(label)
    # All selectable stages preserve the roles across restart/entry.
    for level in (0,0x100,0x101,0x102,*range(0x200,0x205)):
        reload(level);identity()
    # Combine and Swap monitors operate on the active partner in either order.
    reload(0x200);c.word(P2+16,c.word(P1+16)+180)
    hook('BBZ_RecallTails');assert abs(c.word(P1+16)-c.word(P2+16))<40
    old=(c.word(P1+16),c.word(P2+16));hook('BBZ_SwapPositions')
    assert abs(c.word(P1+16)-old[1])<20 and abs(c.word(P2+16)-old[0])<20
    reload(0x200);c.word(0xf560,120);c.run(4)
    assert c.byte(P1+0x1e)==30 and c.byte(P2+0x1e)==19,'Grow affected the wrong character'
    if hybrid:
        state=RenderState(c);state.sample();raw=state.buffer.raw;offset=12
        label=int(re.search(r'^([0-9A-F]+)[^\n]*\bActorGrowth:',(ROOT/'32x/generated/sh2.lst').read_text(),re.M)[1],16)&0x3ffff
        while offset+5<state.size:
            kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
            if kind==36:
                b=raw[offset+label:offset+label+4]
                assert int.from_bytes(bytes((b[1],b[0],b[3],b[2])),'big')==16,'Renderer grew Sonic instead of Tails'
                break
            offset+=length
    c.word(0xf560,0);c.run(4);assert c.byte(P1+0x1e)==15
    shield=P1+6*0x4a;blank(shield);long(shield,symbol('ShieldItem'));c.byte(0xfe2c,1);c.run(6)
    assert (c.word(shield+16),c.word(shield+20))==(c.word(P1+16),c.word(P1+20))
    hook('BBZ_ChangeCharacter');c.run(4)
    assert c.word(0xff84)==1 and c.byte(P1+0x2c)==0 and c.byte(P2+0x2c)==1
    reload(0x100);card=P1+60*0x4a
    for a in range(card,card+7*0x4a,0x4a):blank(a)
    long(card,symbol('GotThroughCard'));c.run(12)
    assert c.byte(card+0x22)==9,'Results card did not credit Tails'
    checked=0
    if hybrid:
        reload(0x100);c.byte(0xf744,1)
        for a in range(0xd940,0xf500,0x4a):blank(a)
        display=symbol('DisplaySprite')
        verify_tails_pixels(c,display,body_slot=0)
        c.byte(P1+0x22,0);c.byte(TAIL+0x22,0)
        c.byte(P2+0x22,8);c.byte(P2+0x20,0);c.byte(P2+0x26,0);c.byte(P2+0x2a,0);c.byte(P2+4,4)
        c.word(P2+10,0x8780);c.word(P2+16,c.word(0xf700)+224);c.word(P2+20,c.word(0xf704)+120)
        c.run(8);actual=pixels(c)
        w,h,sheet,colors=read(ROOT/'artunc/Players/Sonic32X.png')
        cell=[i for i in range(94) if i not in REMOVED].index(8)
        frame=b''.join(sheet[(cell//16*64+y)*w+cell%16*64:(cell//16*64+y)*w+cell%16*64+64] for y in range(64))
        anchor=max(32,max(i//64 for i,v in enumerate(frame) if v)-19)
        for i,v in enumerate(frame):
            if v:
                r,g,b=colors[v];color=(r*31//255)<<11|((g*31//255)*2+1)<<5|b*31//255
                assert actual[120+i//64-anchor][224+i%64-32]==color,'Sonic follower pixel/position mismatch'
                checked+=1
    report=dict(region=region,hybrid=hybrid,menu_four_modes=True,leader_tails=True,follower_sonic=True,
                follow_and_pad2=True,respawn=True,debug=True,damage_ownership=True,interactions=interactions,
                nine_stage_entries=True,combine_and_swap=True,grow_and_shield_leader=True,
                character_monitor=True,tails_results_card=True,sonic_pixels=checked,tails_pixels=hybrid)
    (ROOT/f'32x/generated/test-tails-sonic-{region}-{"32x" if hybrid else "md"}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto','md' not in sys.argv)),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
