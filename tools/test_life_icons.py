"""Selected full-console life HUD visuals, swaps and survivor promotion."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from test_mm_32x import pixels,rgb,long,blank
from verify_life_icons import source,NAMES

ROOT=Path(__file__).resolve().parents[1]
address=lru_cache(None)(lookup)

def main(leader,choice):
    rom=Path(os.environ['ENGINE_TEST_ROM'])
    em.test_rom=lambda:rom.read_bytes()
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    follower=0 if choice==7 else choice
    c.word(0xff84,5 if 2 in(leader,follower)else 3 if leader==1 else 1)
    c.byte(0xffe3,leader+1);c.byte(0xfff6,choice);c.byte(0xff97,0)
    enter_stage(c,0)
    ptr=lambda a:c.word(a)<<16|c.word(a+2)
    callbacks={a:ptr(a)for a in(0xd000,0xd4a0)}
    profile=next(p for p in json.loads((ROOT/'32x/generated/clone-palettes.json').read_text())['profiles']if p['leader']==leader and p['choice']==choice)
    species_by_tag=dict(zip(profile['tags'],profile['ids']))
    def freeze():
        c.byte(0xf744,1)
        for a in range(0xd940,0xf500,74):blank(c,a)
        for n,a in enumerate((0xd000,0xd4a0)):
            if ptr(a):
                long(c,a,address('DisplaySprite'))
                c.word(a+16,c.word(0xf700)+160+n*40)
                c.word(a+20,c.word(0xf704)+112)
        c.run(16)
    def check(lives):
        c.byte(0xfe12,lives);c.run(12)
        screen=pixels(c);species=species_by_tag[c.byte(0xd02c)]
        if species>=3:
            for y,row in enumerate(source(species)):
                for x,color in enumerate(row):
                    if color is not None:
                        assert screen[200+y][16+x]==rgb(color),('Life artwork',leader,choice,NAMES[species],lives,x,y,hex(screen[200+y][16+x]),hex(rgb(color)))
        glyphs=(ROOT/'32x/generated/hud-glyphs.bin').read_bytes()
        palette=profile['palette_values']
        for n,digit in enumerate((lives//10,lives%10)):
            if n==0 and lives<10:continue # The HUD suppresses a leading zero.
            glyph=glyphs[1408+(digit)*64:1472+digit*64]
            for y in range(8):
                for x in range(8):
                    slot=glyph[y*8+x]
                    if slot:assert screen[208+y][48+n*8+x]==rgb(palette[slot]),('Life count',lives,n,x,y)
        return species
    freeze()
    for count in(3,12,99,2):check(count)
    c.save_frame(str(ROOT/f'TEMPfolder/life-icons-{leader}-{choice}-initial.png'))
    # Resume real callbacks for an actual A-button role swap, without moving
    # either physical actor record as part of the swap itself.
    for a,callback in callbacks.items():long(c,a,callback)
    c.word(0xf500,6);c.byte(0xd4d3,0);c.byte(0xd4a5,2)
    before=c.byte(0xd02c)
    c.buttons={1};c.run(2);c.buttons.clear();c.run(4)
    assert c.byte(0xd02c)!=before,('Leader swap',leader,choice)
    freeze();swapped=check(2)
    c.save_frame(str(ROOT/f'TEMPfolder/life-icons-{leader}-{choice}-swapped.png'))
    # The screen-space HUD retains its supplied dry colors with the Marina
    # compositor active, even while both actors are below the waterline.
    enter_stage(c,0x501)
    freeze();c.word(0xf646,c.word(0xf704)+64);c.run(20)
    check(2)
    c.save_frame(str(ROOT/f'TEMPfolder/life-icons-{leader}-{choice}-water.png'))
    # Let the real death takeover promote the remaining physical actor.
    for a,callback in callbacks.items():long(c,a,callback)
    c.word(0xf500,6);c.byte(0xd4d3,0);c.byte(0xd4a5,2)
    tag=c.byte(0xd4cc);lives=c.byte(0xfe12)
    c.byte(0xd005,6);c.word(0xd01a,0xf900);c.run(3)
    assert not ptr(0xd4a0) and c.byte(0xd02c)==tag and c.byte(0xfe12)==lives,('Life takeover',leader,choice)
    freeze();survivor=check(lives)
    c.save_frame(str(ROOT/f'TEMPfolder/life-icons-{leader}-{choice}-survivor.png'))
    result=dict(passed=True,leader=leader,choice=choice,life_counts=[3,12,99,2],swapped_character=NAMES[swapped],survivor=NAMES[survivor],actual_a_swap=True,underwater_hud_colors=True,death_takeover=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),performance_not_selected=True)
    (ROOT/f'32x/generated/life-icons-{leader}-{choice}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(*map(int,sys.argv[1:3]))
    except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
    os._exit(0)
