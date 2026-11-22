"""BBZ landing, complete breakup, cleanup, and ring-loss/debris load."""
import json, os, sys, traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
from test_ring_loss import RenderState

ROOT = Path(__file__).resolve().parents[1]


def scenario(region):
    emulator.test_rom = lambda: (ROOT/'sonic-engine.32x').read_bytes()
    c = emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll', region=region)
    def long(a, v=None):
        if v is None: return c.word(a)<<16 | c.word(a+2)
        c.word(a, v>>16); c.word(a+2, v)
    def blank(a):
        for n in range(0x4a): c.byte(a+n, 0)
    c.run(720); c.buttons.add(3); c.run(2); c.buttons.clear(); c.run(480)
    state = RenderState(c); results = []
    platform = 0xd000+110*0x4a; fragment = address('BBZ_PlatformPiece')
    base_model = 150+address('BBZZ_PlatformPiece0')
    for act in range(5):
        c.word(0xfe10, 0x200+act); c.word(0xfe02, 1); c.run(480)
        c.byte(0xf744, 1)
        for a in range(0xd940, 0xf500, 0x4a): blank(a)
        x,y=c.word(0xf700)+160,c.word(0xf704)+128
        long(platform,address('BBZPlatform')); c.word(platform+16,x); c.word(platform+20,y)
        c.word(0xd010,x); c.word(0xd014,y-60); c.word(0xd018,0); c.word(0xd01a,0x200)
        c.word(0xd01c,0); c.byte(0xd02a,2); c.byte(0xd005,2); c.byte(0xd020,0)
        c.byte(0xd01e,19); c.byte(0xd01f,9); c.word(0xd02d,0)
        stood=False; seen=set(); positions={}; peak=0
        start=c.word(0xfe04); first=previous=state.sample()[0]; held=longest=0
        for tick in range(180):
            c.run(1); present,models=state.sample()
            stood |= bool(c.byte(0xd02a)&8 and c.byte(0xd041)==110)
            held=held+1 if present==previous else 0; longest=max(longest,held); previous=present
            active=[a for a in range(0xd940,0xf500,0x4a) if long(a)==fragment]
            peak=max(peak,len(active)); seen.update(n for n in models if base_model<=n<base_model+16)
            for a in active: positions.setdefault(c.byte(a+0x22),set()).add((c.word(a+16),c.word(a+20)))
            if tick==75:c.save_frame(f'bbz-platform-{region}-{act+1}.png')
        assert stood, (act,'Did not land on the solid platform')
        assert peak==16 and len(seen)==16, (act,'Missing 32X pieces',peak,len(seen))
        assert all(len(p)>3 for p in positions.values()), ('Debris did not move',act,{f:len(p) for f,p in positions.items()})
        assert not any(long(a)==fragment for a in range(0xd940,0xf500,0x4a)), 'Debris did not expire'
        row=dict(level=act+1,pieces=peak,rendered=len(seen),updates=(c.word(0xfe04)-start)&65535,
                 presented=previous-first,longest_hold=longest)
        results.append(row)
    # Burst rings at the same moment the platform fragments. Keep both player
    # poses, an enemy and an explosion in view while the live counters run.
    c.word(0xfe10,0x200); c.word(0xfe02,1); c.run(480); c.byte(0xf744,1)
    display=address('DisplaySprite')
    for p in (0xd000,0xd000+16*0x4a): long(p,display)
    c.run(4)
    for a in range(0xd940,0xf500,0x4a):blank(a)
    x,y=c.word(0xf700)+160,c.word(0xf704)+128
    long(platform,address('BBZPlatform'));c.word(platform+16,x);c.word(platform+20,y)
    c.run(4);c.word(platform+0x34,1)
    ring=platform+0x4a;long(ring,address('RingLoss'));c.word(ring+16,x);c.word(ring+20,y-48)
    c.word(0xfe20,99)
    enemy=ring+0x4a;long(enemy,display);long(enemy+12,address('Map_BBZObjects'))
    c.byte(enemy+4,0x44);c.byte(enemy+7,32);c.byte(enemy+0x22,16);c.word(enemy+8,3*0x80)
    c.word(enemy+16,x+96);c.word(enemy+20,y-64)
    boom=enemy+0x4a;long(boom,address('ExplosionItem'));c.word(boom+16,x-80);c.word(boom+20,y-64)
    first=previous=state.sample()[0];start=c.word(0xfe04);held=longest=peak=0
    for tick in range(180):
        c.run(1);present,models=state.sample();peak=max(peak,len(models))
        held=held+1 if present==previous else 0;longest=max(longest,held);previous=present
    busy=dict(updates=(c.word(0xfe04)-start)&65535,presented=previous-first,longest_hold=longest,peak_objects=peak)
    report=dict(region=region,levels=results,busy=busy)
    (ROOT/f'32x/generated/test-bbz-platforms-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    for row in (*results,busy):
        assert row['updates']>=179,row
        assert row['longest_hold']<=1,row
    assert peak>=48,busy
    return report


if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
