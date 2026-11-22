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
    if diagnostic:
        modified=bytearray(image);at=address('CB_Queue')
        modified[at:at+2]=bytes.fromhex('4E75')
        struct.pack_into('>H',modified,0x18E,sum(struct.unpack('>'+str((len(modified)-512)//2)+'H',modified[512:]))&65535)
        em.test_rom=lambda:bytes(modified)
    else:em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2)
    c.buttons.clear();c.run(480)
    c.word(0xff84,mode)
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
    root=address('EggBarrier' if encounter==1 else 'CB_Actor')
    slots=range(0xd940,0xf500,74)
    assert any(ptr(a)==root for a in slots),('No live boss',encounter)
    state=RenderState(c);first=previous=state.sample()[0]
    native=c.word(0xfe04);held=longest=peak=live=bbz_core=bbz_effect=players=visible_pair=0;states=set()
    for frame in range(frames):
        # Invulnerability keeps a stationary observer alive; real player,
        # follower and boss state machines continue to execute normally.
        c.word(0xd034,127)
        if mode: c.word(0xd4d4,123)
        c.run(1);current,_=state.sample()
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
    print('POS',[(hex(a),c.word(a+16),c.word(a+20),c.byte(a+5),c.byte(a+0x24),c.word(a+0x2a))for a in(0xd000,0xd4a0)],'CAM',c.word(0xf700),c.word(0xf704),'SOURCEPROXY',[(c.word(a+8),c.word(a+12),c.byte(a+7),c.byte(a+5))for a in(0xa280,0xa2c0)],flush=True)
    c.save_frame(str(ROOT/f'TEMPfolder/boss-entry-{encounter}-{mode}.png'))
    report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,
        mode=mode,video_frames=frames,gameplay_updates=(c.word(0xfe04)-native)&65535,
        presented_frames=previous-first,longest_renderer_hold=longest,
        live_boss_frames=live,peak_boss_parts=peak,source_states=sorted(states),
        live_player_frames=players,both_players_onscreen_frames=visible_pair,transition_frames=transition_frames+1,
        native_submitted_records=c.word(0xF590),
        bbz_peak_core_actors=bbz_core,bbz_peak_effect_controllers=bbz_effect,
        diagnostic_boss_drawing_disabled=diagnostic,
        damage_and_defeat_not_established=True)
    (ROOT/f'32x/generated/test-boss-entry-{encounter}-{mode}.json').write_text(json.dumps(report,indent=2)+'\n')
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
    if encounter==2:assert bbz_core==1 and bbz_effect<=1,report
    assert path.read_bytes()==image


if __name__=='__main__':
    try:
        scenario(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 600)
        sys.stdout.flush();os._exit(0)
    except BaseException:
        traceback.print_exc();sys.stderr.flush();os._exit(1)
