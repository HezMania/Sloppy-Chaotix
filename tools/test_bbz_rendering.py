"""Live streamed tile words, parallax and resident animation masks in every act."""
import ctypes as C,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
from test_terrain import plane
ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    core.dll.retro_serialize_size.restype=C.c_size_t
    size=core.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
    listing=(ROOT/'32x/generated/sh2.lst').read_text()
    def symbol(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
    def snapshot():
        assert core.dll.retro_serialize(buffer,size)
        p=12;result={}
        while p+5<size:
            kind,length=struct.unpack_from('<BI',buffer.raw,p);p+=5
            if kind==38:result[kind]=buffer.raw[p:p+length]
            if kind in (3,36):
                source=buffer.raw[p:p+length];data=bytearray(length)
                data[::2]=source[1::2];data[1::2]=source[::2];result[kind]=data
            p+=length
        return result
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    shifts=json.loads((ROOT/'artunc/BBZ Scenery/source-report.json').read_text())['parallax_shifts']
    checked=masks=0
    for act in range(5):
        core.word(0xfe10,0x200+act);core.word(0xfe02,1);core.run(480)
        long(0xd000,address('DisplaySprite'));long(0xd000+16*0x4a,0)
        zone='BBZ'+(str(act+1) if act else '')
        blocks=(ROOT/f'map16/{zone}.bin').read_bytes();chunks=(ROOT/f'map128/{zone}.bin').read_bytes()
        layouts=[plane((ROOT/f'levels/bbz{act+1}.bin').read_bytes(),bg) for bg in (False,True)]
        for x,y in ((0x200,0x600),(0x400,0x400),(0x600,0x700)):
            core.word(0xd010,x+160);core.word(0xd014,y+96);core.run(100)
            assert core.byte(0xf600)==12
            cx,cy=core.word(0xff10),core.word(0xff14)
            offset,num,den=(0xa0,3,32) if act==0 else (0xa0,12,75) if act==1 else (0x160,12,89)
            by=min(384,max(0,cy-offset)*num//den)
            assert core.word(0xff1c)==by,(act,cy,by,core.word(0xff1c))
            for line in range(224):
                shift=shifts[(by+line)//8]
                assert core.word(0xcc02+line*4)==(0 if shift==16 else (((80,80,48,128,48)[act]-cx)>>shift)&65535)
            state=snapshot();vram=state[3];ram=state[36]
            for bg,(base,px,py,width) in enumerate(((0xc000,cx,cy,40),(0xe000,0,by,64))):
                layout=layouts[bg]
                for ty in range(py//8,py//8+28):
                    for tx in range(px//8,px//8+width):
                        chunk=layout[ty//16][tx//16%len(layout[0])]
                        word=struct.unpack_from('>H',chunks,chunk*128+((ty//2&7)*8+(tx//2&7))*2)[0]
                        sx=(tx&1)^(bool(word&0x400));sy=(ty&1)^(bool(word&0x800))
                        expected=struct.unpack_from('>H',blocks,(word&1023)*8+(sy*2+sx)*2)[0]^((word&0xc00)<<1)
                        actual=struct.unpack_from('>H',vram,base+(ty&31)*128+(tx&63)*2)[0]
                        assert actual==expected,('Streamed tile',region,act,bg,cx,cy,tx,ty,hex(actual),hex(expected))
                        checked+=1
            pointer=struct.unpack_from('>I',ram,symbol('StageAnimationPatches'))[0]&0x3ffff
            pose=struct.unpack_from('>I',ram,symbol('StageAnimationState'))[0]
            count=struct.unpack_from('>I',ram,pointer)[0]
            for n in range(count):
                record=pointer+4+n*104;destination,shift=struct.unpack_from('>II',ram,record)
                source=record+8+((pose>>shift)&3)*32;target=symbol('StageMaskSpace')+destination
                assert ram[target:target+32]==ram[source:source+32],('Animated visibility',act,n)
                masks+=1
    # Cycle the live hardware palette and ensure unrelated equal-red colors stay put.
    core.byte(0xf744,1)
    for slot in range(32,128):
        a=0xd000+slot*0x4a
        for i in range(0x4a):core.byte(a+i,0)
    core.word(0xf76e,core.word(0xf700)&0xff80)
    core.word(address('v_bbz_opl_y')&65535,core.word(0xf704)&0xff80)
    core.run(3)
    binary=(ROOT/'32x/generated/sh2.bin').read_bytes()
    indices=struct.unpack_from('>4H',binary,symbol('BBZLiftColorIndices'))
    colors=struct.unpack_from('>32H',binary,symbol('BBZLiftColors'))
    baseline=None
    for pose in range(8):
        core.byte(0xf563,pose);core.run(4)
        cram=snapshot()[38]
        for n,index in enumerate(indices):
            assert struct.unpack_from('<H',cram,index)[0]==colors[pose*4+n],('Lift palette',pose,n)
        if baseline is None:baseline=cram
        else:
            for index in range(0,512,2):
                if index not in indices:assert cram[index:index+2]==baseline[index:index+2],('Lift changed another color',pose,index)
    return dict(levels=5,streamed_tile_words=checked,original_parallax=True,resident_animated_masks=masks,lift_palette_phases=8,unrelated_colors_preserved=True)

if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
