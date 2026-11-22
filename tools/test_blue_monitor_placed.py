"""Break a real level-layout blue monitor before testing its awarded effect."""
import hashlib,json,os,struct,sys,traceback
from functools import lru_cache
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from test_mm_32x import long,pixels,rgb
from mm_busy_fixture import seed_grounded_spawn
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def main(act,mode):
    rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
    layout=(ROOT/f'objpos/bbz{act+1}.bin').read_bytes()
    x,y,_,_=next(struct.unpack_from('>HHBB',layout,i)for i in range(0,len(layout)-5,6)if layout[i+4]&127==0x26 and layout[i+5]==10)
    y&=0xfff
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,mode);c.byte(0xffe3,0);c.byte(0xfff6,0);c.byte(0xff97,0)
    enter_stage(c,0x200+act)
    c.word(0xf700,max(0,x-160));c.word(0xf704,max(0,y-112));c.byte(0xf744,1)
    seed_grounded_spawn(c,x-64,y-19);c.byte(0xfe2d,1);c.run(12)
    ptr=lambda a:c.word(a)<<16|c.word(a+2)
    monitor=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('Monitor')and c.byte(a+0x2c)==10 and c.word(a+16)==x and c.word(a+20)==y),None)
    assert monitor is not None,('Actual placed monitor not loaded',act,x,y)
    assert c.byte(monitor+0x20)==10 and c.byte(monitor+5)==2
    c.save_frame(str(ROOT/f'TEMPfolder/blue-monitor-{act}-{mode}-before.png'))
    seed_grounded_spawn(c,x,y-64);c.run(2)
    c.byte(0xd01e,14);c.byte(0xd01f,7);c.byte(0xd02a,6)
    c.byte(0xd020,2);c.byte(0xd021,0xff);c.word(0xd01a,0x200)
    reward=None;flag=address('v_blue_ring')&65535
    for _ in range(180):
        c.run(1)
        if reward is None:
            reward=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('PowerUp')and c.byte(a+0x20)==10),None)
        if c.byte(flag):break
    assert reward is not None,'Breaking monitor did not create subtype10 reward'
    assert c.byte(flag)==1,('Placed blue monitor did not arm',act,mode,c.byte(monitor+5),c.byte(monitor+0x20))
    c.run(10)
    im=png_pixels(ROOT/'artunc/Objects32X/Blue Rings HUD.png',alpha=True)[2];screen=pixels(c);checked=0
    for v,row in enumerate(im):
        for u,p in enumerate(row):
            if not p[3]:continue
            color=0x8000|sum(((value*31+127)//255)<<shift for value,shift in zip(p[:3],(0,5,10)))
            assert screen[40+v][16+u]==rgb(color),('Blue HUD after real monitor',act,mode,u,v)
            checked+=1
    c.save_frame(str(ROOT/f'TEMPfolder/blue-monitor-{act}-{mode}-armed.png'))
    c.word(0xfe20,70);c.byte(0xfe2c,0);c.byte(0xfe2d,0);c.word(0xd034,0)
    original=ptr(0xd000)
    code=struct.pack('>HIHHHIH',0x20bc,original,0x45f8,0xd4a0,0x4eb9,address('HurtSonic'),0x4e75)
    for i,v in enumerate(code):c.byte(0xf5c0+i,v)
    long(c,0xd000,0xfffff5c0)
    large=None
    for _ in range(8):
        c.run(1)
        large=next((a for a in range(0xd940,0xf500,74)if ptr(a)==address('BlueRing')),None)
        if large:break
    assert large and c.word(large+0x38)==70 and not c.byte(flag) and not c.word(0xfe20)
    c.byte(0xfe2d,1);c.run(40)
    for _ in range(120):
        if c.byte(0xd005)==2:break
        c.run(1)
    assert c.byte(0xd005)==2,'Fixture did not recover from hurt before collection'
    assert ptr(large)==address('BlueRing')and c.byte(large+0x28)==0x5a
    before_pickup=c.word(0xfe20)
    c.word(large+16,c.word(0xd010));c.word(large+18,0)
    c.word(large+20,c.word(0xd014));c.word(large+22,0)
    c.word(large+24,0);c.word(large+26,0);c.byte(large+4,0xc4);c.word(0xd034,0)
    c.run(6);assert c.word(0xfe20)==before_pickup+70,('Large ring did not restore actual lost count',c.word(0xfe20),before_pickup,c.byte(large+5),c.byte(0xd005))
    c.save_frame(str(ROOT/f'TEMPfolder/blue-monitor-{act}-{mode}-recovered.png'))
    result=dict(passed=True,act=act+1,mode=mode,layout_monitor=[x,y],monitor_subtype=10,actual_layout_load=True,rolling_break=True,actual_reward=True,hud_pixels=checked,lost_rings=70,restored_rings=70,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),timing_not_selected=True)
    (ROOT/f'32x/generated/blue-monitor-placed-{act}-{mode}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(*map(int,sys.argv[1:3]))
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
