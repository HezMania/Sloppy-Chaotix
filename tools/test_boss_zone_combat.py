"""Guided real player collisions against original SSZ/AA/CTTZ boss states.

No boss health, cooldown or phase is edited. Optional drawing suppression is
an explicitly labelled in-memory diagnostic, never a timing acceptance test.
"""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from boss_combat_timing import selected as timing_selected
from test_32x_sonic import address,patch_rom,wait_mapped_title
from test_level_entry import request_stage
from boss_combat_entry import enter as combat_enter,finish as combat_finish
from boss_gameplay_capture import Capture
ROOT=Path(__file__).resolve().parents[1]
CONFIG={3:(0x304,6,6),4:(0x404,2,0x14),5:(0x604,0x1E,0x12)}

def main(encounter):
    stage,kind,health_offset=CONFIG[encounter]
    raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();image=bytearray(raw)
    diagnostic=os.environ.get('BOSS_DIAGNOSTIC_NO_QUEUE')=='1'
    if diagnostic:
        at=address('CB_Queue');patch_rom(image,at,bytes.fromhex('4E75'))
        struct.pack_into('>H',image,0x18E,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
    em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);wait_mapped_title(c);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,0 if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else int(os.environ.get("BOSS_TEST_MODE","1")));c.byte(0xff97,int(os.environ.get("BOSS_TEST_MODE","1")) if int(os.environ.get("BOSS_TEST_MODE","1"))>=6 else 0);c.byte(0xffe3,0);c.word(0xfff6,0);c.byte(0xffcd,0);c.word(0xff00,0)
    # Match the boss level-select entry, including source time_of_day alias.
    for a in (0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    owned_entry=combat_enter(c,stage,encounter)
    pictures=Capture(c,encounter,int(os.environ.get('BOSS_TEST_MODE','1')));pictures.take('entry')
    callback=address('CB_Actor');work=address('CB_Work')&65535;roll=address('id_Roll')
    hits=[];previous=8;targets_seen=0;finished=False;states=set();fight_identity=None;fight_party_mode=None;compact_peak=0
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    timing=timing_selected(c,encounter)
    for frame in range(int(os.environ.get("BOSS_TEST_FRAMES","12000"))):
        c.word(0xd034,127);c.word(0xd4d4,123)
        targets=[a+8 for a in range(0xd940,0xf500,74)if ptr(a)==callback and c.word(a+14)==0x110 and c.byte(a+8+0x24)==kind]
        if c.byte(0xf600)==12 and c.byte(0xff8d)==encounter and targets:
            if fight_identity is None:fight_identity=c.byte(0xff97);fight_party_mode=c.word(0xff84)
            health=c.word(work+health_offset)
            if health<previous:
                hits.append(dict(frame=frame,health=health));previous=health
                pictures.take('hit-'+str(health),health=health)
            new_states={c.byte(b+0x25)for b in targets}-states
            for phase in sorted(new_states):pictures.take('phase-'+str(phase),phase=phase,health=health)
            targets_seen+=1;states.update(c.byte(b+0x25)for b in targets)
            b=targets[0]
            c.word(0xd010,c.word(b+8));c.word(0xd014,c.word(b+12)-16)
            c.byte(0xd02A,c.byte(0xd02A)|6)
            c.byte(0xd01E,14);c.byte(0xd01F,7)
            c.byte(0xd020,roll)
            c.word(0xd018,0);c.word(0xd01A,0x200)
        if timing:timing.prepare_burst(bool(hits))
        c.run(1)
        if owned_entry:assert not c.word(0x7bac),('Owned combat fault',frame,c.word(0x7bac))
        count=c.word(0xf590)
        compact_peak=max(compact_peak,sum(c.word(0xc804+i*6)&0xfc07==0xc003 and c.word(0xc80a+i*6)&0xc4ff==0xc4ff for i in range(max(0,min(128,count)-1))))
        if timing:timing.sample(c.byte(targets[0]+0x25)if targets else "ending")
        if hits and c.byte(0xff8d)==0:
            finished=True;break
    owned_exit=combat_finish(c,owned_entry,encounter) if finished else None
    pictures.take('exit',defeat=finished)
    report=dict(peak_compact_compound_nodes=compact_peak,owned_entry=owned_entry,owned_exit=owned_exit,mode=int(os.environ.get("BOSS_TEST_MODE","1")),selected_placeholder_identity=c.byte(0xff97),rom_sha256=hashlib.sha256(raw).hexdigest(),encounter=encounter,
        diagnostic_boss_drawing_disabled=diagnostic,guided_player_positions=True,
        health_and_phases_not_modified=True,player_flash_timers_held_for_collision_isolation=True,hits=hits,fight_placeholder_identity=fight_identity,fight_party_mode=fight_party_mode,frames=frame+1,
        target_frames=targets_seen,target_states=sorted(states),defeat_transition_requested=finished,
        visual_and_timing_not_established=True,
        final_work_words=[c.word(work+i)for i in range(0,26,2)],
        final_actors=[dict(a=a,kind=c.word(a+14),class_=c.word(a+8+0x24),phase=c.word(a+8+0x26),xy=[c.word(a+16),c.word(a+20)])for a in range(0xd940,0xf500,74)if ptr(a)==callback],
        final_player=[c.word(0xd010),c.word(0xd014),c.byte(0xd020),c.byte(0xd024)],
        final_proxy=[c.word(0xa288),c.word(0xa28c),c.byte(0xa2a5)],
        final_camera=[c.word(0xa340+i)for i in range(0,24,2)])
    (ROOT/f'32x/generated/test-zone-boss-combat-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
    (ROOT/f'32x/generated/test-zone-boss-combat-{encounter}-mode-{report["mode"]}.json').write_text(json.dumps(report,indent=2)+'\n')
    if timing:
        report['busy_timing']=timing.result()
        (ROOT/f'32x/generated/test-zone-busy-timing-{encounter}.json').write_text(json.dumps(report,indent=2)+'\n')
        assert report['busy_timing']['passed'],report['busy_timing']
    print(json.dumps(report),flush=True)
    if os.environ.get('BOSS_COMPACT_COMBAT')=='1':assert compact_peak>0,report
    expected=int(os.environ.get('BOSS_TEST_MODE','1'));assert fight_identity==(expected if expected>=6 else 0) and fight_party_mode==(0 if expected>=6 else expected),report
    assert finished and previous==0 and len(hits)==8,report

if __name__=='__main__':
    try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
