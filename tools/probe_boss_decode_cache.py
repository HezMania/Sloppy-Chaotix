"""In-memory SH2 decode-allocation histogram; diagnostic, never a timing pass."""
import ctypes as C, hashlib, json, os, re, struct, subprocess, sys
from pathlib import Path
import test_sound as em
from test_ring_loss import RenderState

ROOT=Path(__file__).resolve().parents[1]

def main(encounter):
    image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
    listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
    target=label('SSZCacheAllocate');stem=ROOT/f'TEMPfolder/decode-cache-{encounter}-{os.getpid()}'
    code=f''' org $0603F620
 mov.l r1,@-r15
 mov.l r5,@-r15
 mov.l r6,@-r15
 mov.l #$2603F200,r1
 mov.l @r1,r0
 add #1,r0
 mov.l r0,@r1
 add #16,r1
 mov #64,r6
search:
 mov.l @r1,r0
 tst r0,r0
 bt empty
 cmp/eq r9,r0
 bt found
 add #16,r1
 dt r6
 bf search
 bra done
 nop
empty:
 mov.l r9,@r1
 mov.l r2,@(4,r1)
 mov.l #{label('SSZCacheFirstBytes'):08X},r5
 mov.l @r5,r0
 mov.l r0,@(12,r1)
found:
 mov.l @(8,r1),r0
 add #1,r0
 mov.l r0,@(8,r1)
done:
 mov.l @r15+,r6
 mov.l @r15+,r5
 mov.l @r15+,r1
 mov.l #{label('SSZCachedCount'):08X},r5
 mov r10,r0
 add #1,r0
 mov.l r0,@r5
 shll2 r10
 shll r10
 mov.l #${target+12:08X},r0
 jmp @r0
 nop
 lits
'''.replace(f"#{label('SSZCacheFirstBytes'):08X}",f"#${label('SSZCacheFirstBytes'):08X}").replace(f"#{label('SSZCachedCount'):08X}",f"#${label('SSZCachedCount'):08X}")
    jump=stem.with_name(stem.name+'-jump')
    jump.with_suffix('.asm').write_text(f' org ${target:X}\n mov.l #$0603F620,r0\n jmp @r0\n nop\n lits\n')
    stem.with_suffix('.asm').write_text(code)
    for file in(stem,jump):
        result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(file.with_suffix('.asm').relative_to(ROOT))+','+str(file.with_suffix('.bin').relative_to(ROOT))],cwd=ROOT,capture_output=True)
        assert result.returncode==0,result.stdout+result.stderr
    assert len(stem.with_suffix('.bin').read_bytes())<=224
    assert len(jump.with_suffix('.bin').read_bytes()) in (10,12)
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
    c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,1);c.byte(0xffcd,0);c.word(0xff00,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.byte(0xff8d,encounter);c.word(0xfe10,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1]);c.word(0xfe02,1)
    live=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if live==120:break
    assert live==120
    state=RenderState(c);state.sample();data=bytearray(state.buffer.raw);at=12
    while at+5<len(data):
        kind,length=struct.unpack_from('<BI',data,at);at+=5
        if kind==36:break
        at+=length
    else:raise AssertionError('No SH2 RAM')
    for where,blob in((0x3f200,bytes(1040)),(0x3f620,stem.with_suffix('.bin').read_bytes()),(target-0x06000000,jump.with_suffix('.bin').read_bytes())):
        for i,v in enumerate(blob):data[at+((where+i)^1)]=v
    c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t]
    assert c.dll.retro_unserialize(C.create_string_buffer(bytes(data)),len(data))
    for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    state.sample();data=state.buffer.raw;at=12
    while at+5<len(data):
        kind,length=struct.unpack_from('<BI',data,at);at+=5
        if kind==36:break
        at+=length
    chunk=data[at:at+length];ram=bytearray(len(chunk));ram[::2]=chunk[1::2];ram[1::2]=chunk[::2]
    rows=[]
    for i in range(64):
        source,size,count,first=struct.unpack_from('>4I',ram,0x3f210+i*16)
        if source:rows.append(dict(source=hex(source),decoded_bytes=size,allocations=count,first_span_bytes=first))
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,allocation_calls=struct.unpack_from('>I',ram,0x3f200)[0],poses=sorted(rows,key=lambda r:-r['allocations']),diagnostic_not_timing_acceptance=True)
    (ROOT/f'TEMPfolder/boss-decode-cache-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
