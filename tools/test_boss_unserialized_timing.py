"""Long NTSC boss timing without state saves that reset native idle detection.

A temporary ROM records the physical 32X framebuffer-bank status in the
existing native VBlank handler. No drawing, deadlines or game logic is patched.
The counter adds a small interrupt cost; it cannot accelerate the renderer.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,physical_rom_offset,rom_bytes,patch_rom,pack_rom,diagnostic_rom_address
from test_level_entry import request_stage
from boss_md_abi import md_stream_offset
from boss_candidate_metric import ring_candidates as measure_ring_candidates

ROOT=Path(__file__).resolve().parents[1]
BASE=int(os.environ.get('BOSS_OBSERVER_ROM_CPU','0x95000'),0)
SCRATCH=0x7ff0
# Host frame boundaries may stop the CPU inside this IRQ. Publish complete
# snapshots through a final word store, retaining both the old and new record.
SNAPSHOTS=0x7fa0
SNAPSHOT_INDEX=0x7fc0
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)

def instrument_observer(original,stem,observe_all_levels=False):
    global BASE
    BASE=diagnostic_rom_address(size=512,legacy=0x95000,override_env='BOSS_OBSERVER_ROM_CPU')
    image=bytearray(original)
    site=address('Mars_VBlank');stolen=bytes.fromhex('303900a1512a')
    if 0x880000<=site<0x900000:
        assert 0x880000<=BASE and BASE+512<=0x900000, 'RV0 timing observer requires an explicitly reserved fixed-window BOSS_OBSERVER_ROM_CPU'
    assert rom_bytes(image,site,6)==stolen,'Unexpected native VBlank prefix'
    assert rom_bytes(image,BASE,512)==bytes([255])*512,'Diagnostic ROM gap is occupied'
    stem.with_suffix('.asm').write_text(f''' org ${BASE:X}
 dc.b {','.join('$'+format(b,'02X')for b in stolen)}
 move.w sr,-(sp)
 movem.l d0-d1/a0-a1,-(sp)
 cmpi.b #12,($FFFFF600).w
 bne.s done
{'' if observe_all_levels else ' tst.b ($FFFFFF8D).w'+chr(10)+' beq.s done'}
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
    patch_rom(image,BASE,code);pack_rom('>HI',image,site,0x4ef9,BASE)
    struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    return image

def main(encounter,mode,frames):
    path=Path(os.environ['ENGINE_TEST_ROM']);original=path.read_bytes()
    stem=ROOT/f'TEMPfolder/boss-unsaved-{encounter}-{mode}-{os.getpid()}'
    image=instrument_observer(original,stem)
    code=stem.with_suffix('.bin').read_bytes()
    site=address('Mars_VBlank')
    em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);__import__('test_32x_sonic').wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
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
    egg_fifo_control=os.environ.get('BOSS_EGG_FIFO_CONTROL')=='1'
    if egg_fifo_control:
        assert encounter==1 and pipeline and fifo_transfer
        assert hashlib.sha256(original).hexdigest()=='7cf1afad4baa5027e80b77dc2dc92ad613c67f2dd32c3fc6ab7ac3eea351aae9','Unexpected Egg FIFO diagnostic binary'
        assert original[0x3b120e:0x3b1210]==bytes.fromhex('4e71'),'Egg paired-transfer policy was not replaced by the diagnostic'
    # The production policy keeps one Egg check to exclude delta transfers;
    # the former second check forcibly selected pairs even with FIFO enabled.
    upload_start=address('BPN_UploadSlot');upload_end=address('BPN_Exchange')
    assert upload_end>=upload_start,'Upload policy span is not contiguous'
    upload=rom_bytes(original,upload_start,upload_end-upload_start)
    egg_checks=sum(upload[i:i+6]==bytes.fromhex('0c380001ff8d')for i in range(0,len(upload),2))
    egg_fifo_supported=egg_checks==1 and struct.pack('>HI',0x4eb9,address('BPN_FifoBegin'))in upload
    fullplane=os.environ.get('BOSS_TEST_FULLPLANE')=='1'
    kai_columns=os.environ.get('BOSS_TEST_KAI_COLUMNS')=='1'
    ssz_columns=os.environ.get('BOSS_TEST_SSZ_COLUMNS')=='1'
    main_capture=os.environ.get('BOSS_TEST_MAIN_CAPTURE')=='1'
    assert not main_capture or (pipeline and 1<=encounter<=7), 'Main capture requires an owned boss pipeline'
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
        else:
            # Failure-only diagnostic, before any accepted measurement window.
            import ctypes as C,re
            c.dll.retro_serialize_size.restype=C.c_size_t
            size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
            assert c.dll.retro_serialize(buffer,size)
            raw=bytes(buffer.raw);at=12;parts={}
            while at+5<len(raw):
                kind,length=struct.unpack_from('<BI',raw,at);at+=5;parts[kind]=raw[at:at+length];at+=length
            ram=bytearray(len(parts[36]));ram[::2]=parts[36][1::2];ram[1::2]=parts[36][::2]
            shared=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
            def value(name):
                found=re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',shared,re.M)
                return struct.unpack_from('>I',ram,int(found[1],16)-0x06000000)[0]if found else None
            diagnostic=ROOT/f'TEMPfolder/boss-prime-failure-{encounter}-{mode}-{hashlib.sha256(original).hexdigest()[:8]}'
            diagnostic.with_suffix('.state').write_bytes(raw);diagnostic.with_suffix('.ram').write_bytes(ram)
            detail=dict(diagnostic_only=True,outside_accepted_measurement=True,rom_sha256=hashlib.sha256(original).hexdigest(),native_pc=hex(struct.unpack_from('<I',parts[1],64)[0]),master_pc=hex(struct.unpack_from('<I',parts[26],64)[0]),slave_pc=hex(struct.unpack_from('<I',parts[29],64)[0]),COMM8=hex(struct.unpack_from('<H',parts[32],0x28)[0]),COMM10_observed=hex(struct.unpack_from('<H',parts[32],0x2a)[0]),cold_phase=c.byte(0xf5af),cold_request=c.word(0xf5ac),owner=hex(c.word(0xf5aa)),native_controls={hex(a):hex(c.word(a))for a in range(0x7b80,0x7c00,2)},shared={name:value(name)for name in('ObjectWorkerStatus','ObjectArtBank','LevelLayout','AutoClearMode','QueuedFrame','PresentedFrames')},master_regs=[hex(v)for v in struct.unpack_from('<16I',parts[26])],slave_regs=[hex(v)for v in struct.unpack_from('<16I',parts[29])])
            diagnostic.with_suffix('.json').write_text(json.dumps(detail,indent=2)+'\n')
            raise AssertionError(('Pipeline did not prime',c.word(0x7b82),c.word(0x7bae),native_long(0x7bb4)))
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
    ring_candidates=[0,0];deferred_candidate_frames=[0,0];deferred_visible_rings=[0,0];deferred_coarse_rings=[0,0];source_scroll_modes=set()
    hscroll_lengths=set();vscroll_lengths=set();scroll_modes=set();peak_md_slot_bytes=0
    seen_packets=set();packet_pairs=packet_dirty_pairs=packet_count_changes=0
    seen_md_stream_packets=set();md_streams_with_hscroll=md_streams_without_hscroll=0
    require_scroll_reuse=os.environ.get('BOSS_TEST_SCROLL_REUSE')=='1'
    if require_scroll_reuse:
        assert encounter==2 and pipeline and main_capture
        address('CB_BBZReuseHScroll')
    require_compounds=os.environ.get('BOSS_TEST_COMPOUNDS')=='1'
    if require_compounds:
        address('CB_QueueSSZCompound' if encounter==3 else 'CB_QueueCTTZCompound')
        assert encounter in (2,3,5) and pipeline and fifo_transfer,'Compound timing requires the owned BBZ, SSZ or CTTZ FIFO path'
        if encounter==2:address('CB_ValidateBBZDynamicCompound')
    compound_packets=compound_nodes=peak_compound_nodes=0
    require_dynamic=os.environ.get('BOSS_TEST_DYNAMIC_COMPOUNDS')=='1'
    if require_dynamic:assert require_compounds and encounter in (2,5)
    require_static=os.environ.get('BOSS_TEST_STATIC_COMPOUNDS')=='1'
    if require_static:assert require_compounds
    dynamic_packets=dynamic_nodes=0
    static_packets=static_nodes=0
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
                    pose_count=c.word(slot+0x20)
                    assert pose_count<=128
                    nodes=sum(c.word(slot+0x64+i*6+4)&0xfc07==0xc003 and
                        c.word(slot+0x64+(i+1)*6+4)&0xc4ff==0xc4ff for i in range(max(0,pose_count-1)))
                    compound_packets+=bool(nodes);compound_nodes+=nodes;peak_compound_nodes=max(peak_compound_nodes,nodes)
                    dynamic=sum(c.word(slot+0x64+i*6+4)==0xc3fb and
                        c.word(slot+0x64+(i+1)*6+4)&0xc4ff==0xc4ff for i in range(max(0,pose_count-1)))
                    dynamic_packets+=bool(dynamic);dynamic_nodes+=dynamic
                    static_packets+=bool(nodes-dynamic);static_nodes+=nodes-dynamic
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
                p=slot+stream_offset;end=slot+used;stream_has_hscroll=False
                while p<end:
                    length=c.word(p);command=ptr(p+4);p+=8
                    if length==65535:
                        if command&0xff00==0x8b00:scroll_modes.add(command&65535)
                    else:
                        assert not length&1 and p+length<=end,('Owned MD record exceeds slot',hex(slot),hex(p),length,used)
                        if command==0x7c000003:
                            hscroll_lengths.add(length);stream_has_hscroll=True
                        if command==0x40000010:vscroll_lengths.add(length)
                        p+=length
                assert p==end,('Unaligned owned MD stream',hex(slot),p,end)
                if c.word(slot)&0x10 and packet not in seen_md_stream_packets:
                    seen_md_stream_packets.add(packet)
                    md_streams_with_hscroll+=int(stream_has_hscroll)
                    md_streams_without_hscroll+=int(not stream_has_hscroll)
        actors=[a for a in slots if ptr(a)==root]
        live+=bool(actors)
        active_players+=int(c.byte(0xd005)==2 and (mode not in(1,3,5)or c.byte(0xd4a5)==2))
        phases.update(c.word(a+8+0x24)for a in actors)
        source_scroll_modes.add(c.byte(0xa35f))
        peak=max(peak,sum(ptr(a)==ring for a in slots))
        if os.environ.get('BOSS_TEST_RING_BURST')=='1':
            for index,base in enumerate((0xa000,0xa100)):
                metric=measure_ring_candidates(c,base,index,ring,slots,encounter)
                ring_candidates[index]=max(ring_candidates[index],metric['coarse'])
                if metric['deferred']:
                    deferred_candidate_frames[index]+=1
                    deferred_visible_rings[index]=max(deferred_visible_rings[index],metric['fullscan_visible'])
                    deferred_coarse_rings[index]=max(deferred_coarse_rings[index],metric['coarse'])
        count=c.word(0xf590);assert count<=128
        records=max(records,sum(c.word(0xc804+i*6)&255==32 for i in range(count)))
        assert c.byte(0xff8d)==encounter,'Unexpected exit'
    observed=snapshot()
    report=dict(rom_sha256=hashlib.sha256(original).hexdigest(),instrumented_rom_sha256=hashlib.sha256(image).hexdigest(),observer_CPU_address=hex(BASE),observer_physical_ROM_offset=hex(physical_rom_offset(BASE,image=image,size=len(code))),native_hook_CPU_address=hex(site),native_hook_physical_ROM_offset=hex(physical_rom_offset(site,image=image,size=6)),encounter=encounter,mode=mode,video_frames=frames,
        gameplay_updates=(c.word(0xfe04)-start)&65535,native_vblank_samples=(observed[0]-observer_start[0])&65535,framebuffer_bank_switches=(observed[2]-observer_start[2])&65535,longest_renderer_hold=observed[4],last_framebuffer_status=hex(observed[5]),live_boss_frames=live,active_player_frames=active_players,
        ring_loss_bursts=bursts,peak_ring_actors=peak,peak_native_ring_records=records,boss_source_states=sorted(phases),
        peak_primary_ring_candidates=ring_candidates[0],peak_partner_ring_candidates=ring_candidates[1],
        deferred_MM_candidate_frames=deferred_candidate_frames,
        peak_deferred_MM_fullscan_visible_rings=deferred_visible_rings,
        peak_deferred_MM_coarse_potential_rings=deferred_coarse_rings,
        required_ring_candidate_metric="native cached-list count, or exact MM coarse bounds for documented deferred sentinel",
        hud_exchange_timeouts=(c.word(0xf59a)-hud_failures)&65535,object_exchange_timeouts=(c.word(0xf59c)-object_failures)&65535,
        diagnostic_ram_address=hex(SCRATCH),diagnostic_snapshot_addresses=[hex(SNAPSHOTS),hex(SNAPSHOTS+16)],atomic_observer_publication=True,state_saves=0,state_loads=0,thresholds_unchanged=True,
        pipeline_enabled=pipeline,cold_entry_requested=cold_entry,pipeline_ticket_checks=ticket_checks,pipeline_scene_epoch=pipeline_epoch if pipeline else None,
        requested_delta_transfer=delta_transfer,requested_fifo_transfer=fifo_transfer,
        native_delta_transfer=delta_transfer and not fifo_transfer and encounter>=2,
        native_fifo_transfer=fifo_transfer and (encounter>=2 or egg_fifo_control or egg_fifo_supported),egg_fifo_diagnostic_control=egg_fifo_control,
        compiled_Egg_FIFO_policy=egg_fifo_supported,
        observed_owned_packets=len(seen_packets),available_pose_pairs=packet_pairs,
        dirty_or_count_changed_pose_pairs=packet_dirty_pairs,pose_count_changes=packet_count_changes,
        experimental_horizontal_fullplane=fullplane,experimental_kai_columns=kai_columns,
        experimental_ssz_columns=ssz_columns,source_scroll_modes=sorted(source_scroll_modes),
        experimental_main_capture=main_capture,
        required_compound_path=require_compounds,observed_compound_packets=compound_packets,
        observed_compound_nodes=compound_nodes,peak_compound_nodes_per_packet=peak_compound_nodes,
        required_dynamic_compound_path=require_dynamic,observed_dynamic_compound_packets=dynamic_packets,
        observed_dynamic_compound_nodes=dynamic_nodes,
        required_static_compound_path=require_static,observed_static_compound_packets=static_packets,observed_static_compound_nodes=static_nodes,
        emulator_drc=c.options.get(b'picodrive_drc',b'unknown').decode(),
        observed_hscroll_bytes=sorted(hscroll_lengths),observed_vscroll_bytes=sorted(vscroll_lengths),observed_scroll_mode_registers=[hex(v)for v in sorted(scroll_modes)],peak_md_slot_bytes=peak_md_slot_bytes,
        required_scroll_reuse=require_scroll_reuse,owned_md_streams_with_hscroll=md_streams_with_hscroll,owned_md_streams_without_hscroll=md_streams_without_hscroll,
        sampled_md_presentations=(observed[6]-sampled_native_start)&65535 if pipeline else None,
        pipeline_counters={name:(native_long(a)-pipeline_start[name])&0xffffffff for name,a in(('captured',0x7bb0),('presented',0x7bb4),('armed',0x7bb8),('stalls',0x7bbc))}if pipeline else{},
        scope='Temporary ROM reads native 32X framebuffer-bank status once per VBlank; all state-save APIs are unused. Extra interrupt work remains in the measured interval.')
    emulator_suffix='-interpreter' if report['emulator_drc']=='disabled' else ''
    (ROOT/f'32x/generated/test-boss-unsaved-{encounter}-{mode}-{frames}{"-rings"if bursts else""}{"-pipeline"if pipeline else""}{"-delta"if delta_transfer and not fifo_transfer else""}{"-fifo"if fifo_transfer else""}{"-fullplane"if fullplane else""}{"-kai-columns"if kai_columns else""}{"-ssz-columns"if ssz_columns else""}{"-cold"if cold_entry else""}{"-maincapture"if main_capture else""}{emulator_suffix}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
    assert report['last_framebuffer_status']!='0xffff','Native framebuffer-status read unavailable'
    if require_compounds:assert compound_packets>0,'Timing window never exercised resident compound expansion'
    if require_dynamic:assert dynamic_packets>0,'Timing window never exercised inline dynamic compounds'
    if require_static:assert static_packets>0,'Timing window never exercised resident static compounds'
    if require_scroll_reuse:assert md_streams_without_hscroll>0,'Timing window never exercised unchanged-scroll reuse'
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

