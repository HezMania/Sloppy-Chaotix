"""Execute native capture bounds against canaries and exact owned payload bytes.

Controlled CPU callbacks isolate memory safety; this is not a timing test.
"""
import ctypes as C
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
from boss_md_abi import md_stream_offset
address=lru_cache(None)(address)
ROOT=Path(__file__).resolve().parents[1]

def main():
    image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
    c.dll.retro_serialize_size.restype=C.c_size_t
    size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
    c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
    def save():
        assert c.dll.retro_serialize(buf,size)
        return bytes(buf.raw)
    def restore(raw):assert c.dll.retro_unserialize(C.create_string_buffer(raw),size)
    def mem(a,n):return bytes(c.byte(a+i)for i in range(n))
    stream=md_stream_offset();maximum=0x1200-stream-8
    initial=save();payload=bytes((i*73+19)&255 for i in range(maximum+2));rows=[]
    cases=(('empty',0,False,False,stream+8),('exact',maximum,False,False,0x1200),('too-large',maximum+2,False,True,stream),('word-wrap',0xfffe,False,True,stream),('exact-then-empty',maximum,True,True,0x1200))
    for pointer,(name,length,extra,error,used) in ((pointer,case)for pointer in(0x00ff3c00,0xffff3c00)for case in cases):
        restore(initial)
        for i,b in enumerate(payload):c.byte(0x1000+i,b)
        for i in range(0x1200):c.byte(0x3c00+i,0xa5)
        c.word(0x3bfe,0x6996);c.word(0x4e00,0x9669)
        expected_latch=c.word(0xf640)
        stem=ROOT/f'TEMPfolder/boss-md-bounds-{os.getpid()}'
        source=f''' org $FF7E00
 move.w #$2700,sr
 lea (${pointer:X}).l,a0
 jsr (${address('BP_MD_Begin'):X}).l
 lea ($FF1000).l,a0
 move.w #{length},d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr (${address('CBMD_Capture'):X}).l
'''
        if extra:source+=f' moveq #0,d1\n jsr (${address("CBMD_Capture"):X}).l\n'
        source+=f''' jsr (${address('BP_MD_End'):X}).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
'''
        stem.with_suffix('.asm').write_text(source)
        result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
        assert not result.returncode,result.stdout+result.stderr
        code=stem.with_suffix('.bin').read_bytes();assert len(code)<0xfc
        for i,b in enumerate(code):c.byte(0x7e00+i,b)
        c.word(0x7efc,0)
        raw=bytearray(save());p=12
        while p+5<len(raw):
            kind,n=struct.unpack_from('<BI',raw,p);p+=5
            if kind==1:
                struct.pack_into('<I',raw,p+64,0xff7e00);struct.pack_into('<I',raw,p+68,0x2700);break
            p+=n
        else:raise AssertionError('Missing native CPU')
        restore(bytes(raw))
        for _ in range(8):
            c.run(1)
            if c.word(0x7efc):break
        assert c.word(0x7efc)==1,('Callback stalled',name)
        assert c.word(0x3bfe)==0x6996 and c.word(0x4e00)==0x9669,('Capture crossed owned slot',name)
        assert c.word(0x3c0c)==used,(name,'Used size',c.word(0x3c0c),used)
        assert bool(c.word(0x7d18))==error,(name,'Sticky overflow',c.word(0x7d18))
        assert c.word(0x3c12)==0 and c.word(0x3c14)==expected_latch,(name,'DMA-owned header literals')
        for off in range(0x40):
            if off not in(0x0c,0x0d,0x12,0x13,0x14,0x15):assert c.byte(0x3c00+off)==0xa5,(name,'Lifecycle header changed',off)
        assert mem(0x3c40,stream-64)==bytes([0xa5])*(stream-64),(name,'MD capture overwrote immutable GPU prefix')
        if length<=maximum:
            assert mem(0x3c00+stream,8)==struct.pack('>HHI',length,2,0x40000000)
            assert mem(0x3c00+stream+8,length)==payload[:length],(name,'Owned payload bytes changed')
        else:assert mem(0x3c00+stream,0x1200-stream)==bytes([0xa5])*(0x1200-stream),'Rejected record partially wrote payload'
        rows.append(dict(case=name,slot_pointer_alias=hex(pointer),used_bytes=used,sticky_overflow=error,canaries_and_owned_payload_exact=True))
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),cases=rows,actual_native_capture=True,performance_verified=False)
    (ROOT/'32x/generated/test-boss-md-slot-bounds.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)

if __name__=='__main__':
    try:main();sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
