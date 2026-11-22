"""Selected blue-monitor activation, full loss, pickup and expiry contracts."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
ROOT=Path(__file__).resolve().parents[1]

def main():
    n=Native('auto');c=n.c;rows=[]
    flag=address('v_blue_ring')&65535
    def setup(count=123,mode=1):
        for a in range(0xd940,0xf500,74):n.blank(a)
        n.actor(P,1000,400);n.actor(Q,1040,400)
        n.long(P,address('SonicPlayer'));n.long(Q,address('TailsFollower'))
        c.byte(P+44,0);c.byte(Q+44,1);c.word(0xf500,6)
        c.word(0xf700,800);c.word(0xf704,300);c.word(0xf72e,0x7000)
        c.word(0xff84,mode);c.byte(0xffe3,1);c.byte(0xfff6,0)
        c.word(0xfe20,count);c.byte(0xfe12,3);c.byte(0xfe1b,0)
        c.byte(0xfe2c,0);c.byte(flag,0);c.word(0xfe08,0)
        c.byte(0xf600,12);c.word(0xfe10,0x100)
        for i in range(32):c.byte(0xf560+i,0)
    def activate():
        n.blank(O);c.byte(O+0x20,10);n.call('Pow_Checks',a0=O)
        assert c.byte(flag)==1
    def spawn(count):
        setup(count);activate();n.blank(O);n.long(O,address('RingLoss'))
        c.word(O+16,1000);c.word(O+20,400)
        n.call('RLoss_Count',a0=O)
        assert n.readlong(O)==address('BlueRing') and c.word(O+0x38)==count
        assert c.word(0xfe20)==0 and not c.byte(flag)
        assert sum(n.readlong(a)==address('BlueRing')for a in range(0xd940,0xf500,74))==1
    for count in (1,31,32,33,50,99,100,199,200,999,1234,65535):
        spawn(count)
        c.word(0xfe20,0);c.byte(O+5,4)
        n.call('BlueRing',a0=O)
        assert c.word(0xfe20)==count and c.byte(O+5)==6 and not c.byte(O+0x28)
        n.call('BlueRing',a0=O);assert c.word(0xfe20)==count,'Double award'
        for _ in range(9):
            if n.readlong(O):n.call('BlueRing',a0=O)
        assert not n.readlong(O),'Sparkle did not end'
        rows.append(dict(rings=count,one_pickup=True,full_value_restored=True,no_double_award=True))
    spawn(123);c.word(0xfe20,7);c.byte(O+5,4);n.call('BlueRing',a0=O)
    assert c.word(0xfe20)==130;rows.append(dict(intervening_rings_preserved=True))
    spawn(150)
    for _ in range(29):n.call('BlueRing',a0=O)
    assert not c.byte(O+0x28) and c.word(O+0x34)==1
    n.call('BlueRing',a0=O);assert c.byte(O+0x28)==0x5a
    # Use the ordinary shared collision response, including partner claiming.
    for actor in(P,Q):
        spawn(150);c.word(O+0x34,1);n.call('BlueRing',a0=O)
        c.word(actor+16,c.word(O+16));c.word(actor+20,c.word(O+20));c.word(actor+0x34,0)
        n.call('BuildCollisionCandidates');n.call('ReactToItem',a0=actor)
        assert c.byte(O+5)==4 and not c.byte(O+0x28),('Pickup collision',actor)
        n.call('BlueRing',a0=O);assert c.word(0xfe20)==150
    rows.append(dict(pickup_delay_30_updates=True,both_actors_collect=True))
    spawn(17)
    for _ in range(255):n.call('BlueRing',a0=O)
    assert n.readlong(O) and c.word(O+0x36)==1
    n.call('BlueRing',a0=O);assert not n.readlong(O) and not c.word(0xfe20)
    rows.append(dict(expiry_256_updates=True))
    setup(50);activate();activate();assert c.byte(flag)==1
    n.blank(O);n.long(O,address('RingLoss'));c.word(O+16,1000);c.word(O+20,400)
    n.call('RLoss_Count',a0=O);assert c.word(O+0x38)==50 and not c.byte(flag)
    rows.append(dict(repeated_monitors_rearm_without_stacking=True))
    for choice in (0,2,3,4,5,6):
        setup(333,5 if choice==2 else 1);c.byte(0xfff6,choice);activate()
        # Receiving damage with a shield does not spend the saved-loss effect.
        c.byte(0xfe2c,1);n.call('HurtSonic',a0=P,a2=O+74)
        assert c.byte(flag)==1 and c.word(0xfe20)==333
        n.actor(P,1000,400);n.long(P,address('SonicPlayer'));c.byte(0xfe2c,0)
        n.call('HurtSonic',a0=P,a2=O+74)
        root=next(a for a in range(0xd940,0xf500,74)if n.readlong(a)==address('RingLoss'))
        n.call('RLoss_Count',a0=root)
        assert not c.byte(flag) and c.word(root+0x38)==333 and not c.word(0xfe20)
        rows.append(dict(partner_choice=choice,shield_retains_effect=True,actual_damage_stores_full_count=True))
    # Once spent, the next ordinary loss uses the unchanged small-ring burst.
    spawn(77);c.word(0xfe20,100)
    second=O+74;n.blank(second);n.long(second,address('RingLoss'))
    c.word(second+16,1000);c.word(second+20,400)
    n.call('RLoss_Count',a0=second)
    assert sum(n.readlong(a)==address('BlueRing')for a in range(0xd940,0xf500,74))==1
    assert sum(n.readlong(a)==address('RingLoss')for a in range(0xd940,0xf500,74))==32
    rows.append(dict(next_damage_uses_normal_32_ring_burst=True))
    setup(60);activate();c.word(0xfe20,0)
    n.blank(O);n.call('BlueRing_Spawn',a0=O)
    assert c.byte(flag)==1 and not n.readlong(O),'Zero rings spent effect'
    n.call('Players_LevelInit');assert not c.byte(flag),'Restart retained blue status'
    rows.append(dict(zero_count_does_not_spend_effect=True,level_initialization_resets=True))
    setup();n.blank(O);c.byte(O+0x20,8);n.call('Pow_Checks',a0=O)
    assert not c.byte(flag),'Legacy goggles subtype incorrectly armed blue-ring effect'
    rows.append(dict(goggles_subtype8_does_not_arm_blue_ring=True))
    result=dict(passed=True,cases=rows,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_groups=[1,2,3],performance_not_selected=True)
    (ROOT/'32x/generated/blue-ring-gameplay.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',len(rows),'blue-ring gameplay cases',flush=True)

if __name__=='__main__':
    try:main()
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
