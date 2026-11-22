"""Live source scenery pixels, line scroll bands and signpost visibility lock."""
import ctypes as C,json,os,struct,sys,traceback,subprocess
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    data=json.loads((ROOT/'artunc/BBZ Scenery/source-report.json').read_text())
    raw=(ROOT/'artunc/BBZ Scenery/Animation.bin').read_bytes()
    offsets=((0,768,1536),(2304,2432,2560),(2688,2816,2944),(3072,3328,3584))
    core.dll.retro_serialize_size.restype=C.c_size_t
    size=core.dll.retro_serialize_size();state=C.create_string_buffer(size)
    def vram():
        assert core.dll.retro_serialize(state,size)
        pos=12
        while pos+5<size:
            kind,length=struct.unpack_from('<BI',state.raw,pos);pos+=5
            if kind==3:
                source=state.raw[pos:pos+length];result=bytearray(length)
                result[::2]=source[1::2];result[1::2]=source[::2]
                return result
            pos+=length
        raise AssertionError('Missing native VRAM')
    checked=0
    for level in range(1,6):
        if level!=1:
            core.word(0xfe10,0x200+level-1);core.word(0xfe02,1);core.run(480)
        seen=[set() for _ in range(4)]
        for tick in range(420):
            core.run(1);actual=vram()
            for g,group in enumerate(data['levels'][str(level)]):
                cursor=core.byte(0xf7b0+g*2)
                assert 1<=cursor<=len(group['poses']),(level,g,cursor)
                pose=group['poses'][cursor-1];seen[g].add(pose)
                for start,destination,count in group['runs']:
                    source=offsets[g][pose]+start*32
                    assert actual[destination*32:(destination+count)*32]==raw[source:source+count*32],('Scenery frame',region,level,tick,g,pose)
                    checked+=count
        assert all(poses=={0,1,2} for poses in seen),(level,seen)
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    # Keep the camera following stationary, manually positioned players.
    display=address('DisplaySprite');long(0xd000,display)
    for slot in (6,16,17,19):long(0xd000+slot*0x4a,0)
    core.byte(0xd022,1);core.byte(0xd02a,0);core.word(0xff84,0)
    shifts=data['parallax_shifts'];speeds=set()
    for x,y in ((0x200,0x600),(0x400,0x400),(0x600,0x700)):
        core.word(0xd010,x+160);core.word(0xd014,y+96);core.run(80)
        cx,cy=core.word(0xf700),core.word(0xf704)
        by=min(384,max(0,cy-0xa0)*3//32)
        assert core.word(0xf708)==0
        assert core.word(0xf70c)==by,(cy,by,core.word(0xf70c))
        for line in range(224):
            shift=shifts[(by+line)//8]
            expected=0 if shift==16 else ((80-cx)>>shift)&65535
            assert core.word(0xcc00+line*4)==(-cx)&65535,('Foreground scroll',line)
            assert core.word(0xcc02+line*4)==expected,('Original parallax',region,cx,by,line,shift)
            speeds.add(shift)
    assert len(speeds)>=4,speeds
    # The former art-preload threshold must no longer lock a hidden signpost.
    core.word(0xfe10,0x200);core.word(0xfe02,1);core.run(480)
    long(0xd000,display);core.byte(0xd022,1);core.byte(0xf744,1);core.run(8)
    post=next((x,y&4095) for x,y,k,s in struct.iter_unpack('>HHBB',(ROOT/'objpos/bbz1.bin').read_bytes()[:-6]) if k&127==13)
    sx,sy=post;signpost=address('Signpost')
    # Isolate visibility from the placement loader's normal gradual camera travel.
    core.byte(0xd005,2)
    slot=0xd000+60*0x4a
    for offset in range(0x4a):core.byte(slot+offset,0)
    long(slot,signpost);core.word(slot+16,sx);core.word(slot+20,sy)
    core.word(0xd014,sy);core.word(0xf704,sy-96)
    core.word(0xf700,sx-344);core.word(0xd010,sx-344+160);core.run(8)
    assert core.word(0xf728)==0,('Hidden signpost locked left edge',core.word(0xf728))
    assert core.byte(0xf5a4)&4,'Signpost artwork was not preloaded independently'
    core.word(0xf700,sx-343);core.word(0xd010,sx-343+160);core.run(8)
    assert core.word(0xf728)==sx-343,('Visible signpost did not lock left edge',core.word(0xf728),sx,core.word(0xf700),core.word(0xf704),core.word(0xfe08),[(n,core.word(0xd000+n*0x4a+16),core.word(0xd000+n*0x4a+20),core.byte(0xd000+n*0x4a+5)) for n in range(32,128) if core.word(0xd000+n*0x4a)==signpost>>16 and core.word(0xd002+n*0x4a)==signpost&65535])
    return dict(animated_tiles_checked=checked,all_five_levels=True,all_four_scripts=True,all_three_source_frames=True,
                original_parallax_speeds=sorted(speeds),foreground_camera_synced=True,
                hidden_signpost_unlocked=True,visible_signpost_locks=True,art_preload_independent=True)

def main():
    if len(sys.argv)>1:
        try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
    result={}
    for region in ('auto','pal'):
        p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
        assert not p.returncode,p.stdout+p.stderr
        result[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
    (OUT/'test-bbz-scenery-report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
