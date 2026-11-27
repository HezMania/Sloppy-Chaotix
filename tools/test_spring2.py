"""Execute real 68000 spring collision/launch routines in the full 32X core.

SPRING_TEST_ROM and ENGINE_TEST_LISTING pin an immutable candidate. This is a
functional native-call regression; the ordinary gameplay timing suites remain
separate and unchanged. Only test RAM receives the mailbox executor.
"""
import functools, hashlib, itertools, json, os, struct, subprocess, sys, traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as lookup
ROOT = Path(__file__).resolve().parents[1]
address = functools.lru_cache(None)(lookup)
P, Q, O = 0xD000, 0xD000 + 16 * 74, 0xD000 + 60 * 74

class Native:
    def __init__(self, region, executor_address=0xA300):
        self.path = Path(os.environ.get('SPRING_TEST_ROM', os.environ.get('ENGINE_TEST_ROM', str(ROOT/'sonic-engine.32x')))).resolve()
        self.image = self.path.read_bytes()
        em.test_rom = lambda: self.image
        self.c = c = em.Core(ROOT/'tools/32x/picodrive_libretro.dll', region=region)
        stem = ROOT/f'TEMPfolder/spring2-native-{os.getpid()}'
        stem.with_suffix('.asm').write_text(f''' org ${0xFFFF0000|executor_address:08X}
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
''')
        result = subprocess.run([str(ROOT/'asm68k.exe'), '/p', '/o', 'ae-', str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))], capture_output=True)
        assert not result.returncode, result.stdout + result.stderr
        c.run(720)
        if 0x880000<=address('Mars_VBlank')<0x900000:
            # The complete mapped-ROM checksum outlasts the old fixed boot
            # delay. Press Start only after the actual title is ready.
            for _ in range(1080):
                if c.byte(0xF600)==4:break
                c.run(1)
            else:raise AssertionError(('Mapped title did not become ready',c.byte(0xF600)))
            c.run(120) # Title mode is published before its fade/input loop.
        c.word(0xFF84, 1); c.buttons.add(3); c.run(2); c.buttons.clear(); c.run(480); __import__("test_level_entry").enter_stage(c,0)
        assert c.byte(0xF600) == 12 and c.byte(P+5) == 2, ('Gameplay bootstrap', c.byte(0xF600), c.byte(P+5))
        for i, value in enumerate(stem.with_suffix('.bin').read_bytes()): c.byte(executor_address+i, value)
        c.word(0xA3D0, 0); c.word(0xA3D2, 0); self.long(P, 0xFFFF0000|executor_address); c.run(2)
        c.word(0xFE08, 0); c.word(0xF700, 840); c.word(0xF704, 688)
        self.calls = 0
    def long(self, a, v):
        self.c.word(a, (v >> 16) & 65535); self.c.word(a+2, v & 65535)
    def readlong(self, a): return (self.c.word(a) << 16) | self.c.word(a+2)
    def blank(self, a):
        for i in range(74): self.c.byte(a+i, 0)
    def snapshot(self, a): return bytes(self.c.byte(a+i) for i in range(74))
    def call(self, label, a0=O, a1=P, d2=0, d3=0, a2=None):
        for off in range(0, 1024, 128): self.c.word(0xAC00+off, 0)
        self.c.word(0xF590, 0)
        regs = [0x11330000+i*0x10101 for i in range(15)]
        regs[2], regs[3], regs[8], regs[9], regs[13] = d2 & 0xFFFFFFFF, d3 & 0xFFFFFFFF, 0xFFFF0000+a0, 0xFFFF0000+a1, address(label)
        if a2 is not None: regs[10] = 0xFFFF0000+a2
        for i, value in enumerate(regs): self.long(0xA400+i*4, value)
        token = (self.c.word(0xA3D0)+1)&65535; self.c.word(0xA3D0, token)
        for _ in range(3):
            self.c.run(1)
            if self.c.word(0xA3D2) == token: break
        assert self.c.word(0xA3D2) == token, ('Native routine stalled', label)
        self.calls += 1
        self.sr = self.c.word(0xA53C)
        self.last_regs = regs
        return [self.readlong(0xA500+i*4) for i in range(15)]
    def actor(self, a, x, y, vx=0, vy=0, rolling=False, airborne=False):
        self.blank(a)
        if a == P: self.long(a, 0xFFFFA300)
        self.c.byte(a+5, 2); self.c.word(a+0x10, x); self.c.word(a+0x14, y)
        self.c.word(a+0x18, vx&65535); self.c.word(a+0x1A, vy&65535)
        self.c.byte(a+0x1E, 14 if rolling else 19); self.c.byte(a+0x1F, 7 if rolling else 9)
        self.c.byte(a+0x2A, (4 if rolling else 0) | (2 if airborne else 0))
    def spring(self, kind=0):
        self.blank(O); self.c.word(O+0x10, 1000); self.c.word(O+0x14, 800); self.c.word(O+0x36, kind); self.c.byte(O+4, 0x84); self.c.byte(O+7, 27)


def scenario(region):
    n = Native(region)
    c = n.c; counts = {}
    def signed(v): return v-65536 if v&32768 else v
    def contact(a, vx, vy, rolling=False, airborne=False, side='active'):
        h = 14 if rolling else 19
        if not vx:
            x, y = 1000, 800-8-h+1 if vy<0 else 800+8+h-5
            ivx, ivy = 0x345, 0x100 if vy<0 else -0x100
            if side == 'rear': y = 800+8+h-5 if vy<0 else 800-8-h+1; ivy = -ivy
            if side == 'side': x, y, ivx, ivy = 1026, 800, -0x100, 0
        elif not vy:
            x, y = 1000+(18 if vx>0 else -18), 800
            ivx, ivy = -0x100 if vx>0 else 0x100, 0x123 if airborne else 0
            if side == 'rear': x = 2000-x; ivx = -ivx
            if side == 'side': x, y, ivx, ivy = 1000, 800-14-h+1, 0x123, 0x100
        else:
            x = 1000+(12 if vx>0 else -12)
            # Literal Sonic 2 signed slope, with render-X mirroring as Actor sets it.
            samples = (16,)*12+(14,12,10,8,6,4,2,0,-2,-4,-4,-4,-4,-4,-4,-4) if vy<0 else (-12,)+(-16,)*11+(-14,-12,-10,-8,-6,-4,-2,0,2,4,4,4,4,4,4,4)
            index = ((x-1000+27) if vx>0 else (54-(x-1000+27)-1))//2
            center = 800-(samples[index]-samples[0])
            y = center-16-h+1 if vy<0 else center+16+h-5
            ivx, ivy = 0x123, 0x100 if vy<0 else -0x100
        n.actor(a, x, y, ivx, ivy, rolling, airborne)
        c.word(a+0x1C, 0x456); c.byte(a+0x26, 0x40)
        return ivx&65535, ivy&65535
    vectors = ((0,-3072),(0,3072),(-3072,0),(3072,0),(-2704,-2704),(2703,-2704),(-2704,2703),(2703,2703),
               (0,-2560),(0,2560),(-2560,0),(2560,0),(-810,-810),(809,-810),(-810,809),(809,809),
               (0,-3840),(0,3840),(-3840,0),(3840,0),(-2704,-2704),(2703,-2704),(-2704,2703),(2703,2703))
    def launch(a, vx, vy, rolling=False, airborne=False, fresh=True):
        if fresh: n.spring()
        oldx, oldy = contact(a,vx,vy,rolling,airborne)
        old_render, old_width = c.word(O+4), c.byte(O+7)
        out = n.call('Spring2_Actor', a1=a, d2=vx, d3=vy)
        assert (c.word(O+4),c.byte(O+7))==(old_render,old_width), ('Display fields clobbered',a,vx,vy)
        assert n.sr&1, ('Active face did not launch', a,vx,vy,rolling,airborne,c.word(a+0x10),c.word(a+0x14))
        assert out == n.last_regs, ('Actor register contract',a,vx,vy)
        assert c.word(O+0x32)==12 and c.byte(a+5)==2
        assert c.word(a+0x18)==(vx&65535 if vx else oldx)
        assert c.word(a+0x1A)==(vy&65535 if vy else oldy)
        if not vx:
            assert c.word(a+0x1C)==(oldx if vy<0 else 0x456), ('Source vertical inertia contract',a,vy)
        if vy:
            assert c.byte(a+0x2A)&2 and not c.byte(a+0x2A)&8
            assert not c.byte(O+0x2A)&(8 if a==P else 16)
        if vx and not vy:
            assert c.word(a+0x1C)==vx&65535 and c.word(a+0x42)==15
            assert bool(c.byte(a+0x2A)&1)==(vx<0)
            assert not c.byte(a+0x2A)&32
    for a,(vx,vy),rolling,airborne in itertools.product((P,Q),vectors,(False,True),(False,True)):
        launch(a,vx,vy,rolling,airborne)
    counts['all24_vectors_both_actors_rolling_ground_air'] = 192
    for a,left,xoff in itertools.product((P,Q),(False,True),(-12,-4,0,4,12)):
        n.spring();vx=-2704 if left else 2703;vy=-2704
        samples=(16,)*12+(14,12,10,8,6,4,2,0,-2,-4,-4,-4,-4,-4,-4,-4)
        index=(54-(xoff+27)-1 if left else xoff+27)//2
        center=800-(samples[index]-samples[0])
        n.actor(a,1000+xoff,center-16-19+1,0x123,0x100,airborne=True)
        before_render=c.word(O+4);before_width=c.byte(O+7)
        n.call('Spring2_Actor',a1=a,d2=vx,d3=vy)
        expected=(xoff<=4 if left else xoff>-4)
        assert bool(n.sr&1)==expected, ('Literal diagonal high-facing source slope',a,left,xoff,index,expected)
        assert c.word(O+4)==before_render and c.byte(O+7)==before_width
        if expected:assert c.word(a+0x18)==vx&65535 and c.word(a+0x1A)==vy&65535
    counts['diagonal_signed_slope_low_high_faces_mirroring_and_display_fields'] = 20
    for a,(vx,vy),side in itertools.product((P,Q),vectors[:4],('rear','side')):
        n.spring(); contact(a,vx,vy,side=side)
        n.call('Spring2_Actor',a1=a,d2=vx,d3=vy)
        assert not n.sr&1 and not c.word(O+0x32), ('Wrong-face launch',a,vx,vy,side)
    counts['cardinal_rear_side_no_launch'] = 16
    for vx,vy in vectors:
        n.spring()
        for a in (P,Q,P,Q): launch(a,vx,vy,fresh=False)
    counts['consecutive_recontacts_during_positive_visual_timer'] = 96
    for mode,kind in itertools.product((1,3),range(24)):
        n.spring(kind);c.word(0xFF84,mode)
        vx,vy=vectors[kind];contact(P,vx,vy);contact(Q,vx,vy)
        n.call('Spring2_Update')
        assert c.word(O+0x32)==12 and c.byte(O+0x22)==1
        for a in(P,Q):
            assert c.word(a+0x18)==(vx&65535 if vx else 0x345)
            assert c.word(a+0x1A)==(vy&65535 if vy else 0)
        # Move both away: animation must run down, without becoming a contact cooldown.
        for a in(P,Q):c.word(a+0x10,1200)
        for timer in range(11,-1,-1):
            n.call('Spring2_Update');assert c.word(O+0x32)==timer
            assert c.byte(O+0x22)==(0 if timer==0 else 2 if timer<=4 else 1)
    counts['both_leader_orders_simultaneous_contact_and_exact12_visual_ticks'] = 48
    for a,(vx,vy),reason in itertools.product((P,Q),vectors[:4],('dead','disabled','debug')):
        n.spring();contact(a,vx,vy)
        if reason=='dead':c.byte(a+5,4)
        elif reason=='disabled':c.byte(a+0x33,1)
        else:c.word(0xFE08,1)
        before=n.snapshot(a);n.call('Spring2_Actor',a1=a,d2=vx,d3=vy)
        assert not n.sr&1 and n.snapshot(a)==before
        c.word(0xFE08,0)
    counts['dead_controlled_debug_actor_exclusion'] = 24
    for mode in(1,3):
        n.spring();c.word(0xFF84,mode);c.byte(O+5,2);c.word(O+0x34,(-4096)&65535)
        contact(P,0,-4096);contact(Q,0,-4096)
        n.call('Spring_Up')
        assert c.word(P+0x1A)==c.word(Q+0x1A)==(-4096)&65535
        assert c.byte(O+5)==4 and c.word(O+0x34)==(-4096)&65535
        for a in(P,Q):assert c.byte(a+0x2A)&2 and not c.byte(a+0x2A)&8
    counts['standard_Spring_Up_both_players_both_orders'] = 2
    for mode,power,(subtype,left) in itertools.product((1,3),(0,2),((0,False),(0x20,False),(0x10,False),(0x10,True))):
        n.spring();n.long(O,address('Springs'));c.byte(O+0x2C,subtype|power);c.byte(O+0x2A,int(left));c.word(0xFF84,mode)
        amount=2560 if power else 4096
        vx,vy=((-amount if left else amount),0) if subtype==0x10 else (0,amount if subtype==0x20 else -amount)
        for repeat in range(4):
            for a in(P,Q):contact(a,vx,vy)
            n.call('Springs')
            assert n.readlong(O)==address('Springs') and n.readlong(O+0xC)==address('Map_Spring')
            assert c.word(O+0x34)==(-amount)&65535 and c.word(O+0x32)==12
            assert c.byte(O+7)==(8 if subtype==0x10 else 16)
            for a in(P,Q):
                assert c.word(a+0x18)==(vx&65535 if vx else 0x345), ('Standard spring X/recontact',mode,subtype,power,left,repeat,a)
                assert c.word(a+0x1A)==(vy&65535 if vy else 0), ('Standard spring Y/recontact',mode,subtype,power,left,repeat,a)
    counts['full_standard_spring_both_powers_four_directions_both_orders_positive_timer_recontacts'] = 64
    for a,character,(vx,vy) in itertools.product((P,Q),(0,1),vectors[:8]):
        n.spring();contact(a,vx,vy,rolling=True)
        c.byte(a+0x2C,character);c.byte(a+0x2D,1);n.long(a+0xC,address('Map_SonicSpin'))
        n.call('Spring2_Actor',a1=a,d2=vx,d3=vy)
        assert n.sr&1 and not c.byte(a+0x2D)
        assert n.readlong(a+0xC)==address('Map_Tails' if character else 'Map_Sonic')
        assert c.word(a+0xA)==(0x5C0 if character else 0x780)
    counts['charged_spindash_interrupt_restores_both_character_maps_all8_directions'] = 32
    c.byte(0xFE10,0);c.byte(0xFE11,0)
    for mode,weak,direction in itertools.product((1,3),(False,True),(0,2,4,6)):
        kind=direction+(13 if weak else 0)
        vx,vy=(2560 if weak else 4096,0) if direction==0 else (0,-2560 if weak else -4096) if direction==2 else (-2703 if direction==6 else 2703,-2703)
        n.spring();n.long(O,address('TTZSpring'));c.byte(O+0x2C,kind);c.word(0xFF84,mode)
        for repeat in range(4):
            for a in(P,Q):contact(a,vx,vy)
            n.call('TTZSpring')
            assert n.readlong(O)==address('TTZSpring') and n.readlong(O+0xC)==address('Map_TTZSpring')
            assert c.word(O+0x32)==12 and c.byte(O+0x2C)==kind
            for a in(P,Q):
                assert c.word(a+0x18)==(vx&65535 if vx else 0x345), ('Legacy tower X/recontact',mode,kind,repeat,a)
                assert c.word(a+0x1A)==(vy&65535 if vy else 0), ('Legacy tower Y/recontact',mode,kind,repeat,a)
    counts['legacy_Crackers_TTZ_four_directions_both_strengths_orders_recontacts'] = 64
    c.byte(0xFE10,2)
    for mode,weak in itertools.product((1,3),(False,True)):
        n.spring();n.long(O,address('BBZZ_Bumper'));c.byte(O+0x2C,int(weak));c.word(0xFF84,mode)
        for a in(P,Q):n.actor(a,1200,800)
        n.call('BBZZ_Bumper')
        power=2560 if weak else 3072
        for repeat in range(4):
            # Bumper's source collision center is eight pixels above its art origin.
            for a in(P,Q):contact(a,0,-power);c.word(a+0x14,c.word(a+0x14)-8)
            n.call('BBZZ_Bumper')
            assert c.word(O+0x14)==800 and c.word(O+0x32)==12 and c.word(O+0x36)>0
            for a in(P,Q):assert c.word(a+0x1A)==(-power)&65535, ('Botanic bumper visual cooldown blocked contact',mode,weak,repeat,a)
    counts['BBZ_bumper_visual_animation_recontacts_both_powers_orders'] = 16
    for zone,prefix in ((3,'SSZ'),(4,'AA'),(5,'MM'),(6,'CTTZ'),(7,'Island')):
        c.byte(0xFE10,zone);c.byte(0xFE11,0)
        for mode,kind in itertools.product((1,3),range(24)):
            n.spring(kind);n.long(O,address(prefix+'Spring'));c.byte(O+0x2C,kind)
            c.word(0xFF84,mode);vx,vy=vectors[kind]
            for a in(P,Q):contact(a,vx,vy)
            n.call(prefix+'Spring')
            assert n.readlong(O)==address(prefix+'Spring'), ('Spring wrapper unloaded',prefix,kind)
            assert n.readlong(O+0xC)==address('Map_'+prefix+'Spring')
            assert c.word(O+0x36)==kind and c.byte(O+0x2C)==kind
            assert c.word(O+0x32)==12
            for a in(P,Q):
                assert c.word(a+0x18)==(vx&65535 if vx else 0x345), ('Wrapper X launch overwritten',prefix,kind,a)
                assert c.word(a+0x1A)==(vy&65535 if vy else 0), ('Wrapper Y launch overwritten',prefix,kind,a)
                if vy: assert c.byte(a+0x2A)&2 and not c.byte(a+0x2A)&8, ('Post-launch solidity overwrite',prefix,kind,a)
            # Recontact while visual timer positive, preserving mapping and type.
            for a in(P,Q):contact(a,vx,vy)
            n.call(prefix+'Spring')
            assert c.word(O+0x32)==12 and c.word(O+0x36)==kind
            assert n.readlong(O+0xC)==address('Map_'+prefix+'Spring')
            for a in(P,Q):assert c.word(a+0x1A)==(vy&65535 if vy else 0)
    counts['five_original_32X_wrappers_all24_types_both_orders_mapping_type_retrigger_solidity'] = 240
    for mode,a,rolling,kind in itertools.product((1,3),(P,Q),(False,True),range(24)):
        c.word(0xFF84,mode);n.spring(kind);n.actor(a,1000,664,0x345,0,rolling)
        standing=8 if a==P else 16;c.byte(O+0x2A,standing);c.byte(a+0x2A,(4 if rolling else 0)|8)
        c.byte(a+0x41,61);n.blank(O+74);c.byte(O+74+0x2A,standing)
        actor_before=n.snapshot(a);new_owner_before=n.snapshot(O+74)
        vx,vy=vectors[kind];n.call('Spring2_Actor',a1=a,d2=vx,d3=vy)
        assert not n.sr&1 and not c.byte(O+0x2A)&standing
        assert n.snapshot(a)==actor_before and n.snapshot(O+74)==new_owner_before, ('Stale spring reclaimed actor from new platform',mode,a,rolling,kind)
    counts['stale_spring_ride_bit_clears_without_touching_actual_actor_platform_owner'] = 192
    assert n.path.read_bytes()==n.image
    report = dict(status='PASS',region=region,rom_path=str(n.path),rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_native_calls=n.calls,checks=counts,
                  no_timing_thresholds_changed=True,isolated_mailbox_harness=True)
    (ROOT/f'32x/generated/test-spring2-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)


def equivalence(region):
    """Compare the optimized entry with its actual complete native fallback.

    Full object records and all public return registers are compared. A5 is the
    test's target pointer and therefore differs by definition; only carry is an
    API result in CCR. No gameplay fields are normalized.
    """
    n=Native(region);c=n.c;vectors=tuple(zip(
        (0,0,-3072,3072,-2704,2703,-2704,2703,0,0,-2560,2560,-810,809,-810,809,0,0,-3840,3840,-2704,2703,-2704,2703),
        (-3072,3072,0,0,-2704,-2704,2703,2703,-2560,2560,0,0,-810,-810,809,809,-3840,3840,0,0,-2704,-2704,2703,2703)))
    cases=launched=moved_off=0;prior=O+74
    def load(a,data):
        for i,v in enumerate(data):c.byte(a+i,v)
    for a,rolling,flags,kind,owner in itertools.product((P,Q),(False,True),(0,8,16,32,64,0x78),range(24),(60,61)):
        height=14 if rolling else 19;bound=height+48
        coords=((-41,0),(-40,0),(40,0),(41,0),(0,-bound-1),(0,-bound),(0,bound),(0,bound+1),
                (0,-height-7),(18,0),(-18,0),(0,height+3),
                (0,-2048),(0,2048),(0,-4096),(0,4096),
                (0,2048-height-7),(0,4096-height-7),(0,-2048-height-7),(0,-4096-height-7),
                (65536,0),(-65536,0),(0,65536-height-7),(0,-65536-height-7))
        for dx,dy in coords:
            n.spring(kind);n.actor(a,1000+dx,800+dy,0x345,-0x100 if dy>0 else 0x100,rolling)
            c.byte(O+0x2A,flags);c.word(O+0x32,7)
            standing=8 if a==P else 16;push=32 if a==P else 64
            c.byte(a+0x2A,(4 if rolling else 0)|(8 if flags&standing else 0)|(32 if flags&push else 0))
            c.byte(a+0x41,owner);c.word(a+0x1C,0x234)
            n.blank(prior);c.byte(prior+0x2A,0x78)
            records={ptr:n.snapshot(ptr)for ptr in(P,Q,O,prior)}
            vx,vy=vectors[kind];results=[]
            for label in('Spring2_Actor','Spring2_ActorFull'):
                for ptr,data in records.items():load(ptr,data)
                out=n.call(label,a1=a,d2=vx,d3=vy)
                assert out==n.last_regs, ('Fast/full all15 register preservation',label,a,kind,dx,dy)
                results.append(({ptr:n.snapshot(ptr)for ptr in records},out[:13]+out[14:],bool(n.sr&1)))
            if flags==0 and height+48<abs(dy)<32768:
                assert results[0][0]==records and not results[0][2], ('Tall stage phantom spring contact',a,kind,dx,dy)
            assert results[0]==results[1],('Fast/full native spring mismatch',region,a,rolling,hex(flags),kind,dx,dy,[(hex(ptr),[(i,x,y)for i,(x,y)in enumerate(zip(results[0][0][ptr],results[1][0][ptr]))if x!=y])for ptr in records],results[0][2],results[1][2])
            cases+=1;launched+=results[0][2]
            moved_off+=bool(flags&standing and not results[0][0][a][0x2A]&8)
    report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_native_calls=n.calls,
                exact_fast_full_state_vectors=cases,full74byte_records_per_vector=4,all24_launch_vectors=True,
                both_actors_rolling_boundary_active_contact_and_standing_pushing=True,tall_stage_2048_4096_and_16bit_wrap_checked=True,valid_and_mismatched_previous_ride_owner_indices=[60,61],launch_outcomes=launched,
                standing_release_outcomes=moved_off,normalized_gameplay_fields=[],normalized_registers=['A5 test target pointer'],ccr_api_compared='carry')
    (ROOT/f'32x/generated/test-spring2-fast-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)

if __name__ == '__main__':
    try:
        (equivalence if len(sys.argv)>2 and sys.argv[2]=='equivalence' else scenario)(sys.argv[1] if len(sys.argv)>1 else 'auto'); os._exit(0)
    except BaseException: traceback.print_exc(); sys.stderr.flush(); os._exit(1)

