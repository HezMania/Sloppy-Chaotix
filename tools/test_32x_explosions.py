"""Verify all supplied explosion pixels, monitor overlap and real effect lifetime."""
import json,os,subprocess,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address,pixels
from build_title_art import png_pixels

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    def rgb(p):
        r,g,b,a=p
        return ((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
    sheet=png_pixels(ROOT/'artunc/Objects32X/Explosions.png',alpha=True)[2]
    frames=[]
    for left,width in ((0,16),(16,24),(40,32),(88,32),(120,48),(168,48),(216,48),(264,48)):
        points={(x,y):rgb(row[left+x]) for y,row in enumerate(sheet) for x in range(width) if row[left+x][3]}
        x0=min(x for x,y in points)&~1;x1=(max(x for x,y in points)+2)&~1
        y0=min(y for x,y in points);y1=max(y for x,y in points)+1
        frames.append({(x-x0-(x1-x0)//2,y-y0-(y1-y0)//2):v for (x,y),v in points.items()})
    display=address('DisplaySprite');monitor=0xd000+40*0x4a;effect=monitor+0x4a
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    checked=0
    for zone in range(5):
        if zone:core.word(0xfe10,zone<<8);core.word(0xfe02,1);core.run(480)
        core.word(0xff84,0);long(0xd000,display);core.byte(0xd022,0);core.run(8)
        core.byte(0xf744,1)
        for slot in (6,16,17,19,*range(32,128)):blank(0xd000+slot*0x4a)
        def pose(slot,mapping,frame,priority):
            blank(slot);long(slot,display);long(slot+12,address(mapping))
            core.byte(slot+4,0x44);core.byte(slot+7,24);core.byte(slot+0x22,frame)
            core.word(slot+8,priority*0x80);core.word(slot+10,0x8000)
            core.word(slot+16,core.word(0xf700)+160);core.word(slot+20,core.word(0xf704)+120)
        pose(monitor,'Map_Monitor',8,3);core.run(8);baseline=pixels(core)
        for mapping in ('Map_ExplodeItem','Map_ExplodeBomb'):
            for frame,expected in enumerate(frames):
                pose(effect,mapping,frame,1);core.run(8);actual=pixels(core)
                for (x,y),color in expected.items():
                    assert actual[120+y][160+x]==color,('Explosion foreground pixel',zone,mapping,frame,x,y)
                    checked+=1
                for y in range(-24,24):
                    for x in range(-24,24):
                        if (x,y) not in expected:
                            assert actual[120+y][160+x]==baseline[120+y][160+x],('Explosion transparency',frame,x,y)
        long(effect,0);core.run(8);restored=pixels(core)
        assert all(restored[120+y][160+x]==baseline[120+y][160+x] for y in range(-24,24) for x in range(-24,24))
        for handler,routine in (('ExplosionItem',2),('ExplosionBomb',0)):
            blank(effect);long(effect,address(handler));core.byte(effect+5,routine)
            core.word(effect+16,core.word(0xf700)+160);core.word(effect+20,core.word(0xf704)+120)
            seen=set();alive=0
            for tick in range(48):
                core.run(1)
                if core.word(effect) or core.word(effect+2):
                    seen.add(core.byte(effect+0x22));alive+=1
                    assert core.byte(effect+4)&0x40
            assert seen==set(range(8)),(handler,seen)
            assert 38<=alive<=40,(handler,alive)
            assert not core.word(effect) and not core.word(effect+2)
        core.save_frame(f'explosion-foreground-{region}-{zone}.png')
    return dict(source_pixels=checked,frames=8,all_five_zones=True,monitor_foreground=True,
                transparency_and_restoration=True,item_and_bomb_animation=True,original_effect_duration=True)

def main():
    if len(sys.argv)>1:
        try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
    report={}
    for region in ('auto','pal'):
        p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,p.stdout+p.stderr
        report[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
    (OUT/'test-explosions-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
