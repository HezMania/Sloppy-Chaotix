"""Observe one native phase at actual HV counters without save-state timing."""
import json,os,sys,traceback,struct,subprocess
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
from probe_boss_pipeline_phase_hv import patch
from test_32x_sonic import address,rom_bytes,patch_rom,diagnostic_rom_address

ROOT=Path(__file__).resolve().parents[1]

def actor_patch(image,slot,bounded=False,routine=None):
    image=bytearray(image);base=diagnostic_rom_address(offset=0x400,size=512,legacy=0x95000);begin=address('CB_ExecuteObjectsBounded' if bounded else 'ExecuteObjects')
    assert rom_bytes(image,base,512)==b'\xff'*512
    end=begin+256 if bounded else begin+128
    sites=[at for at in range(begin,end,2) if rom_bytes(image,at,4)==bytes.fromhex('22404e91')]
    if bounded:assert len(sites)==4,sites
    else:sites=sites[:1]
    assert sites,'No actor callback sites found'
    def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
    match=f' cmpi.l #${address(routine):X},(a0)' if routine else f' cmpa.l #${0xffffd000+slot*74:X},a0'
    stem=ROOT/f'TEMPfolder/boss-actor-phase-{os.getpid()}'
    stem.with_suffix('.asm').write_text(f''' org ${base:X}
 move.w sr,-(sp)
{match}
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
    code=stem.with_suffix('.bin').read_bytes();assert len(code)<=512;patch_rom(image,base,code)
    for at in sites:patch_rom(image,at,bytes.fromhex('4eb8f5c0'))
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return bytes(image)

def main(encounter,label):
    original=Path(os.environ['ENGINE_TEST_ROM']).read_bytes()
    if os.environ.get('BOSS_PROFILE_SKIP_QUEUE')=='1':
        diagnostic=bytearray(original);at=address('CB_Queue');patch_rom(diagnostic,at,bytes.fromhex('4e75'));original=bytes(diagnostic)
    routine=os.environ.get('BOSS_PROFILE_ACTOR_ROUTINE')
    slot=int(os.environ['BOSS_PROFILE_ACTOR_SLOT'])if'BOSS_PROFILE_ACTOR_SLOT'in os.environ else (0 if routine else None)
    image=actor_patch(original,slot,bounded=encounter>=2,routine=routine)if slot is not None else patch(original,label);em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720)
    if slot is not None:
        for i,b in enumerate(struct.pack('>HI',0x4ef9,diagnostic_rom_address(offset=0x400,size=512,legacy=0x95000))):c.byte(0xf5c0+i,b)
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
    # Cold entry can rebuild scene work. Reinstall the diagnostic trampoline
    # only after entry has settled, before the measured callbacks begin.
    if slot is not None:
        for i,b in enumerate(struct.pack('>HI',0x4ef9,diagnostic_rom_address(offset=0x400,size=512,legacy=0x95000))):c.byte(0xf5c0+i,b)
    def actor_inventory():
        result=[]
        for index in range(32,128):
            a=0xd000+index*74;callback=c.word(a)<<16|c.word(a+2)
            if callback:result.append(dict(slot=index,address=hex(a),callback=hex(callback),kind=hex(c.word(a+14)),source_class=hex(c.word(a+8+0x24)),XY=[c.word(a+16),c.word(a+20)]))
        return result
    inventory_before=actor_inventory()
    atomic=os.environ.get('BOSS_PROFILE_ATOMIC')=='1'
    assert not atomic or slot is None,'Atomic phase publication is for routine-call measurements'
    rows=[];last=None
    ring_bursts=0;peak_rings=0
    ring=address('RingLoss')
    slots=range(0xd940,0xf500,74)
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    profile_frames=int(os.environ.get('BOSS_PROFILE_FRAMES','300'))
    assert profile_frames>0
    for frame in range(profile_frames):
        if os.environ.get('BOSS_PROFILE_RING_BURST')=='1' and frame%300==0:
            a=next(a for a in slots if not ptr(a))
            for i in range(74):c.byte(a+i,0)
            c.word(a,ring>>16);c.word(a+2,ring)
            c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24)
            c.word(0xfe20,99);ring_bursts+=1
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        peak_rings=max(peak_rings,sum(ptr(a)==ring for a in slots))
        sample_base=0x7fa0+c.word(0x7fc0) if atomic else 0x7ff0
        values=tuple(c.word(sample_base+i*2)for i in range(4))
        if values!=last:
            rows.append(dict(video_frame=frame,simulation=c.word(0xfe04),queue_count=c.word(0xf590),before_vblank=values[0],before_hv=hex(values[1]),after_vblank=values[2],after_hv=hex(values[3])))
            last=values
    if slot is not None:assert any(r['before_hv']!='0x0' or r['after_hv']!='0x0' for r in rows),'Selected actor callback was never measured'
    omitted=os.environ.get('BOSS_PROFILE_SKIP_QUEUE')=='1'
    report=dict(encounter=encounter,label=label,rom=os.environ['ENGINE_TEST_ROM'],video_frames=profile_frames,state_saves=0,cold_entry=cold_entry,main_capture=main_capture,ring_loss_bursts=ring_bursts,peak_ring_actors=peak_rings,atomic_completed_phase_publication=atomic,render_queue_omitted_for_diagnosis=omitted,phase_samples=rows,actor_inventory_before=inventory_before,actor_inventory_after=actor_inventory(),performance_acceptance=False)
    (ROOT/f'32x/generated/probe-native-phase-{encounter}-{label}{"-skip-queue"if omitted else""}{"-maincapture"if main_capture else""}{"-rings"if ring_bursts else""}{"-atomic"if atomic else""}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(encounter=encounter,label=label,samples=len(rows),first=rows[:12])),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),sys.argv[2]);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
