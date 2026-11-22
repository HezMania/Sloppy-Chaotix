"""In-memory per-CPU scaled-draw duration totals; not timing acceptance."""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys
from pathlib import Path
import test_sound as em
from test_ring_loss import RenderState

ROOT=Path(__file__).resolve().parents[1]
NAMES={2:'bbz',3:'ssz',4:'aa',5:'cttz',6:'final',7:'kai'}

def main(encounter):
    path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image
    shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    def label(text,n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',text,re.M)[1],16)
    archive=path.with_name(path.stem+'-symbols');name=NAMES[encounter]
    report=json.loads((archive/f'boss-{name}-render-source.json').read_text())
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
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
    patches=[(0x3f200,bytes(832))]
    for cpu,offset in enumerate(report['kernel_offsets']):
        private=(archive/f'boss-{name}-kernel-{cpu}.lst').read_text();base=label(shared,'BGTexture')+offset
        target=base+label(private,'EggDrawScaled');top=base+label(private,'EggScaledTop')
        first=bytes(data[at+((target-0x06000000+i)^1)]for i in range(12))
        if first[:2]==bytes.fromhex('50ef'):
            replay=f''' mov.l @(60,r14),r0
 and #3,r0
 mov.l r0,@(60,r14)
 mov.l @(20,r14),r7
 cmp/pz r7
 bf negative_top
 mov.l #${top:08X},r0
 jmp @r0
 nop
negative_top:
 mov.l #${target+12:08X},r0
 jmp @r0
 nop
'''
        elif first[:10]==bytes.fromhex('57e547118900e70050ee'):
            replay=f''' mov.l @(20,r14),r7
 cmp/pz r7
 bt nonnegative_top
 mov #0,r7
nonnegative_top:
 mov.l @(56,r14),r0
 mov.l #${label(private,'BossClipState'):08X},r1
 mov.l #${target+12:08X},r2
 jmp @r2
 nop
'''
        else:raise AssertionError(('Unsupported scaled prelude; do not inject',cpu,first.hex()))
        origin=0x0603f540+cpu*224;header=0x2603f200+cpu*32;histogram=0x2603f240+cpu*384
        stem=ROOT/f'TEMPfolder/scaled-work-{encounter}-{cpu}-{os.getpid()}'
        stem.with_suffix('.asm').write_text(f''' org ${origin:08X}
 mov.l #${header:08X},r1
 mov.l @r15,r0
 mov.l r0,@r1
 mov.l @(8,r1),r0
 tst r0,r0
 bf timer_ready
 mov.l #$FFFFFE80,r0
 mov.w #$A527,r7
 mov.w r7,@r0
timer_ready:
 mov.l #$FFFFFE81,r0
 mov.b @r0,r0
 extu.b r0,r0
 mov.l r0,@(4,r1)
 mov.l #finished,r0
 mov.l r0,@r15
{replay}
finished:
 mov.l r0,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l #${header:08X},r1
 mov.l #$FFFFFE81,r0
 mov.b @r0,r0
 extu.b r0,r0
 mov.l @(4,r1),r2
 sub r2,r0
 extu.b r0,r0
 mov r0,r4
 mov.l @(12,r1),r2
 add r0,r2
 mov.l r2,@(12,r1)
 mov.l @(16,r1),r2
 cmp/hi r2,r0
 bf max_ready
 mov.l r0,@(16,r1)
max_ready:
 mov.l @(8,r1),r0
 add #1,r0
 mov.l r0,@(8,r1)
 mov.l @(44,r14),r2
 shll16 r2
 mov.l @(40,r14),r0
 or r0,r2
 mov.l #${histogram:08X},r1
 mov #32,r3
hist_search:
 mov.l @r1,r0
 cmp/eq r2,r0
 bt hist_found
 tst r0,r0
 bt hist_found
 add #12,r1
 dt r3
 bf hist_search
 bra hist_done
 nop
hist_found:
 mov.l r2,@r1
 mov.l @(4,r1),r0
 add #1,r0
 mov.l r0,@(4,r1)
 mov.l @(8,r1),r0
 add r4,r0
 mov.l r0,@(8,r1)
hist_done:
 mov.l #${header:08X},r1
 mov.l @r1,r1
 lds r1,pr
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r0
 mov #0,r1
 rts
 nop
 lits
''')
        jump=stem.with_name(stem.name+'-jump');jump.with_suffix('.asm').write_text(f' org ${target:X}\n mov.l #${origin:X},r0\n jmp @r0\n nop\n lits\n')
        for file in(stem,jump):
            p=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(file.with_suffix('.asm').relative_to(ROOT))+','+str(file.with_suffix('.bin').relative_to(ROOT))],cwd=ROOT,capture_output=True)
            assert p.returncode==0,p.stdout+p.stderr
        assert len(stem.with_suffix('.bin').read_bytes())<=224
        assert len(jump.with_suffix('.bin').read_bytes()) in(10,12)
        patches.extend(((origin-0x06000000,stem.with_suffix('.bin').read_bytes()),(target-0x06000000,jump.with_suffix('.bin').read_bytes())))
    for where,blob in patches:
        for i,v in enumerate(blob):data[at+((where+i)^1)]=v
    c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];assert c.dll.retro_unserialize(C.create_string_buffer(bytes(data)),len(data))
    for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    state.sample();data=state.buffer.raw;at=12
    while at+5<len(data):
        kind,length=struct.unpack_from('<BI',data,at);at+=5
        if kind==36:break
        at+=length
    chunk=data[at:at+length];ram=bytearray(len(chunk));ram[::2]=chunk[1::2];ram[1::2]=chunk[::2]
    cpus=[]
    for cpu in range(2):
        values=struct.unpack_from('>8I',ram,0x3f200+cpu*32)
        jobs=[]
        for i in range(32):
            key,count,ticks=struct.unpack_from('>3I',ram,0x3f240+cpu*384+i*12)
            if key:jobs.append(dict(width=key>>16,height=key&65535,calls=count,sum_ticks=ticks))
        cpus.append(dict(cpu=cpu,calls=values[2],sum_ticks=values[3],max_ticks=values[4],jobs=sorted(jobs,key=lambda row:-row['sum_ticks'])))
    result=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,cpus=cpus,tick_cycles=8192,slave_includes_ack_wait=True,diagnostic_not_timing_acceptance=True)
    (ROOT/f'TEMPfolder/boss-scaled-work-{encounter}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

if __name__=='__main__':main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
