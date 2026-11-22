"""Boot/playback checks for the hybrid 32X target using PicoDrive.

Each core runs in a child process: this Windows PicoDrive JIT build does not
reliably unload through ctypes. The shipping ROM is never instrumented.
"""
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import traceback
import test_sound as emulator
from build_title_art import png_pixels

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'
CORE=ROOT/'tools/32x/picodrive_libretro.dll'


def hud_matches(core,sheet,source_x,source_y,screen_y,width=40):
    raw,screen_width,height,pitch,fmt=core.frame
    assert (screen_width,height,fmt)==(320,224,2)
    for y in range(16):
        for x in range(width):
            red,green,blue,alpha=sheet[source_y+y][source_x+x]
            if not alpha:
                continue
            pixel=struct.unpack_from('<H',raw,(screen_y+y)*pitch+(16+x)*2)[0]
            actual=((pixel>>11)*255//31,((pixel>>5)&63)*255//63,(pixel&31)*255//31)
            if max(abs(a-b) for a,b in zip(actual,(red,green,blue)))>8:
                return False
    return True


def scenario(name):
    shield_enabled=name.endswith('-shield')
    if shield_enabled:name=name[:-7]
    def equip_shield(core):
        if not shield_enabled:return
        import re
        listing=(ROOT/'sonic32x.lst').read_text()
        pointer=int(re.search(r'^([0-9A-F]{8})[^\n]*\bShieldItem:',listing,re.M)[1],16)
        slot=0xd000+6*0x4a
        for offset in range(0x4a):core.byte(slot+offset,0)
        core.word(slot,pointer>>16);core.word(slot+2,pointer)
        core.byte(0xfe2c,1)
    hybrid=name!='md'
    emulator.test_rom=lambda:(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()
    core=emulator.Core(CORE,region='pal' if name=='pal' else 'auto')
    core.run(720)
    assert core.byte(0xf600)==4, 'Title did not boot'
    assert core.word(0xff84)==1, 'Sonic and Tails should be the default'
    if hybrid:
        assert core.word(0xf580)==0x3210 and core.word(0xf582)==0x51a7, 'Both SH2s must initialize'
        assert core.word(0xf586)==0, '32X layer should be blank on the title'
    core.buttons.add(3)
    core.run(2)
    core.buttons.clear()
    core.run(480)
    assert core.byte(0xf600)==12 and core.word(0xfe10)==0
    assert (core.word(0xd010),core.word(0xd014))==(0xcd,0xe4c)
    assert core.byte(0xd000+16*0x4a+5)==2, 'Partner did not load'
    equip_shield(core)
    if hybrid:
        assert core.word(0xf586)&1, 'Techno Tower background is not enabled'
        _,_,hud=png_pixels(ROOT/'artunc/HUD 32X.png',alpha=True)
        assert hud_matches(core,hud,8,8,8), 'Edited score label did not render'
        assert hud_matches(core,hud,8,104,200,width=56), 'Complete Sonic life icon/name did not render'
    frame=f'test-{name}-ttz.png'
    core.save_frame(frame)
    (OUT/frame).write_bytes((emulator.OUT/frame).read_bytes())
    samples=struct.unpack('<'+'h'*(len(core.audio)//2),core.audio)
    assert max(samples)>100 and min(samples)<-100, 'Music/audio did not play'
    report=dict(title=True,techno_tower=True,sonic_and_tails=True,audio=True)
    before=core.word(0xf584)
    start=core.word(0xfe04)
    core.buttons.add(7)
    core.run(120)
    core.buttons.clear()
    report['techno_tower_updates']=(core.word(0xfe04)-start)&65535
    assert core.word(0xd010)>0x180, 'Player did not move'
    if not hybrid:return report
    # retro_run can stop inside the last game update. Allow that one boundary
    # while requiring the simulation to keep pace through sustained scrolling.
    assert report['techno_tower_updates']>=119, report
    core.run(30)
    assert core.word(0xf584)!=before and core.word(0xf586)&1, 'SH2 renderer stopped acknowledging updates'
    core.save_frame(f'test-{name}-parallax.png')
    report['movement_and_live_renderer']=True
    # Reload for a controlled spindash on the starting floor.
    core.word(0xfe02,1)
    core.run(480)
    core.buttons.add(5)
    core.run(5)
    core.buttons.add(8)
    core.run(3)
    core.buttons.discard(8)
    assert core.byte(0xd02d)==1
    core.buttons.clear()
    core.run(3)
    assert core.word(0xd01c)>=0x700, 'Spindash did not launch'
    report['spindash']=True
    for act in (0,1,2):
        core.word(0xfe10,0x100+act)
        core.word(0xfe02,1)
        core.run(480)
        assert core.byte(0xf600)==12 and core.word(0xfe10)==0x100+act
        assert not core.word(0xf586)&1, '32X backdrop leaked into Green Hill'
        assert core.byte(0xd005)==2
        equip_shield(core)
        if act==0:
            start=core.word(0xfe04)
            sonic, tails = 0xd000, 0xd000+16*0x4a
            last_ack=core.word(0xf584)
            held=dual_slope_frames=longest_hold=0
            core.buttons.add(7)
            for frame in range(420):
                core.run(1)
                ack=core.word(0xf584)
                held=held+1 if ack==last_ack else 0
                last_ack=ack
                if all(core.byte(player+0x26) and core.byte(player+0x20)==0 and
                       not core.byte(player+0x2a)&2 for player in (sonic,tails)):
                    dual_slope_frames+=1
                    longest_hold=max(longest_hold,held)
                if frame==119:
                    report['green_hill_updates']=(core.word(0xfe04)-start)&65535
            core.buttons.clear()
            assert report['green_hill_updates']>=119, report
            assert (core.word(0xfe04)-start)&65535>=419, 'Physics lost updates during the slope run'
            assert dual_slope_frames>=30, 'The run did not exercise simultaneous slope rotation'
            assert longest_hold<=1, ('The 32X held a slope frame twice',longest_hold)
            report['dual_slope_frames']=dual_slope_frames
            report['longest_slope_hold']=longest_hold
    report['green_hill_all_acts_and_layer_disable']=True
    for level,warning_x in ((0,120),(0x100,64)):
        core.word(0xfe10,level)
        core.word(0xff84,2)
        core.word(0xfe02,1)
        core.run(480)
        assert hud_matches(core,hud,64,104,200,width=56), 'Complete Tails life icon/name did not render'
        core.word(0xfe20,0)
        core.byte(0xfe23,9)
        flashing=False
        for _ in range(20):
            core.run(1)
            if hud_matches(core,hud,warning_x,24,24) and hud_matches(core,hud,warning_x,40,40):
                flashing=True
                break
        assert flashing, ('Pink time/ring warning did not render',level)
    report['edited_hud']=True
    core.dll.retro_reset()
    core.run(720)
    assert core.byte(0xf600)==4 and core.word(0xf586)==0
    report['reset_to_title']=True
    if name=='pal':
        assert core.byte(0xfff8)&0x40, 'PAL region was not selected'
        report['pal']=True
    return report


def main():
    if len(sys.argv)>1:
        try:
            report=scenario(sys.argv[1])
            print('REPORT '+json.dumps(report),flush=True)
            os._exit(0)
        except BaseException:
            traceback.print_exc()
            sys.stderr.flush()
            os._exit(1)
    rom=(ROOT/'sonic-engine.32x').read_bytes()
    assert len(rom)==0x400000 and rom[0x100:0x110]==b'SEGA 32X        '
    assert struct.unpack_from('>I',rom,4)[0]==0x3f0
    assert rom[0x3f0:0x800]==(ROOT/'32x/mars_init.bin').read_bytes()
    source,destination,size,master,slave,mvbr,svbr=struct.unpack_from('>7I',rom,0x3d4)
    assert (source,destination,master,slave,mvbr,svbr)==(0xa0000,0,0x6000400,0x6000500,0x6000000,0x6000200)
    assert rom[source:source+size]==(OUT/'sh2.bin').read_bytes()
    assert rom[0x80000:0xa0000]==(ROOT/'s1built.bin').read_bytes()[0x80000:0xa0000], 'Sound banks changed'
    results={}
    for name in ('md','ntsc','pal','ntsc-shield','pal-shield'):
        process=subprocess.run([sys.executable,__file__,name],cwd=ROOT,capture_output=True,text=True)
        assert process.returncode==0,process.stdout+process.stderr
        line=next(line for line in process.stdout.splitlines() if line.startswith('REPORT '))
        results[name]=json.loads(line[7:])
        print(name+': '+json.dumps(results[name]),flush=True)
    assert results['ntsc']['techno_tower_updates']>=results['md']['techno_tower_updates']
    _,_,md=png_pixels(OUT/'test-md-ttz.png')
    _,_,mars=png_pixels(OUT/'test-ntsc-ttz.png')
    # Sample the open sky at the starting position, beyond the foreground wall.
    area=[(x,y) for y in range(24,80) for x in range(232,320)]
    changed=sum(md[y][x]!=mars[y][x] for x,y in area)
    assert changed>len(area)//2, 'Enhanced background did not change the sky'
    results['enhanced_sky_pixels']=changed
    results['native_sky_colors']=len({md[y][x] for x,y in area})
    results['hybrid_sky_colors']=len({mars[y][x] for x,y in area})
    assert results['hybrid_sky_colors']>results['native_sky_colors']
    (OUT/'test-32x-report.json').write_text(json.dumps(results,indent=2)+'\n')
    print('Hybrid background visible; native game, sound, transitions and reset verified')


if __name__=='__main__':main()
