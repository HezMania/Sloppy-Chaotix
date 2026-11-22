"""Long NTSC boss timing without state saves that reset native idle detection.

A temporary ROM records the physical 32X framebuffer-bank status in the
existing native VBlank handler. No drawing, deadlines or game logic is patched.
The counter adds a small interrupt cost; it cannot accelerate the renderer.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
from boss_md_abi import md_stream_offset

ROOT=Path(__file__).resolve().parents[1]
BASE=0x95000
SCRATCH=0x7ff0
# Host frame boundaries may stop the CPU inside this IRQ. Publish complete
# snapshots through a final word store, retaining both the old and new record.
SNAPSHOTS=0x7fa0
SNAPSHOT_INDEX=0x7fc0
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)

def main(encounter,mode,frames):
    path=Path(os.environ['ENGINE_TEST_ROM']);original=path.read_bytes();image=bytearray(original)
    site=address('Mars_VBlank');stolen=bytes.fromhex('303900a1512a')
    assert image[site:site+6]==stolen,'Unexpected native VBlank prefix'
    assert image[BASE:BASE+512]==bytes([255])*512,'Diagnostic ROM gap is occupied'
    stem=ROOT/f'TEMPfolder/boss-unsaved-{encounter}-{mode}-{os.getpid()}'
    stem.with_suffix('.asm').write_text(f''' org ${BASE:X}
 dc.b {','.join('$'+format(b,'02X')for b in stolen)}
 move.w sr,-(sp)
 movem.l d0-d1/a0-a1,-(sp)
 cmpi.b #12,($FFFFF600).w
 bne.s done
 tst.b ($FFFFFF8D).w
 beq.s done
 lea ($FFFF7FF0).l,a0
 move.w ($A1518A).l,d0
 move.w d0,10(a0)
 move.w ($FFFF7BB6).l,12(a0)
 move.w ($FFFF7BA4).l,14(a0)
 andi.w #1,d0
 addq.w #1,(a0)
 cmpi.w #$FFFF,2(a0)
 beq.s initialize
 cmp.w 2(a0),d0
 beq.s held
 move.w d0,2(a0)
 addq.w #1,4(a0)
 clr.w 6(a0)
 bra.s done
held:
 addq.w #1,6(a0)
 move.w 6(a0),d1
 cmp.w 8(a0),d1
 bls.s done
 move.w d1,8(a0)
 bra.s done
initialize:
 move.w d0,2(a0)
done:
 lea ($FFFF7FF0).l,a0
 move.w ($FFFF7FC0).l,d1
 eori.w #16,d1
 lea ($FFFF7FA0).l,a1
 adda.w d1,a1
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.w d1,($FFFF7FC0).l
 movem.l (sp)+,d0-d1/a0-a1
 move.w (sp)+,sr
 jmp (${site+6:X}).l
''')
    p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    code=stem.with_suffix('.bin').read_bytes();assert len(code)<=512
    image[BASE:BASE+len(code)]=code;image[site:site+6]=struct.pack('>HI',0x4ef9,BASE)
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,0 if mode>=6 else mode);c.byte(0xffe3,0);c.byte(0xff97,mode if mode>=6 else 0);c.word(0xfff6,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.word(0xff00,0);c.byte(0xffcd,0)
    cold_entry=os.environ.get('BOSS_TEST_COLD_ENTRY')=='1'
    if cold_entry:
        assert os.environ.get('BOSS_TEST_PIPELINE')=='2','Cold entry requires the explicit pipeline'
        c.word(0xf5ac,2)
    request_stage(c,STAGES[encounter-1],encounter=encounter)
    settled=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2 else 0
        if settled==120:break
    assert settled==120,'Encounter did not settle'
    pipeline=os.environ.get('BOSS_TEST_PIPELINE')=='2'
    delta_transfer=os.environ.get('BOSS_TEST_DELTA')=='1'
    fifo_transfer=os.environ.get('BOSS_TEST_FIFO')=='1'
    fullplane=os.environ.get('BOSS_TEST_FULLPLANE')=='1'
    kai_columns=os.environ.get('BOSS_TEST_KAI_COLUMNS')=='1'
    ssz_columns=os.environ.get('BOSS_TEST_SSZ_COLUMNS')=='1'
    main_capture=os.environ.get('BOSS_TEST_MAIN_CAPTURE')=='1'
    assert not main_capture or (pipeline and encounter in (3,5,7)), 'Main capture requires the scoped owned pipeline'
    assert not delta_transfer or pipeline,'Owned delta requires the explicit pipeline'
    assert not fifo_transfer or pipeline,'Owned FIFO requires the explicit pipeline'
    if fullplane:c.byte(0x7d7c,1)
    if kai_columns:c.byte(0x7d7b,1)
    if ssz_columns:c.byte(0x7d7a,1)
    if main_capture:
        address('CBMD_MainCapture') # An unused RAM flag is not implementation evidence.
        c.byte(0x7d79,1)
    def native_long(a):return c.word(a)<<16|c.word(a+2)
    if pipeline:
        c.word(0x7bd0,int(delta_transfer))
        c.word(0x7bda,int(fifo_transfer))
        c.word(0x7b80,2)
        for _ in range(900):
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
            assert not c.word(0x7bac),('Pipeline initialization fault',hex(c.word(0x7bac)))
            if c.word(0x7b82)==2 and c.word(0x7bae) and native_long(0x7bb4)>=120:break
        else:raise AssertionError(('Pipeline did not prime',c.word(0x7b82),c.word(0x7bae),native_long(0x7bb4)))
    assert native_long(0x7bf8)!=0x484f5451,'Timing snapshots cannot share the diagnostic hot-code overlay'
    if main_capture:
        assert c.byte(0x7d79)==1 and c.word(0x7d30)==0x4352, 'Main capture and physical-frame credits did not activate'
        assert c.word(0x7d26)==c.word(0x7b84), 'Credit owner is not the current scene epoch'
    for i in range(34):c.byte(SNAPSHOTS+i,0)
    for i in range(16):c.byte(SCRATCH+i,0)
    def snapshot():
        index=c.word(SNAPSHOT_INDEX)
        assert index in (0,16),('Invalid observer publication',index)
        return tuple(c.word(SNAPSHOTS+index+i)for i in range(0,16,2))
    c.word(SCRATCH+2,65535)
    # Establish the preceding physical bank before the measured window,
    # exactly as a normal presentation-counter baseline would do.
    for _ in range(8):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        if snapshot()[0] and c.word(SCRATCH+2)!=65535:break
    assert snapshot()[0] and c.word(SCRATCH+2)!=65535,'Native VBlank snapshot did not initialize'
    start=c.word(0xfe04);live=peak=records=bursts=active_players=0;phases=set()
    ring_candidates=[0,0];source_scroll_modes=set()
    hscroll_lengths=set();vscroll_lengths=set();scroll_modes=set();peak_md_slot_bytes=0
    seen_packets=set();packet_pairs=packet_dirty_pairs=packet_count_changes=0
    hud_failures=c.word(0xf59a);object_failures=c.word(0xf59c)
    pipeline_start={name:native_long(a)for name,a in(('captured',0x7bb0),('presented',0x7bb4),('armed',0x7bb8),('stalls',0x7bbc))}if pipeline else{}
    observed=snapshot()
    observer_start=observed
    prior_ticket=observed[7];prior_native_present=observed[6];prior_physical=observed[2]
    sampled_native_start=prior_native_present
    ticket_checks=0;pipeline_epoch=c.word(0x7ba6)
    root=address('EggBarrierActor'if encounter==1 else'CB_Actor');ring=address('RingLoss')
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    slots=range(0xd940,0xf500,74)
    for frame in range(frames):
        if os.environ.get('BOSS_TEST_RING_BURST')=='1' and frame%300==0:
            a=next(a for a in slots if not ptr(a))
            for i in range(74):c.byte(a+i,0)
            c.word(a,ring>>16);c.word(a+2,ring);c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99);bursts+=1
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        if pipeline:
            observed=snapshot()
            present=observed[6];physical=observed[2];ticket=observed[7]
            delta=(present-prior_native_present)&65535
            assert delta==((physical-prior_physical)&65535),('MD commit versus physical latch',frame,delta,physical,prior_physical)
            assert ((ticket-prior_ticket)&65535)==delta,('Nonconsecutive presented full ticket',frame,ticket,prior_ticket,delta)
            assert c.word(0x7ba6)==pipeline_epoch and not c.word(0x7bac),('Epoch changed or pipeline fault',frame,c.word(0x7ba6),hex(c.word(0x7bac)))
            prior_ticket=ticket;prior_native_present=present;prior_physical=physical;ticket_checks+=1
            for slot in(0x3c00,0x4e00):
                packet=(c.word(slot+2),c.word(slot+4))
                if c.word(slot)&2 and packet not in seen_packets:
                    seen_packets.add(packet)
                    pairs=(c.word(slot+0x20)+1)//2
                    changed=c.word(slot+0x20)!=c.word(slot+0x22)
                    bits=bytes(c.byte(slot+0x28+i)for i in range(8))
                    packet_pairs+=pairs;packet_count_changes+=int(changed)
                    packet_dirty_pairs+=pairs if changed else sum(bool(bits[i//8]&(1<<(i&7)))for i in range(pairs))
                used=c.word(slot+12)
                if not used:continue
                stream_offset=md_stream_offset()
                assert stream_offset<=used<=4608,('Owned MD extent',hex(slot),used)
                peak_md_slot_bytes=max(peak_md_slot_bytes,used)
                p=slot+stream_offset;end=slot+used
                while p<end:
                    length=c.word(p);command=ptr(p+4);p+=8
                    if length==65535:
                        if command&0xff00==0x8b00:scroll_modes.add(command&65535)
                    else:
                        assert not length&1 and p+length<=end,('Owned MD record exceeds slot',hex(slot),hex(p),length,used)
                        if command==0x7c000003:hscroll_lengths.add(length)
                        if command==0x40000010:vscroll_lengths.add(length)
                        p+=length
                assert p==end,('Unaligned owned MD stream',hex(slot),p,end)
        actors=[a for a in slots if ptr(a)==root]
        live+=bool(actors)
        active_players+=int(c.byte(0xd005)==2 and (mode not in(1,3,5)or c.byte(0xd4a5)==2))
        phases.update(c.word(a+8+0x24)for a in actors)
        source_scroll_modes.add(c.byte(0xa35f))
        peak=max(peak,sum(ptr(a)==ring for a in slots))
        if os.environ.get('BOSS_TEST_RING_BURST')=='1':
            for index,base in enumerate((0xa000,0xa100)):
                count=c.word(base);assert count<=96,('Invalid collision candidate count',hex(base),count)
                actual=sum(ptr(c.word(base+2+i*2))==ring and c.byte(c.word(base+2+i*2)+0x28)==0x47 for i in range(count))
                ring_candidates[index]=max(ring_candidates[index],actual)
        count=c.word(0xf590);assert count<=128
        records=max(records,sum(c.word(0xc804+i*6)&255==32 for i in range(count)))
        assert c.byte(0xff8d)==encounter,'Unexpected exit'
    observed=snapshot()
    report=dict(rom_sha256=hashlib.sha256(original).hexdigest(),instrumented_rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,mode=mode,video_frames=frames,
        gameplay_updates=(c.word(0xfe04)-start)&65535,native_vblank_samples=(observed[0]-observer_start[0])&65535,framebuffer_bank_switches=(observed[2]-observer_start[2])&65535,longest_renderer_hold=observed[4],last_framebuffer_status=hex(observed[5]),live_boss_frames=live,active_player_frames=active_players,
        ring_loss_bursts=bursts,peak_ring_actors=peak,peak_native_ring_records=records,boss_source_states=sorted(phases),
        peak_primary_ring_candidates=ring_candidates[0],peak_partner_ring_candidates=ring_candidates[1],
        hud_exchange_timeouts=(c.word(0xf59a)-hud_failures)&65535,object_exchange_timeouts=(c.word(0xf59c)-object_failures)&65535,
        diagnostic_ram_address=hex(SCRATCH),diagnostic_snapshot_addresses=[hex(SNAPSHOTS),hex(SNAPSHOTS+16)],atomic_observer_publication=True,state_saves=0,state_loads=0,thresholds_unchanged=True,
        pipeline_enabled=pipeline,cold_entry_requested=cold_entry,pipeline_ticket_checks=ticket_checks,pipeline_scene_epoch=pipeline_epoch if pipeline else None,
        requested_delta_transfer=delta_transfer,requested_fifo_transfer=fifo_transfer,
        native_delta_transfer=delta_transfer and not fifo_transfer and encounter>=2,
        native_fifo_transfer=fifo_transfer and encounter>=2,
        observed_owned_packets=len(seen_packets),available_pose_pairs=packet_pairs,
        dirty_or_count_changed_pose_pairs=packet_dirty_pairs,pose_count_changes=packet_count_changes,
        experimental_horizontal_fullplane=fullplane,experimental_kai_columns=kai_columns,
        experimental_ssz_columns=ssz_columns,source_scroll_modes=sorted(source_scroll_modes),
        experimental_main_capture=main_capture,
        observed_hscroll_bytes=sorted(hscroll_lengths),observed_vscroll_bytes=sorted(vscroll_lengths),observed_scroll_mode_registers=[hex(v)for v in sorted(scroll_modes)],peak_md_slot_bytes=peak_md_slot_bytes,
        sampled_md_presentations=(observed[6]-sampled_native_start)&65535 if pipeline else None,
        pipeline_counters={name:(native_long(a)-pipeline_start[name])&0xffffffff for name,a in(('captured',0x7bb0),('presented',0x7bb4),('armed',0x7bb8),('stalls',0x7bbc))}if pipeline else{},
        scope='Temporary ROM reads native 32X framebuffer-bank status once per VBlank; all state-save APIs are unused. Extra interrupt work remains in the measured interval.')
    (ROOT/f'32x/generated/test-boss-unsaved-{encounter}-{mode}-{frames}{"-rings"if bursts else""}{"-pipeline"if pipeline else""}{"-delta"if delta_transfer and not fifo_transfer else""}{"-fifo"if fifo_transfer else""}{"-fullplane"if fullplane else""}{"-kai-columns"if kai_columns else""}{"-ssz-columns"if ssz_columns else""}{"-cold"if cold_entry else""}{"-maincapture"if main_capture else""}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
    assert report['last_framebuffer_status']!='0xffff','Native framebuffer-status read unavailable'
    if pipeline and fullplane and encounter==5:
        assert hscroll_lengths=={4} and scroll_modes=={0x8b00},('Full-plane optimization did not reach the owned display stream',report)
    if pipeline and ssz_columns and encounter==3:
        assert hscroll_lengths=={4} and vscroll_lengths=={80} and scroll_modes=={0x8b04},('Original SSZ column mode did not reach the owned display stream',report)
    assert live==frames and active_players>=frames-2,('Missing live boss or players',report)
    assert report['gameplay_updates']>=frames-2 and report['framebuffer_bank_switches']>=frames-2 and report['longest_renderer_hold']<=1,report
    if bursts:
        assert peak>=32 and records>=32 and ring_candidates[0]>0,report
        minimum=int(os.environ.get('BOSS_REQUIRE_PRIMARY_RING_CANDIDATES','1'))
        assert ring_candidates[0]>=minimum,('Insufficient real ring collision workload',minimum,report)

if __name__=='__main__':
    try:main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 1200);sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
