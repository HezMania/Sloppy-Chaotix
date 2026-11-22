"""Observe real standalone encounter entry and strict NTSC presentation.

Uses an immutable candidate and its matching listings. This fixture does not
substitute boss/player callbacks or claim that survival proves defeat logic.
"""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_ring_loss import RenderState

ROOT=Path(__file__).resolve().parents[1]
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)


def scenario(encounter,mode,frames):
    path=Path(os.environ['ENGINE_TEST_ROM']);image=path.read_bytes()
    diagnostic=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1'
    no_wait=os.environ.get('BOSS_DIAGNOSTIC_NO_WAIT')=='1'
    hot=os.environ.get('BOSS_DIAGNOSTIC_HOT_QUEUE')=='1';hot_blob=None;hot_info=None
    if diagnostic or no_wait:
        modified=bytearray(image)
        if diagnostic:
            at=address('CB_Queue');modified[at:at+2]=bytes.fromhex('4E75')
        if no_wait:
            at=address('Mars_WaitQueued');modified[at:at+2]=bytes.fromhex('4E75')
        struct.pack_into('>H',modified,0x18E,sum(struct.unpack('>'+str((len(modified)-512)//2)+'H',modified[512:]))&65535)
        em.test_rom=lambda:bytes(modified)
    else:em.test_rom=lambda:image
    if hot:
        assert not diagnostic and not no_wait,'Do not combine unrelated timing diagnostics'
        from hot_boss_queue import build
        hot_image,hot_blob,hot_info=build(image)
        em.test_rom=lambda:hot_image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2)
    c.buttons.clear();c.run(480)
    c.word(0xff84,0 if mode>=6 else mode);c.byte(0xff97,mode if mode>=6 else 0)
    c.byte(0xffe3,0);c.word(0xfff6,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.word(0xff00,0);c.byte(0xffcd,0);c.byte(0xff8d,encounter)
    c.word(0xfe10,STAGES[encounter-1]);c.word(0xfe02,1)
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    # Loading/fades are outside the gameplay timing window. Protect the actual
    # players during entry so a dead/frozen fight cannot pass this fixture.
    settled=0
    for transition_frames in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        if c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and c.byte(0xd005)==2:
            settled+=1
            if settled==120:break
        else:settled=0
    assert settled==120,('Encounter did not enter live gameplay',encounter,hex(c.byte(0xf600)),hex(c.byte(0xd005)))
    assert c.byte(0xf600)==12 and c.byte(0xff8d)==encounter
    if hot:
        from hot_boss_queue import install
        install(c,hot_blob) # live-only storage; no transition owns this RAM now
    root=address('EggBarrierActor' if encounter==1 else 'CB_Actor')
    slots=range(0xd940,0xf500,74)
    assert any(ptr(a)==root for a in slots),('No live boss',encounter)
    state=RenderState(c);first=previous=state.sample()[0]
    native=c.word(0xfe04);held=longest=peak=live=bbz_core=bbz_effect=players=visible_pair=bursts=ring_records=draw_records=0;states=set()
    hud_failures=c.word(0xf59a);object_failures=c.word(0xf59c)
    for frame in range(frames):
        if os.environ.get('BOSS_TEST_RING_BURST')=='1' and frame%300==0:
            free=next(a for a in slots if not ptr(a))
            callback=address('RingLoss');c.word(free,callback>>16);c.word(free+2,callback)
            c.word(free+16,c.word(0xd010));c.word(free+20,c.word(0xd014)-24)
            c.word(0xfe20,99);bursts+=1
        # Invulnerability keeps a stationary observer alive; real player,
        # follower and boss state machines continue to execute normally.
        c.word(0xd034,127)
        if mode: c.word(0xd4d4,123)
        c.run(1);current,submitted=state.sample()
        ring_records=max(ring_records,submitted.count(32));draw_records=max(draw_records,len(submitted))
        held=held+1 if current==previous else 0
        longest=max(longest,held);previous=current
        actors=[a for a in slots if ptr(a)==root]
        peak=max(peak,len(actors));live+=bool(actors)
        players+=int(c.byte(0xd005)==2 and (mode not in (1,3,5) or c.byte(0xd4a5)==2))
        def onscreen(a):
            x=(c.word(a+16)-c.word(0xf700)+32768)%65536-32768
            y=(c.word(a+20)-c.word(0xf704)+32768)%65536-32768
            return 0<=x<320 and 0<=y<224
        visible_pair+=int(onscreen(0xd000) and onscreen(0xd4a0))
        states.update(c.word(a+8+0x24)for a in actors)
        if encounter==2:
            bbz_core=max(bbz_core,sum(c.byte(a+8+0x24)==0x10 for a in actors))
            bbz_effect=max(bbz_effect,sum(c.byte(a+8+0x24)==0x1C for a in actors))
        assert c.byte(0xff8d)==encounter,('Unexpected encounter exit',frame)
    c.save_frame(str(ROOT/f'TEMPfolder/boss-entry-{encounter}-{mode}.png'))
    if hot:
        assert bytes(c.byte(0x7c00+i)for i in range(len(hot_blob)))==hot_blob,'Live RAM queue code was overwritten'
        hot_info['code_intact_after_window']=True
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,
        mode=mode,video_frames=frames,gameplay_updates=(c.word(0xfe04)-native)&65535,
        presented_frames=previous-first,longest_renderer_hold=longest,
        live_boss_frames=live,peak_boss_parts=peak,source_states=sorted(states),
        live_player_frames=players,both_players_onscreen_frames=visible_pair,transition_frames=transition_frames+1,
        native_submitted_records=c.word(0xF590),ring_loss_bursts=bursts,peak_ring_draw_records=ring_records,peak_draw_records=draw_records,
        bbz_peak_core_actors=bbz_core,bbz_peak_effect_controllers=bbz_effect,
        diagnostic_boss_drawing_disabled=diagnostic,
        diagnostic_native_queue_wait_disabled=no_wait,
        diagnostic_RAM_queue=hot_info,
        hud_exchange_timeouts=(c.word(0xf59a)-hud_failures)&65535,
        object_exchange_timeouts=(c.word(0xf59c)-object_failures)&65535,
        damage_and_defeat_not_established=True)
    suffix='-ring-loss' if bursts else ''
    (ROOT/f'32x/generated/test-boss-entry-{encounter}-{mode}{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
    print('REPORT '+json.dumps(report),flush=True)
    if longest>1 or report['presented_frames']<frames-2:
        (ROOT/f'TEMPfolder/boss-entry-{encounter}-{mode}-native-ram.bin').write_bytes(bytes(c.byte(i)for i in range(65536)))
        raw=state.buffer.raw;offset=12;debug={}
        while offset+5<len(raw):
            kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
            if kind in (26,29,36):
                chunk=raw[offset:offset+length]
                (ROOT/f'TEMPfolder/boss-entry-{encounter}-{mode}-state-{kind}.bin').write_bytes(chunk)
                if kind in (26,29):debug[str(kind)]=dict(registers=[hex(v)for v in struct.unpack_from('<16I',chunk)],pc=hex(struct.unpack_from('<I',chunk,64)[0]))
            offset+=length
        print('SH2 '+json.dumps(debug),flush=True)
    assert report['gameplay_updates']>=frames-2 and report['presented_frames']>=frames-2
    assert longest<=1 and live==frames and players==frames,report
    if bursts:assert ring_records>=32,('Busy scene did not submit the full 32-ring burst',report)
    if encounter==2:assert bbz_core==1 and bbz_effect<=1,report
    assert path.read_bytes()==image


if __name__=='__main__':
    try:
        scenario(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 600)
        sys.stdout.flush();os._exit(0)
    except BaseException:
        traceback.print_exc();sys.stderr.flush();os._exit(1)
