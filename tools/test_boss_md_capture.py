"""Same-state hardware oracle for native boss VDP capture/replay.

This is a correctness fixture. State saves/loads deliberately isolate two
branches of the same simulation; no performance conclusion is permitted.
The mode control must select legacy (0) or same-frame capture/replay (1),
never the later asynchronous presentation mode.
"""
import ctypes as C
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address,rom_bytes,patch_rom,diagnostic_rom_address,wait_mapped_title
from test_level_entry import request_stage
from boss_md_abi import md_stream_offset
address=lru_cache(None)(address)

ROOT=Path(__file__).resolve().parents[1]
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)

def chunks(raw):
    # PicoDrive state.c:3 VRAM,5 CRAM,6 VSRAM,7 PicoMisc,8 PicoVideo.
    # pico_int.h: PicoVideo begins with the32 hardware register bytes.
    # https://github.com/libretro/picodrive/blob/master/pico/state.c
    # https://github.com/libretro/picodrive/blob/master/pico/pico_int.h
    result={};p=12
    while p+5<len(raw):
        kind,length=struct.unpack_from('<BI',raw,p);p+=5
        if not length:break
        assert p+length<=len(raw),(kind,length)
        result[kind]=raw[p:p+length];p+=length
    return result

def first_differences(left,right):
    return [(hex(i),a,b)for i,(a,b)in enumerate(zip(left,right))if a!=b][:16]

def stream_irq_image(rom):
    """Observe only audited stream call sites; retain their actual uploads."""
    import re
    listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
    def end_rts(name):
        tail=listing.split(name+':',1)[1]
        return int(re.search(r'^([0-9A-F]{8})\s+4E75\b',tail,re.M)[1],16)+2
    ranges=[(address(n),end_rts(n))for n in('World_StreamPackedRow','World_StreamPackedColumn','BBZ_StreamPackedRowNative','BBZ_StreamTileColumnNative','MM_StreamPackedRow','MM_StreamPackedColumn','AA_CaptureFullBackgroundRow','MM_AnimateEarly')]
    calls=[];buses=[]
    targets={address('CBMD_TryVRAM'):'CBMD_TryVRAM'}
    for begin,end in ranges:
        for at in range(begin,end,2):
            if rom_bytes(rom,at,2)==bytes.fromhex('4eb9'):
                target=struct.unpack('>I',rom_bytes(rom,at+2,4))[0]
                if target in targets:calls.append((at,target))
            for value in(0,0x100):
                if rom_bytes(rom,at,8)==struct.pack('>HHI',0x33fc,value,0xa11100):buses.append((at,value))
    calls=sorted(set(calls));buses=sorted(set(buses));assert buses
    hook=diagnostic_rom_address(offset=0x800,size=0x400,legacy=0x95000)
    source=f' org ${hook:X}\n'
    for target,name in targets.items():
        source+=f'''IRQ_{name}:
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 cmpi.b #1,($FF7EFB).l
 bne.w NoIRQ_{name}
 cmpi.w #$4D44,($FF7D00).l
 bne.w NoIRQ_{name}
 tst.b ($FF7D78).l
 beq.w NoIRQ_{name}
 move.w ($FFFFF5AA).l,-(sp)
 move.w ($FFFF7B82).l,-(sp)
 move.w #$4250,($FFFFF5AA).l
 move.w #2,($FFFF7B82).l
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
Before_{name}:move.l (a0)+,(a1)+
 dbf d0,Before_{name}
 pea Returned_{name}(pc)
 move.w #$2700,-(sp)
 jmp (${address('VBlank'):X}).l
Returned_{name}:
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
After_{name}:cmpm.l (a0)+,(a1)+
 beq.s Equal_{name}
 move.w #1,($FF7F72).l
Equal_{name}:dbf d0,After_{name}
 addq.w #1,($FF7F70).l
 move.w (sp)+,($FFFF7B82).l
 move.w (sp)+,($FFFFF5AA).l
NoIRQ_{name}:
 movem.l (sp)+,d0-a6
 move.w (sp)+,ccr
 jsr (${address('CBMD_CheckActive'):X}).l
 bne.s Inactive_{name}
 jmp (${target+6:X}).l
Inactive_{name}:rts
'''
    for value in(0,0x100):
        source+=f'''Bus_{value}:
 move.w sr,-(sp)
 addq.w #1,($FF7F74).l
 move.w (sp)+,ccr
 move.w #${value:X},($A11100).l
 rts
'''
    stem=ROOT/f'TEMPfolder/stream-irq-observer-{os.getpid()}'
    stem.with_suffix('.asm').write_text(source)
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True)
    assert not p.returncode,p.stdout+p.stderr
    code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400
    symbols=stem.with_suffix('.lst').read_text()
    def sym(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',symbols,re.M)[1],16)
    image=bytearray(rom);assert rom_bytes(image,hook,len(code))==b'\xff'*len(code)
    patch_rom(image,hook,code)
    if os.environ.get('BOSS_MD_STREAM_IRQ')!='bus':
        target=address('CBMD_TryVRAM')
        assert rom_bytes(image,target,2)==bytes.fromhex('6100')and rom_bytes(image,target+4,1)==b'\x66'
        patch_rom(image,target,struct.pack('>HI',0x4ef9,sym('IRQ_CBMD_TryVRAM')))
    if os.environ.get('BOSS_MD_STREAM_IRQ')!='calls':
        for at,value in buses:
            if os.environ.get('BOSS_MD_FORCE_BUS_NEGATIVE')and value==0x100 and rom_bytes(image,at-2,1)==b'\x67':
                patch_rom(image,at-2,bytes.fromhex('4e71'))
            patch_rom(image,at,struct.pack('>HIH',0x4eb9,sym('Bus_'+str(value)),0x4e71))
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return bytes(image)

def main(encounter):
    path=Path(os.environ['ENGINE_TEST_ROM']);rom=path.read_bytes()
    # Explicit until the production control ABI is finalized. A missing
    # address fails rather than silently exercising legacy twice.
    control=int(os.environ['BOSS_MD_CAPTURE_MODE_ADDRESS'],0)
    count=int(os.environ['BOSS_MD_CAPTURE_COUNT_ADDRESS'],0)
    overflow=int(os.environ['BOSS_MD_CAPTURE_OVERFLOW_ADDRESS'],0)
    em.test_rom=lambda:stream_irq_image(rom)if os.environ.get('BOSS_MD_STREAM_IRQ')else rom
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,1);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.word(0xff00,0);c.byte(0xffcd,0)
    request_stage(c,STAGES[encounter-1],encounter=encounter)
    settled=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2 else 0
        if settled==120:break
    assert settled==120,'Boss did not settle'
    c.dll.retro_serialize_size.restype=C.c_size_t
    size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
    c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t]
    c.dll.retro_unserialize.restype=C.c_bool
    def save():
        assert c.dll.retro_serialize(buffer,size)
        return bytes(buffer.raw)
    def restore(raw):
        assert c.dll.retro_unserialize(C.create_string_buffer(raw),size)
    def memory(start,length):return bytes(c.byte(start+i)for i in range(length))
    stem=ROOT/f'TEMPfolder/boss-md-callback-{os.getpid()}'
    stem.with_suffix('.asm').write_text(f''' org $FF7E00
 move.w #$2700,sr
 move.b #8,(${address('v_vbla_routine'):X}).l
 pea Returned(pc)
 move.w #$2700,-(sp)
 jmp (${address('VBlank'):X}).l
Returned:
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
''')
    proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert proc.returncode==0,proc.stdout+proc.stderr
    callback=stem.with_suffix('.bin').read_bytes();assert len(callback)<0xfc
    original_callback=callback
    def invoke(main_producer=False):
        nonlocal callback
        c.byte(0x7efb,int(main_producer))
        c.word(0x7f70,0);c.word(0x7f72,0);c.word(0x7f74,0)
        before_hardware=chunks(save())if main_producer else None
        c.byte(0x7efa,0)
        callback=original_callback
        if main_producer:
            # Execute the extracted producer in main context, then replay its
            # owned commands. No physical IRQ or producer is replaced in ROM.
            producer=(ROOT/'_inc/Chaotix Boss MD Capture.asm').read_text().split('CBMD_MainProduce:',1)[1].split('CBMD_MainSeal:',1)[0]
            import re
            producer=re.sub(r'(?m)^ (?:bsr\.w|jsr) ([A-Za-z_][A-Za-z0-9_]*)',lambda m:' jsr ($%X).l'%address(m[1]),producer)
            names=('BBZ_AnimateEarly','Level_UploadHScroll','Mars_UploadSprites','f_sonframechg','v_screenposx','v_screenposx_dup','CB_PublishTerrainCamera','v_fg_scroll_flags','v_fg_scroll_flags_dup','Demo_Time')
            producer='\n'.join('%s equ $%X'%(n,address(n))for n in names)+'\n'+producer
            stem.with_suffix('.asm').write_text(f''' org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr (${address('BP_MD_Begin'):X}).l
 jsr (${address('BPN_ReadJoypads'):X}).l
 st ($FF7D78).l
{producer}
 clr.b ($FF7D78).l
 jsr (${address('BP_MD_End'):X}).l
 move.w #2,($FF7EFC).l
AwaitReplay: tst.b ($FF7EFA).l
 beq.s AwaitReplay
 tst.w ($FF7D18).l
 bne.s Completed
 lea ($FF3C00).l,a0
 jsr (${address('BP_MD_Replay'):X}).l
Completed:
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
''')
            p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
            assert not p.returncode,p.stdout+p.stderr
            callback=stem.with_suffix('.bin').read_bytes();assert len(callback)<0xfc
        for i,b in enumerate(callback):c.byte(0x7e00+i,b)
        c.word(0x7efc,0)
        raw=bytearray(save());p=12
        while p+5<len(raw):
            kind,n=struct.unpack_from('<BI',raw,p);p+=5
            if kind==1:
                assert n==96
                struct.pack_into('<I',raw,p+64,0xff7e00)
                struct.pack_into('<I',raw,p+68,0x2700)
                break
            p+=n
        else:raise AssertionError('No native CPU chunk')
        restore(bytes(raw))
        for _ in range(8):
            c.run(1)
            if main_producer and c.word(0x7efc)==2:
                captured=chunks(save())
                for key in(3,5,6):assert before_hardware[key]==captured[key],('Main producer wrote physical VDP before replay',key)
                assert before_hardware[8][:32]==captured[8][:32],('Main producer wrote physical VDP registers before replay',encounter,advance,scroll_flags,first_differences(before_hardware[8][:32],captured[8][:32]))
                c.byte(0x7efa,1)
            if c.word(0x7efc):break
        if main_producer and c.word(0x7efc)==2:
            c.run(1)
        assert c.word(0x7efc)==1,'Controlled VBlank did not return'
        if main_producer and os.environ.get('BOSS_MD_STREAM_IRQ'):
            assert c.word(0x7f72)==0,'Stream IRQ changed active capture globals'
            assert c.word(0x7f74)==0,('Captured stream took physical Z80 bus',encounter,advance,scroll_flags,c.word(0x7f74))
            if scroll_flags:assert c.word(0x7f70)>0,('Forced stream never reached IRQ observer',encounter,scroll_flags)
    def observe():
        state=chunks(save())
        result=dict(vram=state[3],cram=state[5],vsram=state[6],registers=state[8][:32],
                    cameras=memory(0xf700,0x60),animation=memory(0xf780,0x80),
                    boss_work=memory(0x9e80,0x80),source_context=memory(0xa240,0x180),
                    vdp_workspace=memory(0xf640,0x40),
                    palette_dry=memory(address('v_pal_dry'),128),
                    palette_water=memory(address('v_pal_water'),128),
                    hscroll_source=memory(address('v_hscrolltablebuffer'),896),
                    sprite_source=memory(address('v_spritetablebuffer'),640),
                    frame_counter=memory(0xfe04,2),source_chunks=memory(0x6000,0x1b80))
        if os.environ.get('BOSS_MD_MM_PENDING'):result['mm_motion']=memory(address('v_mm_motion'),0x40)
        return result
    rows=[];payloads=peak_slot_bytes=0
    # Different points in the live attack sequence, plus real player input.
    cases=[(advance,buttons,0)for advance,buttons in((0,()),(30,(7,)),(90,(6,)),(180,(0,)),(300,()),(600,()),(900,(7,)),(1200,()),(1800,()))]
    cases.extend(((0,(),5),(0,(),10)))
    if os.environ.get('BOSS_MD_NATIVE_ART'):cases=[case for case in cases if not case[2]]
    if 'BOSS_MD_ART_MASK'in os.environ:cases=cases[:1]
    for advance,buttons,scroll_flags in cases:
        c.byte(control,0)
        for _ in range(advance):
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        if os.environ.get('BOSS_MD_NATIVE_ART') and not scroll_flags:
            # These legacy buffers overlay live boss actor RAM. Preserve the
            # real source bytes rather than replacing gameplay ownership.
            for bit,name in enumerate(('f_dustgfx','f_tailsgfx','f_tailgfx','f_sonframechg')):c.byte(address(name),(int(os.environ.get('BOSS_MD_ART_MASK','7'))>>bit)&1)
        if os.environ.get('BOSS_MD_MM_PENDING'):
            c.word(address('v_mm_motion')+0x1e,16)
            for offset,name in((0,'v_bgscreenposx'),(4,'v_bgscreenposy')):
                at=address(name);dest=address('v_bbz_redraw_camera')+offset
                c.word(dest,c.word(at));c.word(dest+2,c.word(at+2))
        initial=save();results=[];debug=[]
        modes=(0,2)if os.environ.get('BOSS_MD_MAIN_PRODUCER')and os.environ.get('BOSS_MD_NATIVE_ART')else((0,1,2)if os.environ.get('BOSS_MD_MAIN_PRODUCER')else(0,1))
        # Direct legacy DMA is phase-sensitive to observer overhead. Its
        # equivalence is proved on the uninstrumented ROM separately; here
        # compare the original captured producer with interrupted main capture.
        if os.environ.get('BOSS_MD_STREAM_IRQ'):modes=(1,2)
        for mode in modes:
            restore(initial);c.byte(control,1 if mode else 0);c.word(count,0);c.word(overflow,0)
            if scroll_flags:
                c.byte(address('v_fg_scroll_flags'),scroll_flags)
                c.byte(address('v_bg1_scroll_flags'),scroll_flags)
            c.buttons.update(buttons)
            c.word(0xd034,127);c.word(0xd4d4,123);invoke(mode==2)
            c.buttons.clear()
            if os.environ.get('BOSS_MD_MM_PENDING'):assert c.word(address('v_mm_motion')+0x1e)==15,('Pending MM row did not execute exactly once',mode)
            writes=c.word(count);failed=c.word(overflow)
            if mode==2 and os.environ.get('BOSS_MD_EXPECT_OVERFLOW'):
                assert failed,('Expected bounded capture rejection',encounter,advance)
                assert c.word(0x3c0c)<=4608
                rows.append(dict(advance=advance,native_art_mask=int(os.environ['BOSS_MD_ART_MASK']),bounded_capture_rejected=True,slot_bytes=c.word(0x3c0c)))
                break
            results.append(observe())
            if os.environ.get('BOSS_MD_NATIVE_ART') and not scroll_flags:
                assert all(c.byte(address(n))==0 for n in('f_dustgfx','f_tailsgfx','f_tailgfx')),('Native art flags not cleared',mode)
            cpu=chunks(save())[1]
            debug.append(dict(pc=hex(struct.unpack_from('<I',cpu,64)[0]),sr=hex(struct.unpack_from('<I',cpu,68)[0]),
                              registers=results[-1]['registers'].hex(),capture_count=writes,
                              error=failed,slot_used=c.word(0x3c0c),hreg=hex(c.word(0xf624)),
                              emulator_misc=chunks(save())[7].hex()))
            if mode:
                assert writes==1,('Capture must execute exactly once',encounter,advance,writes)
                assert failed==0,('Capture overflow',encounter,advance,mode,failed,c.word(0x3c0c),hex(c.word(0x7d04)),hex(c.word(0x7d06)))
                payloads=max(payloads,writes)
                used=c.word(0x3c0c)
                assert md_stream_offset()<=used<=4608,('Invalid owned MD extent',used)
                peak_slot_bytes=max(peak_slot_bytes,used)
        if os.environ.get('BOSS_MD_EXPECT_OVERFLOW'):
            restore(initial);continue
        for name in results[0]:
          for branch in range(1,len(results)):
            if results[0][name]!=results[branch][name]:
                print('BRANCHES',json.dumps(debug),flush=True)
                (ROOT/f'TEMPfolder/boss-md-capture-{encounter}-{advance}-initial.state').write_bytes(initial)
                (ROOT/f'TEMPfolder/boss-md-capture-{encounter}-{advance}-records.bin').write_bytes(memory(0x3c00,4608))
            assert results[0][name]==results[branch][name],('MD capture differs',encounter,advance,branch,name,first_differences(results[0][name],results[branch][name]))
        rows.append(dict(advance=advance,buttons=list(buttons),forced_scroll_flags=scroll_flags,slot_bytes=used,all_vdp_bytes_and_producer_sideeffects_equal=True,stream_IRQ_count=c.word(0x7f70)if os.environ.get('BOSS_MD_STREAM_IRQ')else None))
        restore(initial)
    report=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),encounter=encounter,cases=rows,
                peak_capture_counter=payloads,peak_slot_bytes=peak_slot_bytes,slot_capacity=4608,hardware_chunks={'vram':3,'cram':5,'vsram':6,'registers':8},
                state_saves_used_for_correctness=True,controlled_full_vblank_callback=True,
                extracted_main_producer_compared=bool(os.environ.get('BOSS_MD_MAIN_PRODUCER')),
                main_body_reassembled_from_production_source=bool(os.environ.get('BOSS_MD_MAIN_PRODUCER')),
                native_art_mask=int(os.environ['BOSS_MD_ART_MASK'])if'BOSS_MD_ART_MASK'in os.environ else None,
                stream_IRQ_observer=bool(os.environ.get('BOSS_MD_STREAM_IRQ')),
                comparison_reference='original captured IRQ producer'if os.environ.get('BOSS_MD_STREAM_IRQ')else'original direct VBlank producer',
                forced_pending_MM_row=bool(os.environ.get('BOSS_MD_MM_PENDING')),
                performance_verified=False)
    suffix='-main'if os.environ.get('BOSS_MD_MAIN_PRODUCER')else''
    if os.environ.get('BOSS_MD_NATIVE_ART'):suffix+='-art-'+os.environ.get('BOSS_MD_ART_MASK','7')
    (ROOT/f'32x/generated/test-boss-md-capture-{encounter}{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
