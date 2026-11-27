"""Exercise BBZ's real damage window and defeat with a guided rolling actor.

Optional BOSS_DIAGNOSTIC_NO_QUEUE=1 disables drawing only, in memory, to
separate gameplay adapter failures from renderer lateness. It is never a
performance or visual acceptance test.
"""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from boss_combat_timing import selected as timing_selected
from test_32x_sonic import address,patch_rom,wait_mapped_title
from test_level_entry import request_stage
from boss_combat_entry import enter as combat_enter,finish as combat_finish
from boss_gameplay_capture import Capture
ROOT=Path(__file__).resolve().parents[1]

def main():
    raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw)
    diagnostic=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1'
    if diagnostic:
        at=address('CB_Queue');patch_rom(image,at,bytes.fromhex('4E75'))
        struct.pack_into('>H',image,0x18E,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,0 if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else int(os.environ.get("BOSS_TEST_MODE","1")));c.byte(0xff97,int(os.environ.get("BOSS_TEST_MODE","1")) if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else 0);c.byte(0xffe3,0);c.word(0xfff6,0);c.byte(0xffcd,0);c.word(0xff00,0)
    for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    owned_entry=combat_enter(c,0x204,2)
    pictures=Capture(c,2,int(os.environ.get('BOSS_TEST_MODE','1')));pictures.take('entry');pictured_phases=set()
    callback=address('CB_Actor');roll=address('id_Roll');hits=[];previous=8;windows=0;finished=False;fight_identity=None;fight_party_mode=None;held_seen=False;release_frames=[];both_visible=0;compact_peak=0;static_peak=0;scroll_seen=set();scroll_full=0;scroll_omitted=0;camera_seen=set()
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    timing=timing_selected(c,2)
    for frame in range(int(os.environ.get("BOSS_TEST_FRAMES","9000"))):
        c.word(0xd034,127);c.word(0xd4d4,123)
        bodies=[a for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.word(a+14)==0x110 and c.byte(a+8+0x24)==2]
        if c.byte(0xf600)==12 and c.byte(0xff8d)==2 and bodies:
            if fight_identity is None:fight_identity=c.byte(0xff97);fight_party_mode=c.word(0xff84)
            assert len(bodies)==1,('Duplicate boss body',frame,[(hex(a),c.byte(a+8+0x25),c.byte(a+8+0x34))for a in bodies],hits,c.byte(0xA271))
            b=bodies[0]+8;health=c.byte(b+0x34)
            if health<previous:
                hits.append(dict(frame=frame,health=health,phase=c.byte(b+0x25)))
                previous=health
                pictures.take('hit-'+str(health),health=health)
            phase=c.byte(b+0x25)
            if phase not in pictured_phases:pictures.take('phase-'+str(phase),phase=phase,health=health);pictured_phases.add(phase)
            if 0xA<=phase<0x22 and abs(c.word(b+0x3C)-256)<=15:
                windows+=1
                c.word(0xd010,c.word(b+8));c.word(0xd014,c.word(b+12)-16)
                c.byte(0xd02A,c.byte(0xd02A)|6)
                c.byte(0xd01E,14);c.byte(0xd01F,7)
                c.byte(0xd020,roll)
                c.word(0xd018,0);c.word(0xd01A,0x200)
        if timing:timing.prepare_burst(bool(hits))
        count=c.word(0xf590)
        compact_peak=max(compact_peak,sum(c.word(0xc804+i*6)==0xc3fb and c.word(0xc80a+i*6)&0xc4ff==0xc4ff for i in range(max(0,min(128,count)-1))))
        static_peak=max(static_peak,sum(c.word(0xc804+i*6)&0xfc07==0xc003 and ((c.word(0xc804+i*6)>>3)&127)<10 and c.word(0xc80a+i*6)&0xc4ff==0xc4ff for i in range(max(0,min(128,count)-1))))
        c.run(1)
        if os.environ.get('BOSS_SCROLL_REUSE_COMBAT')=='1':
            camera_seen.add((c.word(0xf700),c.word(0xf704)))
            for slot in(0x3c00,0x4e00):
                packet=(slot,c.word(slot+2),c.word(slot+4))
                if not c.word(slot)&0x10 or packet in scroll_seen:continue
                used=c.word(slot+12);assert 0x400<=used<=4608
                p=slot+0x400;end=slot+used;found=False
                while p<end:
                    length=c.word(p);command=ptr(p+4);p+=8
                    if length!=65535:
                        assert not length&1 and p+length<=end
                        found|=command==0x7c000003;p+=length
                assert p==end
                scroll_seen.add(packet);scroll_full+=found;scroll_omitted+=not found
        if timing:timing.sample(c.byte(bodies[0]+8+0x25)if bodies else "ending")
        held=bool(c.byte(0xd4d3))
        if held:held_seen=True
        elif held_seen and len(release_frames)<8:release_frames.append(frame)
        def onscreen(a):
            x=(c.word(a+16)-c.word(0xf700)+32768)%65536-32768
            y=(c.word(a+20)-c.word(0xf704)+32768)%65536-32768
            return 0<=x<320 and 0<=y<224
        both_visible+=int(onscreen(0xd000)and onscreen(0xd4a0))
        if hits and c.byte(0xff8d)==0:
            finished=True;break
    if not finished:
        c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
        assert c.dll.retro_serialize(buf,size)
        (ROOT/f'TEMPfolder/bbz-combat-stall-mode{os.environ.get("BOSS_TEST_MODE","1")}.state').write_bytes(buf.raw)
    # A completed fight must restore ordinary follower control in the hub.
    if finished:c.run(480)
    owned_exit=combat_finish(c,owned_entry,2) if finished else None
    pictures.take('exit',defeat=finished)
    released=not c.byte(0xd033) and not c.byte(0xd4d3)
    if timing:timing_report=timing.result()
    report=dict(sealed_scroll_streams_full=scroll_full,sealed_scroll_streams_omitted=scroll_omitted,camera_positions_observed=len(camera_seen),peak_static_compound_nodes=static_peak,peak_dynamic_compound_nodes=compact_peak,owned_entry=owned_entry,owned_exit=owned_exit,mode=int(os.environ.get("BOSS_TEST_MODE","1")),selected_placeholder_identity=c.byte(0xff97),rom_sha256=hashlib.sha256(raw).hexdigest(),diagnostic_boss_drawing_disabled=diagnostic,
        guided_player_positions=True,health_and_phases_not_modified=True,player_flash_timers_held_for_collision_isolation=True,hits=hits,fight_placeholder_identity=fight_identity,fight_party_mode=fight_party_mode,
        damage_window_frames=windows,frames=frame+1,defeat_transition_requested=finished,
        visual_and_timing_not_established=True,partner_released_after_defeat=released,held_partner_observed=held_seen,release_frames_before_hub=release_frames,both_players_visible_frames=both_visible,
        final_controls=[c.byte(0xd033),c.byte(0xd4d3)],native_updates=c.word(0xfe04),renderer_words=[c.word(a)for a in(0xf580,0xf582,0xf584,0xf59a,0xf59c,0xf59e,0xf5b0,0xf5b2)],
        final_player_routines=[c.byte(0xd005),c.byte(0xd4a5)],
        final_source_bodies=[dict(a=a,phase=c.byte(a+8+0x25),health=c.byte(a+8+0x34),cooldown=c.byte(a+8+0x35))for a in bodies],
        final_source_root=[c.byte(0x9e80+i)for i in range(24)])
    (ROOT/'32x/generated/test-bbz-boss-combat.json').write_text(json.dumps(report,indent=2)+'\n')
    (ROOT/f'32x/generated/test-bbz-boss-combat-mode-{report["mode"]}.json').write_text(json.dumps(report,indent=2)+'\n')
    if timing:
        report['busy_timing']=timing_report
        (ROOT/'32x/generated/test-bbz-busy-timing.json').write_text(json.dumps(report,indent=2)+'\n')
        assert timing_report['passed'],timing_report
    print(json.dumps(report),flush=True)
    expected=int(os.environ.get('BOSS_TEST_MODE','1'));assert fight_identity==(expected if expected>=6 else 0) and fight_party_mode==(0 if expected>=6 else expected),report
    if os.environ.get('BOSS_SCROLL_REUSE_COMBAT')=='1':assert scroll_full>0 and scroll_omitted>0 and len(camera_seen)>1,report
    if os.environ.get('BOSS_STATIC_COMPACT_COMBAT')=='1':assert static_peak>0,report
    if os.environ.get('BOSS_COMPACT_COMBAT')=='1':assert compact_peak>0,report
    assert finished and previous==0 and len(hits)==8 and released,report

if __name__=='__main__':
    try:main();sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
