"""Botanic Base import and hybrid integration checks (PicoDrive NTSC/PAL)."""
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import traceback
import test_sound as emulator
from build_32x_sonic import nemesis
from import_ttz import enigma
from test_terrain import plane
from merge_collision import to_sonic1_angles

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'

def static_checks():
    reference=ROOT.parent/'chaotix-master'
    source=reference/'src/stages/botanic_base'
    rom=(reference/'out/chaotix.32x').read_bytes()
    palette=(ROOT/'palette/Botanic Base Day.bin').read_bytes()
    assert palette==rom[0x2b34f0:0x2b3570]
    terrain=nemesis((ROOT/'artnem/BBZ Terrain.bin').read_bytes())
    assert terrain==(ROOT/'artunc/BBZ Terrain.bin').read_bytes()
    assert len(terrain)<=0x8000
    native_blocks=(ROOT/'map16/BBZ.bin').read_bytes()
    native_chunks=(ROOT/'map128/BBZ.bin').read_bytes()
    native_indices=[(ROOT/f'collide/BBZ {name}.bin').read_bytes() for name in ('Primary','Secondary')]
    shared=[(ROOT/f'collide/{name}').read_bytes() for name in ('Collision Array (Normal).bin','Collision Array (Rotated).bin','Angle Map.bin')]
    source_indices=(source/'Collision (1, 2).bin').read_bytes()
    source_shapes=[bytes(16-v for v in rom[0x22d000:0x22e000]),bytes(16-v for v in rom[0x22c000:0x22d000]),rom[0x22e000:0x22e100]]
    source_shapes=to_sonic1_angles(source_shapes)
    comparisons=0
    for side in ('FG','BG'):
        original_art=b''.join(nemesis((source/f'{side} Art {name}.bin').read_bytes()) for name in ('Primary','Secondary (1, 2)'))
        original_blocks=b''.join(enigma((source/f'{side} Blocks {name}.bin').read_bytes()) for name in ('Primary','Secondary (1, 2)'))
        original_chunks=b''.join(enigma((source/f'{side} Chunks {name}.bin').read_bytes()) for name in ('Primary','Secondary (1)' if side=='FG' else 'Secondary (1, 2)'))
        original_cells=enigma((source/('FG Layout (1).bin' if side=='FG' else 'BG Layout (1, 2).bin')).read_bytes())
        converted=b''.join(plane((ROOT/'levels/bbz1.bin').read_bytes(),side=='BG'))
        assert len(original_cells)==len(converted)
        pairs=set((old,new) for i,(old,new) in enumerate(zip(original_cells,converted)) if side!='FG' or i%64!=34)
        if side=='FG':assert all(converted[y+34]==converted[y+33] for y in range(0,len(converted),64))
        for old,new in pairs:
            for index in range(64):
                ow=struct.unpack_from('>H',original_chunks,old*128+index*2)[0]
                nw=struct.unpack_from('>H',native_chunks,new*128+index*2)[0]
                assert (ow&0xc00)==(nw&0xc00)
                assert (ow>>12)==(((nw>>12&3)<<2)|(nw>>14))
                ob,nb=ow&1023,nw&1023
                for corner in range(4):
                    ot=struct.unpack_from('>H',original_blocks,ob*8+corner*2)[0]
                    nt=struct.unpack_from('>H',native_blocks,nb*8+corner*2)[0]
                    assert ot&0xf800==nt&0xf800
                    assert original_art[(ot&2047)*32:(ot&2047)*32+32]==terrain[(nt&2047)*32:(nt&2047)*32+32]
                if side=='FG':
                    for collision_side in range(2):
                        oi=source_indices[collision_side*1024+ob]
                        ni=native_indices[collision_side][nb]
                        assert (oi==0)==(ni==0)
                        if oi:
                            for a,b,width in zip(source_shapes,shared,(16,16,1)):
                                assert a[oi*width:(oi+1)*width]==b[ni*width:(ni+1)*width]
                comparisons+=1
    placements=[(x,y,k&127,s) for x,y,k,s in struct.iter_unpack('>HHBB',(ROOT/'objpos/bbz1.bin').read_bytes()[:-6])]
    assert len(placements)==238 and placements==sorted(placements)
    monitor_map={0:10,1:3,2:4,3:5,4:13,5:11,6:12,8:6}
    for x,y,kind,subtype in struct.iter_unpack('>4H',(source/'Objects (1, Day).bin').read_bytes()[:-2]):
        if kind==0x10c:assert (x,y,0x26,monitor_map.get(subtype&255,6)) in placements
    assert {k for _,_,k,_ in placements}=={4,5,6,7,8,9,10,0xd,0x25,0x26,0x36,0x79}
    return {'source_chunk_blocks_checked':comparisons,'placements':len(placements),'day_palette_exact':True,'both_collision_planes_exact':True}

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    listing=(ROOT/'sonic32x.lst').read_text()
    def addr(label):
        return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16)
    def long(a,value=None):
        if value is None:return core.word(a)<<16|core.word(a+2)
        core.word(a,value>>16);core.word(a+2,value)
    def tap(button):
        core.buttons.add(button);core.run(2);core.buttons.clear();core.run(24)
    core.run(720)
    tap(5);tap(5);tap(3)
    assert core.word(0xa822)==1
    for _ in range(4):tap(5)
    tap(3);core.run(480)
    assert core.word(0xfe10)==0x200 and core.byte(0xf600)==12
    assert (core.word(0xd010),core.word(0xd014))==(0x108,0x66c)
    assert core.word(0xf586)==6, 'BBZ must use player/HUD rendering without the TTZ backdrop'
    core.save_frame(f'test-{region}-bbz.png')
    (OUT/f'test-{region}-bbz.png').write_bytes((emulator.OUT/f'test-{region}-bbz.png').read_bytes())
    start=core.word(0xfe04);core.run(120)
    assert (core.word(0xfe04)-start)&65535>=119
    core.buttons.add(7);start=core.word(0xfe04);core.run(600);core.buttons.clear()
    updates=(core.word(0xfe04)-start)&65535
    assert updates>=590 and core.word(0xd010)>0x500, (updates,core.word(0xd010))
    # Isolate solid-object mechanics from terrain/player AI while executing the
    # real object handlers and shared S1 collision routines in the running game.
    core.word(0xfe10,0x200);core.byte(0xfe30,0);core.word(0xfe02,1);core.run(480)
    sonic,tails=0xd000,0xd000+16*0x4a
    slot=60;obj=0xd000+slot*0x4a
    def blank_object(label):
        for offset in range(0x4a):core.byte(obj+offset,0)
        long(obj,addr(label));core.word(obj+0x10,0x180);core.word(obj+0x14,0x620)
    def player(p,x,y):
        long(p,addr('TTZ_Return'));core.word(p+0x10,x);core.word(p+0x14,y)
        core.word(p+0x18,0);core.word(p+0x1a,0);core.byte(p+5,2)
        core.byte(p+0x1e,19);core.byte(p+0x1f,9);core.byte(p+0x2a,0)
    for p in (sonic,tails):player(p,0x108,0x66c)
    core.word(0xff84,1)
    blank_object('BBZPlatform');core.run(2)
    # Partner-only contact starts the original 60-update collapse delay.
    core.word(tails+0x10,0x180);core.word(tails+0x14,0x620-35)
    core.byte(tails+0x2a,8);core.byte(tails+0x41,slot)
    core.run(4)
    assert 0<core.word(obj+0x34)<60
    core.run(64)
    assert core.byte(obj+5)==4 and not core.byte(tails+0x2a)&8
    player(tails,0x108,0x66c)
    blank_object('BBZSwitch');core.run(2)
    core.word(sonic+0x10,0x180);core.word(sonic+0x14,0x620-27)
    core.byte(sonic+0x2a,8);core.byte(sonic+0x41,slot)
    core.run(4);assert core.byte(obj+0x22)==11
    player(sonic,0x108,0x66c);core.run(4);assert core.byte(obj+0x22)==10
    blank_object('BBZGate');core.byte(obj+0x2c,3);core.run(2)
    player(sonic,0x180,0x620);core.run(20)
    assert core.word(obj+0x34)==7
    player(sonic,0x108,0x66c);core.run(20)
    assert core.word(obj+0x34)==0
    # Exercise the actual enemy handlers over complete animation/attack cycles.
    player(sonic,0x108,0x66c);player(tails,0x108,0x66c)
    blank_object('BBZSpikeBall');core.run(2)
    assert core.byte(obj+0x28)==6
    core.run(60);assert core.byte(obj+0x28)==0x86
    core.run(60);assert core.byte(obj+0x28)==6
    core.run(130)
    for slot_index in range(128):
        pointer=long(0xd000+slot_index*0x4a)
        assert pointer<len(emulator.test_rom()) and not pointer&1
    blank_object('BBZFlower');core.run(2)
    assert core.byte(obj+0x36)==1
    core.run(130);assert core.byte(obj+0x36)==2
    core.run(32);assert core.byte(obj+0x36)==3
    blank_object('BBZPunchBot');core.run(2)
    fist=long(obj+0x40)&65535
    assert fist>=0xd000 and long(fist)==addr('BBZPunchFist')
    core.run(220);assert core.word(obj+0x3a)==1
    # Use the real rising contents object so each effect fires exactly once.
    def effect(kind):
        blank_object('PowerUp');core.byte(obj+0x20,kind);core.run(40)
    core.word(tails+0x10,0x800);core.word(tails+0x14,0x700)
    effect(10)
    assert core.word(tails+0x10)==core.word(sonic+0x10)-24
    assert core.word(tails+0x14)==core.word(sonic+0x14)-32
    effect(11)
    assert core.word(0xff84)==2 and core.byte(sonic+0x2c)==1
    effect(11)
    assert core.word(0xff84)==1 and core.byte(sonic+0x2c)==0
    effect(12);assert core.word(0xf560)==1200, core.word(0xf560)
    long(sonic,addr('SonicPlayer'));core.run(2)
    assert core.byte(0xf562)==1 and core.byte(sonic+0x1e)==38
    core.word(0xf560,1);core.run(2)
    assert core.byte(0xf562)==0 and core.byte(sonic+0x1e)==19
    player(sonic,0x108,0x66c)
    for style,power,routine in ((0,0xf400,2),(3,0xf400,8),(8,0xf600,2),(16,0xf100,2)):
        blank_object('BBZSpring');core.byte(obj+0x2c,style);core.run(2)
        assert long(obj)==addr('Springs')
        assert core.word(obj+0x34)==power and core.byte(obj+5)==routine
    # Pixel-level growth check: actual 32X output must scale each body axis 2x.
    from test_32x_sonic import pixels
    long(sonic,addr('DisplaySprite'));long(tails,0);core.word(0xff84,0)
    core.byte(0xf744,1);core.byte(0xf562,0)
    core.word(sonic+0x10,core.word(0xf700)+160)
    core.word(sonic+0x14,core.word(0xf704)+120)
    core.word(sonic+0xa,0x8780);core.byte(sonic+0x26,0);core.byte(sonic+0x2a,0)
    # Hold scenery scripts during this isolated scaling fixture; the scenery
    # integration test verifies their live animation separately.
    for timer in (0xf7b1,0xf7b3,0xf7b5,0xf7b7):core.byte(timer,127)
    core.byte(sonic+0x22,0);core.run(8);empty=pixels(core)
    core.byte(sonic+0x22,1);core.run(8);normal=pixels(core)
    core.byte(0xf562,1);core.run(8);grown=pixels(core)
    count=lambda image:sum(image[y][x]!=empty[y][x] for y in range(40,200) for x in range(70,250))
    assert count(normal)>100 and count(grown)==4*count(normal)
    return {'menu_slot_2':True,'spawn_and_collision':True,'walking_updates_per_600':updates,'gate':True,'partner_platform_collapse':True,'fading_wall':True,'source_enemies':True,'recall_tails':True,'character_monitor':True,'grow_and_expire':True,'growth_pixels_4x':True,'four_source_spring_strengths':True}

def completion(region):
    rom=bytearray((ROOT/'sonic-engine.32x').read_bytes())
    listing=(ROOT/'sonic32x.lst').read_text()
    start=int(re.search(r'^([0-9A-F]{8})[^\n]*\bStartLocArray:',listing,re.M)[1],16)+32
    rom[start:start+4]=struct.pack('>HH',0x1000,0x270)
    struct.pack_into('>H',rom,0x18e,sum(int.from_bytes(rom[i:i+2],'big') for i in range(0x200,len(rom),2))&65535)
    emulator.test_rom=lambda:bytes(rom)
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    assert core.word(0xd010)==0x1000 and core.word(0xd014)==0x26c
    lives=core.byte(0xfe12)
    core.buttons.add(7)
    seen_results=False
    for _ in range(110):
        core.run(12)
        seen_results|=bool(core.byte(0xf7d6))
        assert core.byte(0xfe12)==lives, 'The signpost run-off lost a life'
        if core.word(0xfe10)==0x201:break
    core.buttons.clear();core.run(720)
    assert core.word(0xfe10)==0x201 and core.byte(0xf600)==12, 'Completion did not advance to Botanic Base 2'
    return {'signpost_runoff_safe':True,'completion_advances_to_level_2':True}

def return_path(region):
    # A normal rightward run followed by a leftward return used to rewind past
    # BBZ's first placement into ObjPos_Index, dispatching a bogus code pointer.
    rom=bytearray((ROOT/'sonic-engine.32x').read_bytes())
    listing=(ROOT/'sonic32x.lst').read_text()
    def address(label):
        return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16)
    first=address('ObjPos_BBZ')
    end=first+(ROOT/'objpos/bbz1.bin').stat().st_size-6
    assert rom[first-6:first]==bytes.fromhex('ffff00000000'), 'Missing left placement boundary'
    struct.pack_into('>HH',rom,address('StartLocArray')+32,0x180,0x500)
    struct.pack_into('>H',rom,0x18e,sum(int.from_bytes(rom[i:i+2],'big') for i in range(0x200,len(rom),2))&65535)
    emulator.test_rom=lambda:bytes(rom)
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    core.buttons.add(7);core.run(700);core.buttons.clear()
    assert core.word(0xd010)>0x500
    core.buttons.add(6)
    stale=0;previous=core.word(0xfe04);crossed=False
    for frame in range(700):
        core.run(1)
        count=core.word(0xfe04)
        stale=stale+1 if count==previous else 0;previous=count
        assert stale<8, ('Gameplay stopped on the leftward return',frame)
        assert core.byte(0xf600)==12, 'The leftward return left gameplay'
        camera=core.word(0xf700)
        crossed|=camera<0x100
        for field in (0xf770,0xf774):
            cursor=core.word(field)<<16|core.word(field+2)
            assert first<=cursor<=end, ('Placement scan escaped the list',hex(cursor),frame)
        for slot in range(128):
            obj=0xd000+slot*0x4a
            function=core.word(obj)<<16|core.word(obj+2)
            assert function<len(rom) and not function&1, ('Invalid object code pointer',slot,hex(function),frame)
    core.buttons.clear()
    assert crossed, 'The fixture did not cross the original crash boundary'
    core.save_frame(f'test-{region}-bbz-return.png')
    (OUT/f'test-{region}-bbz-return.png').write_bytes((emulator.OUT/f'test-{region}-bbz-return.png').read_bytes())
    return {'left_return_across_first_placement':True,'placement_cursors_bounded':True,'object_code_pointers_valid':True,'frames_checked':700}

def main():
    if len(sys.argv)>1:
        try:
            argument=sys.argv[1]
            if argument.startswith('return-'):result=return_path(argument[7:])
            elif argument.startswith('end-'):result=completion(argument[4:])
            else:result=scenario(argument)
            print('REPORT '+json.dumps(result),flush=True);os._exit(0)
        except BaseException:
            traceback.print_exc();sys.stderr.flush();os._exit(1)
    report={'import':static_checks()}
    for region in ('auto','pal','end-auto','end-pal','return-auto','return-pal'):
        p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,p.stdout+p.stderr
        report[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
    (OUT/'test-botanic-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
