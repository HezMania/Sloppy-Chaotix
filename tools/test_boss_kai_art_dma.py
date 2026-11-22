"""Verify Kai's transition-only KOS/RAM DMA uploads every original atlas word."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]

def main():
    image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff00,0);c.byte(0xffcd,0);c.byte(0xff8d,7);c.word(0xfe10,0x800);c.word(0xfe02,1)
    loading=False
    for frame in range(1200):
        c.word(0xd034,127);c.run(1)
        loading|=c.byte(0xf600)==0x8c
        if loading and c.byte(0xf600)==12 and c.byte(0xd005)==2:break
    else:raise AssertionError('Kai transition did not reach gameplay')
    c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
    assert c.dll.retro_serialize(buffer,size)
    raw=buffer.raw;at=12
    while at+5<len(raw):
        kind,length=struct.unpack_from('<BI',raw,at);at+=5
        if kind==3:vram=raw[at:at+length];break
        at+=length
    else:raise AssertionError('Missing Mega Drive VRAM')
    expected=(ROOT/'artunc/Chaotix Boss Arenas/Kai Art.bin').read_bytes()
    actual=bytearray(len(expected));actual[::2]=vram[1:len(expected):2];actual[1::2]=vram[:len(expected):2]
    assert actual==expected,('Kai DMA changed native atlas',next(i for i,(a,b)in enumerate(zip(actual,expected))if a!=b))
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),transition_frames=frame+1,
        atlas_bytes=len(expected),all_vram_words_exact=True,scope='Transition artwork resource check; no gameplay or NTSC presentation claim')
    (ROOT/'32x/generated/test-kai-art-dma.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':
    main();sys.stdout.flush();os._exit(0)
