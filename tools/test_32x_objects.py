"""Check common-object pixels against the supplied PNGs and real item effects."""
import json, os, struct, subprocess, sys, traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address, pixels
from build_title_art import png_pixels
from build_32x_sonic import nemesis
from import_ttz import enigma
from test_terrain import plane

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'


def scenario(region):
    emulator.test_rom=lambda:Path(os.environ.get('ENGINE_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    sheets={name:png_pixels(ROOT/f'artunc/Objects32X/{name}.png',alpha=True)[2]
            for name in ('Rings','Monitors','Spikes')}
    def crop(name,x,y,w,h):return [row[x:x+w] for row in sheets[name][y:y+h]]
    def rgb(p):
        r,g,b,a=p
        return ((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
    def long(a,value):core.word(a,value>>16);core.word(a+2,value)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    display=address('DisplaySprite');obj=0xd000+40*0x4a
    tested=0;forms=set();colors=set()
    def image(parts,flip=0):
        result={}
        for dx,dy,source,local in parts:
            w,h=len(source[0]),len(source)
            for y,row in enumerate(source):
                for x,p in enumerate(row):
                    if not p[3]:continue
                    px=dx+(w-1-x if local&1 else x)
                    py=dy+(h-1-y if local&2 else y)
                    if flip&1:px=-px-1
                    if flip&2:py=-py-1
                    result[px,py]=rgb(p)
        return result
    def setup(mapping,frame=0,flip=0,x=160,y=120):
        blank(obj);long(obj,display);long(obj+12,address(mapping))
        core.word(obj+10,0x8000);core.byte(obj+4,0x44|flip)
        core.word(obj+8,3*0x80);core.byte(obj+7,72)
        core.word(obj+16,core.word(0xf700)+x);core.word(obj+20,core.word(0xf704)+y)
        core.byte(obj+0x22,frame)
    def verify(parts,flip=0,x=160,y=120):
        nonlocal tested
        core.run(8);actual=pixels(core)
        for (dx,dy),color in image(parts,flip).items():
            if 0<=x+dx<320 and 0<=y+dy<224:
                assert actual[y+dy][x+dx]==color,(region,core.word(0xfe10),dx,dy,hex(actual[y+dy][x+dx]),hex(color))
                tested+=1;colors.add(color)
        assert core.byte(0xf62c)==0,'A replacement leaked into the native sprite table'
    def terrain_hidden(zone):
        name=('TTZ','GHZ','BBZ','SSZ1-MD Full','AA1-MD Full')[zone];stage=('ttz','ghz1','bbz1','ssz1-md','aa1-md')[zone]
        art=bytearray(65536)
        sources=((('TTZ FG.bin',0),('TTZ BG.bin',0x25e0)),
                 (('8x8 - GHZ1.bin',0),('8x8 - GHZ2.bin',0x39a0)),(('BBZ Terrain.bin',0),),
                 (('SSZ1-MD Terrain.bin',0),),(('AA1-MD Terrain.bin',0),))[zone]
        for filename,offset in sources:
            raw=nemesis((ROOT/'artnem'/filename).read_bytes());art[offset:offset+len(raw)]=raw
        blocks=(ROOT/f'map16/{name}.bin').read_bytes()
        if zone==1:blocks=enigma(blocks)
        rows=plane((ROOT/f'levels/{stage}.bin').read_bytes());chunks=(ROOT/f'map128/{name}.bin').read_bytes()
        def hidden(wx,wy):
            if not(0<=wy//128<len(rows) and 0<=wx//128<len(rows[0])):return False
            chunk=rows[wy//128][wx//128]
            word=struct.unpack_from('>H',chunks,chunk*128+((wy//16)&7)*16+((wx//16)&7)*2)[0]
            x,y=wx&15,wy&15
            if word&0x400:x=15-x
            if word&0x800:y=15-y
            tile=struct.unpack_from('>H',blocks,(word&1023)*8+(y//8*2+x//8)*2)[0]
            if not tile&0x8000:return False
            x,y=x&7,y&7
            if tile&0x800:x=7-x
            if tile&0x1000:y=7-y
            return bool(art[(tile&2047)*32+y*4+x//2]>>(0 if x&1 else 4)&15)
        return hidden
    body=crop('Monitors',0,0,32,32);broken=crop('Monitors',32,16,32,16)
    icon_positions={3:(0,96),4:(48,48),5:(0,48),6:(16,48),7:(32,48),8:(48,32),
                    9:(48,80),10:(0,80),12:(16,64),13:(16,80),14:(32,64),15:(0,64)}
    spike=crop('Spikes',0,0,8,32)
    side=[list(row) for row in zip(*spike)][::-1]
    core.run(720);__import__("test_32x_sonic").wait_mapped_title(core);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480); __import__("test_level_entry").enter_stage(core,0)
    for zone in range(5):
        if zone:
            core.word(0xfe10,zone<<8);core.word(0xfe02,1);core.run(480)
        core.word(0xff84,0);long(0xd000,display);core.byte(0xd022,0)
        core.run(6) # Let the already-running player callback finish.
        core.byte(0xf744,1)
        for slot in (16,17,19,*range(32,128)):blank(0xd000+slot*0x4a)
        core.run(8)
        reference=png_pixels(ROOT/'artunc/Objects32X/Monitor Reference.png',alpha=True)[2]
        setup('Map_Monitor',8);verify([(-16,-17,reference,0)])
        for frame in range(16):
            setup('Map_Monitor',frame)
            if frame==11:parts=[(-16,-1,broken,0)]
            else:
                screen=crop('Monitors',frame*16,32,16,16) if frame<3 else crop('Monitors',*icon_positions[frame],16,16)
                parts=[(-16,-17,body,0),(-8,-11,screen,0)]
            verify(parts)
        for frame,positions in enumerate(((-20,-4,12),(-20,-4,12),(-4,),(-28,-4,20),(-64,-40,-16,8,32,56),(-4,))):
            parts=[(x,-16,spike,0) if frame not in (1,5) else (-16,x,side,0) for x in positions]
            for flip in range(4):
                setup('Map_Spike',frame,flip);verify(parts,flip)
        strip=crop('Spikes',0,0,32,32)
        setup('Map_TTZSpikes',0);verify([(-16,-16,strip,0)])
        setup('Map_TTZSpikes',1);verify([(-16,-16,strip,2)])
        for kind,icon in ((6,(48,32)),(12,(32,64))):
            setup('Map_Monitor')
            long(obj,address('PowerUp'));long(obj+12,0)
            core.byte(obj+4,0x64);core.byte(obj+5,4)
            core.byte(obj+0x20,kind);core.word(obj+0x24,200)
            verify([(-8,-11,crop('Monitors',*icon,16,16),0)])
        for frame in range(4,8):
            setup('Map_Ring',frame)
            verify([(-4,-8,crop('Rings',64+(frame&1)*8,0,8,16),(frame-4)//2*3)])
        setup('Map_Ring');core.run(8)
        sources=[(48,16),(32,16),(16,16),(8,8),(0,8),(8,8),(16,16),(32,16)]
        variants=[image([(-w//2,-8,crop('Rings',x,0,w,16),1 if i>=5 else 0)]) for i,(x,w) in enumerate(sources)]
        for _ in range(40):
            core.run(1);actual=pixels(core)
            matches=[i for i,expected in enumerate(variants) if all(actual[120+y][160+x]==c for (x,y),c in expected.items())]
            assert matches,'Ring pixels did not match any supplied pose'
            forms.update(matches)
        assert forms==set(range(8)),forms
        # A replacement must restore both banks when it disappears.
        long(obj,0);core.run(8);baseline=pixels(core)
        setup('Map_Monitor',8);core.run(8);long(obj,0);core.run(8)
        restored=pixels(core)
        if zone==0:
            assert all(restored[y][x]==baseline[y][x] for y in range(103,135) for x in range(144,176))
        setup('Map_Monitor',8,x=0);verify([(-16,-17,body,0),(-8,-11,crop('Monitors',48,32,16,16),0)],x=0)
        # Hold BBZ's first animation poses for the static-art masking comparison.
        # Live animation/mask phase matching is checked separately by test_bbz_rendering.
        if zone==2:
            for group in range(4):core.byte(0xf7b0+group*2,0);core.byte(0xf7b1+group*2,1)
            core.run(1)
            for group in range(4):core.byte(0xf7b1+group*2,127)
        # Resolve scenery from editable native terrain, independently of the mask atlas.
        long(obj,0);core.run(8);baseline=pixels(core)
        hidden=terrain_hidden(zone);cx,cy=core.word(0xf700),core.word(0xf704)
        candidates=[]
        for sy in range(64,192,16):
            for sx in range(48,272,16):
                hits=sum(hidden(cx+sx+dx,cy+sy+dy) for dx,dy in ((0,0),(-8,-8),(8,8),(-8,8),(8,-8)))
                candidates.append((min(hits,5-hits),sx,sy))
        score,sx,sy=max(candidates);assert score>0
        setup('Map_Monitor',8,x=sx,y=sy);core.word(obj+10,0);core.run(8);actual=pixels(core)
        obscured=visible=0
        for (dx,dy),color in image([(-16,-17,body,0),(-8,-11,crop('Monitors',48,32,16,16),0)]).items():
            px,py=sx+dx,sy+dy
            if zone<2 and hidden(cx+px,cy+py):
                assert actual[py][px]==baseline[py][px],('Object terrain masking',zone,px,py)
                obscured+=1
            else:
                assert actual[py][px]==color,('Unmasked object pixels',zone,px,py)
                visible+=1
        assert visible and (zone>=2 or obscured)
        setup('Map_Monitor',8)
        core.word(0xfe08,1)
        verify([(-16,-17,body,0),(-8,-11,crop('Monitors',48,32,16,16),0)])
        core.word(0xfe08,0)
        core.save_frame(f'common-objects-{region}-{zone}.png')
        (OUT/f'common-objects-{region}-{zone}.png').write_bytes((emulator.OUT/f'common-objects-{region}-{zone}.png').read_bytes())
    # Real object callbacks still collect rings, break monitors, and hurt Sonic.
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    for slot in range(32,128):blank(0xd000+slot*0x4a)
    core.word(0xff84,0);core.byte(0xf744,1)
    blank(obj);long(obj,address('Rings'))
    core.word(obj+16,core.word(0xd010));core.word(obj+20,core.word(0xd014))
    before=core.word(0xfe20);core.run(12)
    assert core.word(0xfe20)==before+1,'Ring collection changed'
    long(0xd000,display)
    blank(obj);long(obj,address('Monitor'));core.byte(obj+0x2c,6);core.byte(obj+0x47,250)
    core.word(obj+16,core.word(0xd010)+48);core.word(obj+20,core.word(0xd014)+5)
    core.run(2);core.byte(obj+5,4);before=core.word(0xfe20);core.run(70)
    assert core.word(0xfe20)==before+10,'Rising monitor contents lost their effect'
    assert core.byte(obj+0x22)==11,'Broken monitor did not settle on its broken frame'
    long(0xd000,address('SonicPlayer'));core.word(0xd034,0)
    blank(obj);long(obj,address('Spikes'))
    core.word(obj+16,core.word(0xd010));core.word(obj+20,core.word(0xd014)+3)
    core.word(0xd014,core.word(obj+20)-72);core.byte(0xd02a,2)
    core.word(0xd018,0);core.word(0xd01a,0x200);core.word(0xd01c,0)
    core.run(24)
    assert core.byte(0xd005)==4,'Spikes stopped hurting Sonic'
    return dict(source_pixels=tested,colors=len(colors),ring_poses=len(forms),all_five_zone_palettes=True,
                native_pieces_removed=True,mirrors_and_clipping=True,restoration=True,foreground_masks=True,
                ring_collection=True,monitor_break_and_reward=True,spike_damage=True)


def main():
    if len(sys.argv)>1:
        try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
    report={}
    for region in ('auto','pal'):
        p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,p.stdout+p.stderr
        report[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
    (OUT/'test-common-objects-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
