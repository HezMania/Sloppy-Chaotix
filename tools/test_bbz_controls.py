"""Source passage exchanges and their resident 32X visibility, Levels 3-5."""
import ctypes as C,json,os,re,struct,sys,traceback,functools
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address

ROOT=Path(__file__).resolve().parents[1]

def scenario(region,time=2):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.word(0xff86,time)
    manifest={v['level']:v for v in json.loads((ROOT/'levels/bbz-zone-import.json').read_text())['levels']}
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    core.dll.retro_serialize_size.restype=C.c_size_t
    size=core.dll.retro_serialize_size();state=C.create_string_buffer(size)
    listing=(ROOT/'32x/generated/sh2.lst').read_text()
    @functools.lru_cache(None)
    def symbol(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
    def ram():
        assert core.dll.retro_serialize(state,size)
        raw=state.raw
        p=12
        while p+5<size:
            kind,length=struct.unpack_from('<BI',raw,p);p+=5
            if kind==36:
                data=raw[p:p+length];result=bytearray(length)
                result[::2]=data[1::2];result[1::2]=data[::2]
                return result
            p+=length
        raise AssertionError('No renderer RAM')
    control=0xd000+60*0x4a;checked=0;updates=[];longest_hold=0
    for level in (3,4,5):
        for location in (0,1):
            core.word(0xfe10,0x200+level-1);core.word(0xfe02,1);core.run(480)
            core.byte(0xf744,1)
            for slot in range(32,128):blank(0xd000+slot*0x4a)
            x,y=(0x1c0,0x13a) if not location else (0x340,0xcba)
            core.word(0xf700,x-160);core.word(0xf704,y-96)
            for slot,height in ((0,19),(16,15)):
                p=0xd000+slot*0x4a;long(p,address('TTZ_Return'))
                core.byte(p+5,2);core.byte(p+0x1e,height);core.byte(p+0x1f,9)
                core.word(p+16,x);core.word(p+20,y+19);core.word(p+0x34,0)
            long(control,address('BBZZ_StageControl'));core.word(control+16,x);core.word(control+20,y)
            core.byte(control+0x2c,8 if location else 4)
            core.run(8)
            # Keep one source control in this manually seeded fixture.
            control_handler=address('BBZZ_StageControl')
            def clear_duplicate_controls():
                for slot in range(32,128):
                    a=0xd000+slot*0x4a
                    if a!=control and (core.word(a)<<16|core.word(a+2))==control_handler:blank(a)
            for mode in (1,2):
                start=core.word(0xfe04);previous=struct.unpack_from('>I',ram(),symbol('PresentedFrames'))[0];held=0
                # Observe a complete press, animation, bounded upload, and release.
                for tick in range(240):
                    clear_duplicate_controls()
                    core.run(1)
                    current=struct.unpack_from('>I',ram(),symbol('PresentedFrames'))[0]
                    held=held+1 if current==previous else 0;previous=current
                    longest_hold=max(longest_hold,held)
                    if core.byte(0xf56e+location)==mode and core.word(0xf568)==0:break
                else:raise AssertionError(('Control did not finish',level,location,mode))
                elapsed=tick+1;delta=(core.word(0xfe04)-start)&65535
                assert delta>=elapsed-1,('Control physics timing',region,level,location,mode,delta,elapsed)
                updates.append((delta,elapsed))
                native=bytes(core.byte(core.word(0x8008+(1 if not location else 24)*4+row*4)+x)
                             for row in range(3) for x in range(64))
                assert native==bytes(manifest[level]['caps'][location][mode-1]),('Source exchange',level,location,mode)
                assert core.word(0xf5b6)==0,'The foreground upload did not finish'
                core.run(4);renderer=ram();base=symbol('StageMaskSpace')
                cells=struct.unpack_from('>I',renderer,base+12)[0]&0x3ffff
                patches=struct.unpack_from('>I',renderer,symbol('StageCapPatches'))[0]&0x3ffff
                expected=renderer[patches+location*306+mode*102:patches+location*306+(mode+1)*102]
                start=cells+(1 if not location else 24)*34
                assert renderer[start:start+102]==expected,('32X exchange',level,location,mode)
                assert struct.unpack_from('>I',renderer,symbol('StageLevelBank'))[0]==level+3,'A passage exchange reloaded a stage bank'
                top,bottom=((0x80,0x120) if not location else (0xc00,0xc80)) if mode==1 else (0,0xc80)
                assert (core.word(0xf72c),core.word(0xf72e))==(top,bottom)
                colors=(0xce8,0xeaa,0x288,0x2a2) if mode==1 else (0xe0e,0xe,0x808,0x208)
                assert core.word(0xfb72)==colors[time//2],('Passage time color',level,location,mode,time)
                checked+=1
    assert longest_hold<=1,('Control presentation held twice',region,longest_hold)
    return dict(source_exchanges=checked,longest_renderer_hold=longest_hold,gameplay_updates=updates,all_three_later_levels=True,upper_and_lower_passages=True,
                original_camera_bounds=True,resident_visibility_exchanges=True)

if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto',int(sys.argv[2]) if len(sys.argv)>2 else 2)),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
