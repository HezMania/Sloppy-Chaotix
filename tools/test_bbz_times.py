"""Actual M/D/E/N selection, original palettes, layouts, gates and progression."""
import ctypes as C
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address, pixels
from build_bbz_objects import original_frames
from test_bbz_layers import source_raster

ROOT=Path(__file__).resolve().parents[1]
REF=ROOT.parent/'chaotix-master'
TIMES=('Morning','Day','Evening','Night')


def source_colors(level,time):
    """Read the original labeled RGB555 data, independently of build exports."""
    suffix=('M','D','S','N')[time//2]
    if level>=4 and time==4:suffix='45S'
    if level==5 and time==0:suffix='5M'
    source=(REF/'src/main.asm').read_text().split('MarsPal_BotanicBase'+suffix+':',1)[1]
    words=[]
    for line in source.splitlines():
        m=re.match(r'\s*dc\.w\s+(.+)',line)
        if m:words.extend(int(v.strip().replace('$','0x'),0) for v in m[1].split(','))
        if len(words)==32:break
    assert len(words)==32
    return words


def apply_source_colors(reference,level=1,time=2):
    for i,v in enumerate(source_colors(level,time)):
        rgb=[((v>>shift)&31)*255//31 for shift in (0,5,10)]
        reference['palette'][96+i]=rgb
        reference['palette'][224+i]=rgb


def scenario(region,hybrid=True):
    em.test_rom=lambda:(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()
    symbol=address if hybrid else em.address
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def long(a,v=None):
        if v is None:return c.word(a)<<16|c.word(a+2)
        c.word(a,v>>16);c.word(a+2,v)
    def blank(a):
        for i in range(0x4a):c.byte(a+i,0)
    def tap(n):c.buttons.add(n);c.run(2);c.buttons.clear();c.run(24)
    c.dll.retro_serialize_size.restype=C.c_size_t
    size=c.dll.retro_serialize_size();state=C.create_string_buffer(size)
    def chunks():
        assert c.dll.retro_serialize(state,size)
        p=12;raw=state.raw;result={}
        while p+5<size:
            k,n=struct.unpack_from('<BI',raw,p);p+=5
            result[k]=raw[p:p+n];p+=n
        return result
    def big(raw):
        b=bytearray(len(raw));b[::2]=raw[1::2];b[1::2]=raw[::2];return b
    def menu():
        if c.byte(0xf600)!=4:
            c.word(0xfe02,0);c.byte(0xf600,4);c.run(480)
        tap(5);tap(5);tap(3)
        assert c.word(0xa822)==1,('Menu return',c.byte(0xf600),c.word(0xa820),c.word(0xa822),c.word(0xfe10))
    c.run(720)
    assert c.word(0xff86)==2 and [c.byte(0xff88+i) for i in range(5)]==[2]*5
    menu();before=[c.byte(0xff88+i) for i in range(5)]
    tap(6);tap(7);assert [c.byte(0xff88+i) for i in range(5)]==before
    # Every choice is visible, and each row retains its independent selection.
    for row in range(5):
        c.word(0xa820,row+4)
        for expected in (4,6,0,2):
            tap(7);assert c.byte(0xff88+row)==expected
        for expected in (0,6,4,2):
            tap(6);assert c.byte(0xff88+row)==expected
        vram=big(chunks()[3])
        for t,letter in enumerate('MDEN'):
            word=struct.unpack_from('>H',vram,0xc63e+row*0x80+t*4)[0]
            assert word==ord(letter)-32+(0x6000 if t==1 else 0x4000),('Menu glyph',row,t,hex(word))
    c.save_frame('bbz-times-select-'+region+'.png')
    results=[];reference_rom=(REF/'out/chaotix.32x').read_bytes()
    reference,frames,_=original_frames(zone=True)
    for level in range(1,6):
        for time in range(0,8,2):
            if results:
                c.run(480) # Let the results handoff finish loading the following act.
                menu()
            c.word(0xa820,level+3)
            for _ in range(((time-c.byte(0xff87+level))&6)//2):tap(7)
            tap(3);c.run(480)
            assert (c.word(0xfe10),c.word(0xff86))==(0x1ff+level,time)
            assert c.byte(0xd005)==2 and c.byte(0xf600)==12
            name=TIMES[time//2]
            stem='bbz'+str(level)+('' if time==2 else '-'+name.lower())
            expected=(ROOT/f'objpos/{stem}.bin').read_bytes()
            ptr=long(address('v_opl_data')&65535)
            rom=(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()
            assert rom[ptr:ptr+len(expected)]==expected,('Wrong object list',level,time,hex(ptr))
            path=f'palette/Botanic Base{(" "+str(level)) if level>1 or time!=2 else ""} {name}.bin'
            native=(ROOT/path).read_bytes()
            if hybrid:
                assert bytes(c.byte(0xfb00+i) for i in range(128) if i not in range(0x1a,0x20))==bytes(v for i,v in enumerate(native) if i not in range(0x1a,0x20)),('Terrain colors',level,time,[(i,hex(c.word(0xfb00+i)),native[i:i+2].hex()) for i in range(0,128,2) if c.word(0xfb00+i)!=int.from_bytes(native[i:i+2],'big')])
            # The retry path must retain the selected time and reset placements.
            c.word(0xfe02,1);c.run(480);assert c.word(0xff86)==time
            c.save_frame(f'bbz-{level}-{name.lower()}-{region}.png')
            if hybrid:
                # Keep the fixed bank and compare rendered original stage colors.
                apply_source_colors(reference,level,time)
                c.byte(0xf744,1)
                for a in (0xd000,0xd4a0):long(a,symbol('TTZ_Return'));c.byte(a+0x22,0)
                for a in (0xd4ea,*range(0xd940,0xf500,0x4a)):blank(a)
                obj=0xd940;c.run(8)
                count=0
                for frame in (0,8,10):
                    blank(obj);long(obj,symbol('DisplaySprite'));long(obj+12,symbol('Map_BBZObjects'))
                    c.byte(obj+4,0x44);c.byte(obj+7,80);c.word(obj+8,0x180);c.byte(obj+0x22,frame)
                    c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112);c.run(8)
                    image=pixels(c)
                    for pix,dx,dy in frames[frame]:
                        for (x,y),v in pix.items():
                            if not v:continue
                            r,g,b=reference['palette'][v]
                            rgb=((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
                            assert image[112+y+dy][160+x+dx]==rgb,('32X time pixel',level,time,frame,x,y)
                            count+=1
                # A live gate tests both subtype permissions and the chosen time.
                for subtype in (0,1):
                    blank(obj);long(obj,symbol('BBZGate'));c.byte(obj+0x2c,subtype)
                    c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+70)
                    c.word(0xd010,c.word(obj+16));c.word(0xd014,c.word(obj+20)+40)
                    c.run(12)
                    assert c.byte(obj+0x22)==(7 if subtype==(time//2&1) else 0),('Gate',level,time,subtype)
                # Time does not change the source raster script or terrain bank.
                by=c.word(0xf70c);cx=c.word(0xf700)
                assert [c.word(0xcc02+i*4) for i in range(224)]==source_raster(reference_rom,level,cx,by)
            # Normal results preserve the time when advancing to the next level.
            c.byte(0xfe30,0);obj=0xd000+23*0x4a;blank(obj)
            long(obj,symbol('GotThroughCard'));c.byte(obj+5,10);c.run(520)
            if level<5:
                assert c.word(0xfe10)==0x200+level and c.word(0xff86)==time
            else:assert c.byte(0xf600)==4
            results.append(dict(level=level,time=name,original_color_pixels=count if hybrid else 0))
            print('Checked',level,name,flush=True)
    report=dict(region=region,hybrid=hybrid,menu_wrap_and_highlight=True,default_day=True,
                variants=results,retry_and_progression=True)
    (ROOT/f'32x/generated/test-bbz-times-{region}-{"32x" if hybrid else "md"}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto','md' not in sys.argv)),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
