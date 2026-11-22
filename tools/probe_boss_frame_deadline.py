"""Count the existing deadline predicate's exact outcomes in an in-memory probe.

The predicate is preserved. This is diagnostic data, never a timing pass.
"""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1]

def main(encounter):
    image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
    shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
    target=int(re.search(r'^([0-9A-F]+)[^\n]*\bFrameStillCurrent:',shared,re.M)[1],16)
    def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',shared,re.M)[1],16)
    # Independent encounter probes may run together; their injected code uses
    # bank-specific entry addresses and must never share assembler files.
    stem=ROOT/f'TEMPfolder/boss-deadline-probe-{encounter}-{os.getpid()}'
    stem.with_suffix('.asm').write_text(''' org $0603F300
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l #$2603F200,r2
 mov.l @r2,r0
 add #1,r0
 mov.l r0,@r2
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(36,r2)
 mov.l @(32,r2),r3
 sub r3,r0
 extu.b r0,r0
 mov.l @(40,r2),r3
 add r0,r3
 mov.l r3,@(40,r2)
 mov.l @(44,r2),r3
 cmp/hi r3,r0
 bf maxready
 mov.l r0,@(44,r2)
maxready:
 mov.l @(48,r2),r3
 cmp/hi r0,r3
 bf minready
 mov.l r0,@(48,r2)
minready:
 mov.l r14,@(16,r2)
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l r0,@(20,r2)
 cmp/eq r14,r0
 bt equal
 mov.w #$4000,r1
 xor r1,r0
 cmp/eq r14,r0
 bf different
 mov.l #$2000410A,r1
 mov.b @r1,r0
 mov.l r0,@(24,r2)
 tst #$80,r0
 bt consumed
 mov.l @(8,r2),r0
 add #1,r0
 mov.l r0,@(8,r2)
 bra current
 nop
equal:
 mov.l @(4,r2),r0
 add #1,r0
 mov.l r0,@(4,r2)
current:
 mov #1,r0
 bra done
 nop
consumed:
 mov.l @(12,r2),r0
 add #1,r0
 mov.l r0,@(12,r2)
 bra obsolete
 nop
different:
 mov.l @(28,r2),r0
 add #1,r0
 mov.l r0,@(28,r2)
obsolete:
 mov #0,r0
done:
 mov.l @r15+,r3
 mov.l @r15+,r2
 rts
 nop
 lits
''')
    jump=stem.with_name(stem.name+'-jump');jump.with_suffix('.asm').write_text(f' org ${target:X}\n mov.l #$0603F300,r0\n jmp @r0\n nop\n lits\n')
    camera=stem.with_name(stem.name+'-camera');camera.with_suffix('.asm').write_text(f''' org $0603F400
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F220,r1
 mov.l r0,@r1
 mov.l #${label('CameraOffset'):X},r1
 mov.l r8,@r1
 mov.l r9,@(4,r1)
 mov.l #${label('PrepareBuffer'):X},r0
 jsr @r0
 nop
 mov.l #${label('ObjectBank')+0x20000000:X},r1
 mov.l #${label('CameraReady')+12:X},r0
 jmp @r0
 nop
 lits
''')
    camerajump=stem.with_name(stem.name+'-camera-jump');camerajump.with_suffix('.asm').write_text(f" org ${label('CameraReady'):X}\n mov.l #$0603F400,r0\n jmp @r0\n nop\n lits\n")
    for file in(stem,jump,camera,camerajump):
        p=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(file.with_suffix('.asm').relative_to(ROOT))+','+str(file.with_suffix('.bin').relative_to(ROOT))],cwd=ROOT,capture_output=True)
        assert p.returncode==0,p.stdout+p.stderr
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
    rawram=data[at:at+length];ram=bytearray(len(rawram));ram[::2]=rawram[1::2];ram[1::2]=rawram[::2]
    bank=label('BGTexture');clear=bank+struct.unpack_from('>I',ram,bank-0x06000000+60)[0]
    work=stem.with_name(stem.name+'-object-work');work.with_suffix('.asm').write_text(f''' org $0603F500
 sts.l pr,@-r15
 mov.l r3,@-r15
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 add #1,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F240,r2
 tst r3,r3
 bt masterstart
 add #16,r2
masterstart:
 mov.l r0,@r2
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 mov.l #${clear:X},r0
 jsr @r0
 nop
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l @(16,r15),r3
 mov.l #$2603F240,r2
 tst r3,r3
 bt masterend
 add #16,r2
masterend:
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l @r2,r3
 sub r3,r0
 extu.b r0,r0
 mov.l @(4,r2),r3
 add r0,r3
 mov.l r3,@(4,r2)
 mov.l @(8,r2),r3
 add #1,r3
 mov.l r3,@(8,r2)
 mov.l @(12,r2),r3
 cmp/hi r3,r0
 bf workdone
 mov.l r0,@(12,r2)
workdone:
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 add #4,r15
 lds.l @r15+,pr
 rts
 nop
 lits
''')
    p=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(work.with_suffix('.asm').relative_to(ROOT))+','+str(work.with_suffix('.bin').relative_to(ROOT))],cwd=ROOT,capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    assert len(stem.with_suffix('.bin').read_bytes())<=256
    for address_,blob in((0x3f200,bytes(48)+b'\xff'*4+bytes(44)),(0x3f300,stem.with_suffix('.bin').read_bytes()),(target-0x06000000,jump.with_suffix('.bin').read_bytes()),(0x3f400,camera.with_suffix('.bin').read_bytes()),(label('CameraReady')-0x06000000,camerajump.with_suffix('.bin').read_bytes()),(0x3f500,work.with_suffix('.bin').read_bytes()),(bank-0x06000000+60,struct.pack('>I',0x0603f500-bank))):
        for i,value in enumerate(blob):data[at+((address_+i)^1)]=value
    c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t]
    assert c.dll.retro_unserialize(C.create_string_buffer(bytes(data)),len(data))
    first=state.sample()[0];native=c.word(0xfe04)
    for _ in range(600):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    present=state.sample()[0]-first;raw=state.buffer.raw;pos=12
    while pos+5<len(raw):
        kind,length=struct.unpack_from('<BI',raw,pos);pos+=5
        if kind==36:break
        pos+=length
    chunk=raw[pos:pos+length];ram=bytearray(len(chunk));ram[::2]=chunk[1::2];ram[1::2]=chunk[::2]
    values=struct.unpack_from('>8I',ram,0x3f200)
    timer=struct.unpack_from('>5I',ram,0x3f220)
    objects=struct.unpack_from('>8I',ram,0x3f240)
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,frames=600,gameplay_updates=(c.word(0xfe04)-native)&65535,presented_frames=present,
        probe=dict(zip(('calls','equal_current','consumed_during_vblank_accepted','consumed_outside_vblank_rejected','last_frame_command','last_comm_command','last_vdp_low_status','different_command_rejected'),values)),timer=dict(zip(('last_start','last_end','sum_ticks','maximum_ticks','minimum_ticks'),timer)),object_work=dict(master_sum_ticks=objects[1],master_calls=objects[2],master_max_ticks=objects[3],clear_sum_ticks=objects[5],clear_calls=objects[6],clear_max_ticks=objects[7]),predicate_unchanged=True,diagnostic_not_performance_acceptance=True)
    (ROOT/f'TEMPfolder/boss-deadline-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
    assert values[0]>0,'Probe was never executed'

if __name__=='__main__':
    try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
