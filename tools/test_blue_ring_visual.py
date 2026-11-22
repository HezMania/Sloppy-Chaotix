"""Selected pixel comparisons for supplied HUD/ring art in the full console."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from functools import lru_cache
from build_title_art import png_pixels
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from test_mm_32x import pixels,rgb,long,blank
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def main():
    rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    enter_stage(c,0x100)
    def freeze():
        c.byte(0xf744,1)
        for a in range(0xd940,0xf500,74):blank(c,a)
        for a in(0xd000,0xd4a0):
            if c.word(a)or c.word(a+2):
                long(c,a,address('DisplaySprite'));c.word(a+16,c.word(0xf700)+280);c.word(a+20,c.word(0xf704)+100)
        c.run(8)
    freeze();flag=address('v_blue_ring')&65535;checks=0
    blue=png_pixels(ROOT/'artunc/Objects32X/Blue Rings HUD.png',alpha=True)[2]
    sheet=png_pixels(ROOT/'artunc/HUD 32X.png',alpha=True)[2]
    def compare(image,x,y):
        nonlocal checks
        screen=pixels(c)
        for v,row in enumerate(image):
            for u,p in enumerate(row):
                if not p[3]:continue
                color=0x8000|sum(((value*31+127)//255)<<shift for value,shift in zip(p[:3],(0,5,10)))
                if screen[y+v][x+u]!=rgb(color):
                    c.save_frame(str(ROOT/'TEMPfolder/blue-ring-visual-failure.png'))
                    print('Camera',c.word(0xf700),c.word(0xf704),'Flag',c.byte(flag),'HUD failures',c.word(0xf59a),flush=True)
                assert screen[y+v][x+u]==rgb(color),('Source pixel',x,y,u,v,hex(screen[y+v][x+u]),hex(rgb(color)))
                checks+=1
    c.word(0xfe20,57);c.byte(flag,0);c.run(8)
    gap=[row[56:64]for row in pixels(c)[40:56]]
    for debug in(0,0x100):
        c.word(0xfffa,debug)
        for count in(57,0,900):
            c.word(0xfe20,count);c.byte(flag,1);c.run(16);compare(blue,16,40)
        c.word(0xfe20,57);c.byte(flag,0);c.run(16)
        compare([row[8:48]for row in sheet[40:56]],16,40)
        assert [row[56:64]for row in pixels(c)[40:56]]==gap,'Small ring HUD icon was not cleared'
    c.word(0xfffa,0);c.byte(flag,1);c.run(8)
    c.save_frame(str(ROOT/'TEMPfolder/blue-ring-hud.png'))
    # An actual queued loss root consumes activation and replaces the count.
    obj=0xd940;long(c,obj,address('RingLoss'));c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
    c.word(0xfe20,123);c.run(8)
    assert not c.byte(flag) and not c.word(0xfe20)
    assert c.word(obj)<<16|c.word(obj+2)==address('BlueRing')
    c.save_frame(str(ROOT/'TEMPfolder/blue-ring-loss.png'))
    source=png_pixels(ROOT/'artunc/Objects32X/Recoverable Ring.png',alpha=True)[2]
    # Native, Chaotix cached decoding, then legacy again exercise the shared
    # legacy decode-buffer ownership across resident-bank transitions.
    for visit,stage in enumerate((0x100,0x200,0x100)):
        enter_stage(c,stage);freeze()
        frames=[(0,24,46),(24,24,47),(48,24,48),(72,24,49),(96,12,77),(108,12,78)]
        if visit==2:frames=frames[-1:]+frames[:-1] # Same legacy cache key after bank overwrite.
        for frame,(x,w,model)in enumerate(frames):
            blank(c,obj);long(c,obj,address('DisplaySprite'));long(c,obj+12,address('Map_BlueRing'))
            c.byte(obj+4,0x44);c.byte(obj+7,12);c.word(obj+8,0x180);c.word(obj+10,0x8000)
            c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+64);c.byte(obj+0x22,model)
            c.run(10);compare([row[x:x+w]for row in source],160-w//2,52)
            if stage==0x100:c.save_frame(str(ROOT/f'TEMPfolder/blue-ring-model-{model}.png'))
    result=dict(passed=True,source_pixel_checks=checks,hud_cases=8,ring_frame_cases=18,debug_hud_supported=True,actual_loss_hud_reset=True,legacy_cache_bank_returns=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
    (ROOT/'32x/generated/blue-ring-visual.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main()
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
