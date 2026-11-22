"""Observe one native phase at actual HV counters without save-state timing."""
import json,os,sys,traceback,struct,subprocess
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from probe_boss_pipeline_phase_hv import patch
from test_32x_sonic import address

ROOT=Path(__file__).resolve().parents[1]

def actor_patch(image,slot):
    image=bytearray(image);base=0x95000;begin=address('ExecuteObjects')
    assert image[base:base+512]==b'\xff'*512
    at=image.index(bytes.fromhex('22404e91'),begin,begin+128)
    def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
    stem=ROOT/f'TEMPfolder/boss-actor-phase-{os.getpid()}'
    stem.with_suffix('.asm').write_text(f''' org ${base:X}
 move.w sr,-(sp)
 cmpa.l #${0xffffd000+slot*74:X},a0
 beq.s measured
 move.w (sp)+,ccr
 movea.l d0,a1
 jmp (a1)
measured:
 move.w (sp)+,ccr
{stamp(0)} movea.l d0,a1
 jsr (a1)
{stamp(4)} rts
''')
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    code=stem.with_suffix('.bin').read_bytes();image[base:base+len(code)]=code
    image[at:at+4]=bytes.fromhex('4eb8f5c0')
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return bytes(image)

def main(encounter,label):
    original=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
    if os.environ.get('BOSS_PROFILE_SKIP_QUEUE')=='1':
        diagnostic=bytearray(original);at=address('CB_Queue');diagnostic[at:at+2]=bytes.fromhex('4e75');original=bytes(diagnostic)
    slot=int(os.environ['BOSS_PROFILE_ACTOR_SLOT'])if'BOSS_PROFILE_ACTOR_SLOT'in os.environ else None
    image=actor_patch(original,slot)if slot is not None else patch(original,label);em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720)
    if slot is not None:
        for i,b in enumerate(struct.pack('>HI',0x4ef9,0x95000)):c.byte(0xf5c0+i,b)
    c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    cold_entry=os.environ.get('BOSS_PROFILE_COLD_ENTRY')=='1'
    if cold_entry:c.word(0xf5ac,2)
    request_stage(c,(0x504,0x204,0x304,0x404,0x604,0x800,0x800)[encounter-1],encounter=encounter)
    for _ in range(600):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    fifo=os.environ.get('BOSS_PROFILE_FIFO')=='1'
    c.word(0x7bd0,not fifo);c.word(0x7bda,int(fifo));c.word(0x7b80,2)
    if encounter==3:c.byte(0x7d7a,1)
    if encounter==5:c.byte(0x7d7c,1)
    if encounter==7:c.byte(0x7d7b,1)
    main_capture=os.environ.get('BOSS_PROFILE_MAIN_CAPTURE')=='1'
    if main_capture:
        address('CBMD_MainCapture')
        c.byte(0x7d79,1)
    for _ in range(480):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    assert c.word(0x7b82)==2 and not c.word(0x7bac)
    rows=[];last=None
    ring_bursts=0;peak_rings=0
    ring=address('RingLoss')
    slots=range(0xd940,0xf500,74)
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    for frame in range(300):
        if os.environ.get('BOSS_PROFILE_RING_BURST')=='1' and frame%300==0:
            a=next(a for a in slots if not ptr(a))
            for i in range(74):c.byte(a+i,0)
            c.word(a,ring>>16);c.word(a+2,ring)
            c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24)
            c.word(0xfe20,99);ring_bursts+=1
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        peak_rings=max(peak_rings,sum(ptr(a)==ring for a in slots))
        values=tuple(c.word(0x7ff0+i*2)for i in range(4))
        if values!=last:
            rows.append(dict(video_frame=frame,simulation=c.word(0xfe04),queue_count=c.word(0xf590),before_vblank=values[0],before_hv=hex(values[1]),after_vblank=values[2],after_hv=hex(values[3])))
            last=values
    omitted=os.environ.get('BOSS_PROFILE_SKIP_QUEUE')=='1'
    report=dict(encounter=encounter,label=label,rom=os.environ['ENGINE_TEST_ROM'],state_saves=0,cold_entry=cold_entry,main_capture=main_capture,ring_loss_bursts=ring_bursts,peak_ring_actors=peak_rings,render_queue_omitted_for_diagnosis=omitted,phase_samples=rows,performance_acceptance=False)
    (ROOT/f'32x/generated/probe-native-phase-{encounter}-{label}{"-skip-queue"if omitted else""}{"-maincapture"if main_capture else""}{"-rings"if ring_bursts else""}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(encounter=encounter,label=label,samples=len(rows),first=rows[:12])),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),sys.argv[2]);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
