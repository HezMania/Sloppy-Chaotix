"""Check actual shared SH2 masked-pixel writes in an isolated console snapshot.

Only the loop's exit is redirected to an idle return. Both production CPUs and
the native publisher are frozen; this is pixel/pointer evidence, not timing.
"""
import ctypes as C,hashlib,itertools,json,os,re,struct,sys
from pathlib import Path
import test_sound as em
from test_stage_mask_sh2 import chunks
ROOT=Path(__file__).resolve().parents[1]

def main():
    rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=rom.read_bytes
    text=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    def addr(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xfe10,0x302);c.word(0xfe02,1);c.run(480);c.word(0xa3f0,0x60fe)
    c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
    assert c.dll.retro_serialize(buf,size);initial=buf.raw;parts=chunks(initial)
    cases=0
    for width,direction,mask,pattern in itertools.product((1,2,7,8,15,16),(1,-1),(0,0xffffffff,0xaaaaaaaa,0x7fff0000),(0,1)):
        state=bytearray(initial);struct.pack_into('<I',state,81,0xffffa3f0);struct.pack_into('<I',state,85,0x2700)
        pos,n=parts[36];raw=state[pos:pos+n];ram=bytearray(n);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
        ram[0x3fc00:0x3fc04]=bytes.fromhex('affe0009')
        exit_at=addr('ObjectSpanDone')&0x3ffff;ram[exit_at:exit_at+4]=bytes.fromhex('000b0009')
        pixels=bytes((0 if i%3==0 else 9+i)if pattern else 0 for i in range(width))
        ram[0x3f800:0x3f800+width]=pixels
        raw=bytearray(n);raw[::2]=ram[1::2];raw[1::2]=ram[::2];state[pos:pos+n]=raw
        for kind in(26,29):
            pos,_=parts[kind];struct.pack_into('<I',state,pos+64,0x0603fc00)
        pos,_=parts[26]
        source=0x0603f800+(width-1 if direction<0 else 0)
        for reg,value in((4,mask),(5,width),(7,0),(8,0x24020200),(10,direction&0xffffffff),(11,source),(13,0),(15,0x0603fa00)):
            struct.pack_into('<I',state,pos+reg*4,value)
        struct.pack_into('<I',state,pos+64,addr('ObjectPixel'));struct.pack_into('<I',state,pos+72,0x0603fc00)
        pos,n=parts[37];framebuffer=bytearray(n)
        framebuffer[512:512+width]=bytes([0x5a])*width;framebuffer[131072+512:131072+512+width]=bytes([0x5a])*width
        raw=bytearray(n);raw[::2]=framebuffer[1::2];raw[1::2]=framebuffer[::2];state[pos:pos+n]=raw
        assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size)
        c.run(2);assert c.dll.retro_serialize(buf,size);after=buf.raw
        pos,n=parts[37];raw=after[pos:pos+n];framebuffer=bytearray(n);framebuffer[::2]=raw[1::2];framebuffer[1::2]=raw[::2]
        expected=bytes(value if value and not(mask&(1<<(31-i)))else 0x5a for i,value in enumerate(pixels[::direction]))
        banks=[bytes(framebuffer[bank*131072+512:bank*131072+512+width])for bank in range(2)]
        assert expected in banks,(width,direction,hex(mask),pattern,banks,expected)
        pos,_=parts[26];assert struct.unpack_from('<I',after,pos+11*4)[0]==source+direction*width
        cases+=1
    report=dict(rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),actual_sh2_masked_pixel_cases=cases,
        masked_and_transparent_pixels_preserved=True,source_pointer_advancement_exact=True,scope='Isolated pixel-loop checks; no gameplay/timing claim')
    (ROOT/'32x/generated/test-object-mask-pixel-loop.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':main();sys.stdout.flush();os._exit(0)
