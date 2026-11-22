"""Sonic 2 spindash/camera, character selection, and Tails integration checks."""
import json
import sys
import test_sound as em
from test_objects import long, spawn, clear_dynamic, SIZE, BASE

TAILS = BASE+16*SIZE
DLL = None


def close(core):
    core.dll.retro_unload_game()
    core.dll.retro_deinit()


def tap(core, button, frames=2, pause=24):
    core.buttons.add(button)
    core.run(frames)
    core.buttons.clear()
    core.run(pause)


def boot(mode, zone=0):
    core=em.Core(DLL)
    core.run(720)
    core.word(0xff84,mode)
    core.buttons.add(3)
    core.run(2)
    core.buttons.clear()
    core.word(0xfe10,zone)
    core.run(480)
    assert core.byte(0xf600)==12 and core.byte(BASE+5)==2
    assert core.byte(BASE+0x2c)==int(mode>=2)
    return core


def main():
    global DLL
    DLL=sys.argv[1]
    results={}
    core=em.Core(DLL)
    try:
        core.run(720)
        assert core.word(0xff84)==1, "Default should be Sonic and Tails"
        tap(core,5)  # OPTION, skipping unavailable 2P.
        tap(core,3)
        assert core.word(0xa822)==2
        tap(core,4)  # Focus PLAYER.
        assert core.word(0xa820)==1
        for mode in (2,3,0,1,2):
            tap(core,7)
            assert core.word(0xff84)==mode
        core.save_frame('test-character-select.png')
        tap(core,0)
        tap(core,3)
        core.run(480)
        assert core.word(0xff84)==2 and core.byte(BASE+0x2c)==1
        results['options_character_select_and_start']=True
    finally:
        close(core)

    for mode in (0,2):
        core=boot(mode)
        try:
            core.save_frame(f'test-character-{mode}.png')
            assert core.byte(BASE+0x1e)==(15 if mode==2 else 19)
            core.buttons.add(4)
            core.run(119)
            assert core.word(0xf73e)==0x60 and core.word(BASE+0x30)==119
            core.run(1)
            assert core.word(0xf73e)==0x62 and core.word(BASE+0x30)==120
            core.run(60)
            assert core.word(0xf73e)==0xc8
            core.buttons.clear()
            core.run(60)
            assert core.word(0xf73e)==0x60
            core.buttons.add(5)
            core.run(119)
            assert core.word(0xf73e)==0x60
            core.run(70)
            assert core.word(0xf73e)==8
            core.buttons.clear()
            core.run(60)
            assert core.word(0xf73e)==0x60 and core.word(BASE+0x30)==0
            core.buttons.add(5)
            core.run(4)
            core.buttons.add(0)  # Down+B charges; plain B still toggles debug.
            core.run(2)
            core.buttons.discard(0)
            assert core.byte(BASE+0x2d)==1 and core.word(0xfe08)==0
            x=core.word(BASE+0x10)
            for _ in range(8):
                core.buttons.add(8)
                core.run(1)
                core.buttons.discard(8)
                core.run(1)
            charge=core.word(BASE+0x2e)
            assert 0x700 <= charge <= 0x800
            core.run(8)
            assert core.word(BASE+0x2e)<charge and core.word(BASE+0x10)==x
            core.save_frame(f'test-character-{mode}-spindash.png')
            core.buttons.clear()
            core.run(1)
            assert 0x800<=core.word(BASE+0x1c)<=0xc00
            assert core.byte(BASE+0x2d)==0 and core.byte(BASE+0x2a)&4
            core.run(45)
            assert core.word(BASE+0x10)>x+100
            tap(core,0, pause=2)
            assert core.word(0xfe08)
            tap(core,0, pause=2)
            assert core.word(0xfe08)==0
            assert long(core,BASE+0x0c)==em.address('Map_Tails' if mode==2 else 'Map_Sonic')
            results[f'mode_{mode}_camera_spindash_dust_and_debug']=True
        finally:
            close(core)

    core=boot(1)
    try:
        assert long(core,TAILS)==em.address('TailsFollower')
        assert core.byte(TAILS+5)==2 and core.word(0xf500)==6
        core.buttons.add(7)
        core.run(90)
        core.buttons.clear()
        core.run(60)
        assert core.word(TAILS+0x10)>0x180
        assert abs(core.word(BASE+0x10)-core.word(TAILS+0x10))<64
        core.save_frame('test-sonic-and-tails.png')
        core.buttons2.add(6)
        core.run(20)
        core.buttons2.clear()
        assert core.word(0xf502)>500, 'Controller 2 did not take control of Tails'
        core.run(610)
        assert core.word(0xf502)==0, 'CPU did not regain control'
        core.word(TAILS+0x10,0x4000)
        core.run(650)
        assert core.word(0xf500) in (4,6)
        assert abs(core.word(BASE+0x10)-core.word(TAILS+0x10))<64, 'Tails did not respawn near Sonic'
        results['partner_follow_pad2_takeover_and_respawn']=True
    finally:
        close(core)

    for name, subtype in [('PurpleRock',0), ('BasicPlatform',0), ('TTZSpring',2), ('Springs',0), ('TTZSpikes',21)]:
        core=boot(1)
        try:
            clear_dynamic(core)
            core.word(0xf502,600)
            core.word(BASE+0x10,0x180)
            core.word(TAILS+0x10,0xcd)
            core.word(TAILS+0x14,0xe00)
            core.word(TAILS+0x18,0)
            core.word(TAILS+0x1a,0x100)
            core.word(TAILS+0x1c,0)
            core.byte(TAILS+0x2a,2)
            core.byte(TAILS+0x33,0)
            core.byte(TAILS+0x2d,0)
            obj=spawn(core,name,subtype,x=0xcd,y=0xe00 if name=='TTZSpikes' else 0xe20)
            core.word(0xfe20,17)
            core.run(12)
            assert core.byte(0xf600)==12
            if name in ('PurpleRock','BasicPlatform'):
                assert core.byte(TAILS+0x2a)&8 and core.word(TAILS+0x1a)==0
                # Both players must be able to stand on the same solid object.
                if name=='PurpleRock':
                    core.word(BASE+0x10,0xcd)
                    core.word(BASE+0x14,0xdfd)
                    core.word(BASE+0x1a,0x100)
                    core.byte(BASE+0x2a,2)
                    core.run(6)
                    assert core.byte(BASE+0x2a)&8 and core.byte(TAILS+0x2a)&8
                else:
                    x=core.word(TAILS+0x10)
                    core.word(obj+0x10,core.word(obj+0x10)+8)
                    core.run(3)
                    assert core.word(TAILS+0x10)==x+8, 'Tails did not move with the platform'
            elif name=='TTZSpikes':
                assert core.byte(TAILS+5)==4
                assert core.word(0xfe20)==17 and core.byte(BASE+5)==2, 'Partner damage affected Sonic'
            else:
                assert core.word(TAILS+0x1a)>0xe000, 'Spring did not launch Tails upward'
            results['partner_'+name]=True
        finally:
            close(core)

    for mode in (1,2):
        for zone in (0x100,0x101,0x102):
            core=boot(mode,zone)
            try:
                assert core.word(0xfe10)==zone and core.byte(BASE+4)&128
                assert core.byte(BASE+0x1e)==(15 if mode==2 else 19)
                if mode==1:
                    assert core.byte(TAILS+5)==2
                initial_x=core.word(BASE+0x10)
                core.buttons.add(7)
                core.run(45)
                core.buttons.clear()
                assert core.byte(BASE+5) in (2,4) and core.word(BASE+0x10)!=initial_x
                results[f'mode_{mode}_ghz_act_{zone&255}']=True
            finally:
                close(core)
    (em.OUT/'test-players-report.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results))


if __name__=='__main__':
    main()
