"""Select the published boss rows with actual menu/controller navigation."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address,wait_mapped_title
ROOT=Path(__file__).resolve().parents[1]
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)

def main(encounter,mode):
    image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
    # Do not silently bypass the menu gate with an in-memory patch.
    listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
    import re
    enabled=re.search(r'=([0-9A-F]+)[^\n]*\bCB_MenuEnabled:',listing)
    assert enabled and int(enabled[1],16)==1,'Candidate still gates the new menu rows'
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    expect_owned=os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1'
    owned_checks=[]
    def owned_snapshot(phase):
        if not expect_owned:return
        def lng(a):return c.word(a)<<16|c.word(a+2)
        for _ in range(600):
            assert not c.word(0x7bac),('Preview pipeline fault',phase,hex(c.word(0x7bac)))
            if c.word(0xf5aa)==0x4250 and c.word(0x7b82)==2 and c.word(0x7bae) and lng(0x7bb4)>=3:break
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        else:raise AssertionError(('Preview did not enable owned rendering',phase))
        assert c.word(0x7bda)==1 and c.byte(0x7d79)==1,('Preview defaults missing',phase)
        before=lng(0x7bb4);ticket=c.word(0x7ba4);epoch=c.word(0x7ba6)
        for _ in range(90):
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
            assert not c.word(0x7bac) and c.word(0x7ba6)==epoch
        presented=(lng(0x7bb4)-before)&0xffffffff
        assert presented>=2 and (c.word(0x7ba4)-ticket)&65535==presented
        assert lng(0x7bb0)>=lng(0x7bb4)
        owned_checks.append(dict(phase=phase,owner=hex(c.word(0xf5aa)),mode=c.word(0x7b82),fifo=c.word(0x7bda),main_capture=c.byte(0x7d79),epoch=epoch,presented_ticket_advance=presented))
    def tap(button,settle=2):
        c.buttons.add(button);c.run(2);c.buttons.clear();c.run(settle)
    c.run(720);wait_mapped_title(c)
    c.word(0xff84,0 if mode>=6 else mode);c.byte(0xff97,mode if mode>=6 else 0)
    c.byte(0xffe3,0);c.word(0xfff6,0)
    for _ in range(3):tap(5)
    assert c.word(0xa820)==3
    tap(3,30);assert c.word(0xa822)==1
    row=34+encounter
    for _ in range(row):tap(5)
    assert c.word(0xa820)==row,('Wrong boss row',row,c.word(0xa820))
    c.save_frame(str(ROOT/f'32x/generated/boss-menu-{encounter}.png'))
    hold_a=os.environ.get('BOSS_MENU_HOLD_A','1')=='1'
    c.buttons={3,1}if hold_a else{3};c.run(2);c.buttons.clear()
    live=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if live==120:break
    assert live==120
    assert c.byte(0xff8d)==encounter and c.word(0xfe10)==STAGES[encounter-1]
    assert c.word(0xff84)==(0 if mode>=6 else mode) and c.byte(0xff97)==(mode if mode>=6 else 0) and c.byte(0xfffa)==int(hold_a)
    owned_snapshot('fresh_entry')
    if os.environ.get('BOSS_MENU_CAPTURE')=='1':
        c.save_frame(str(ROOT/f'TEMPfolder/super-stars-boss-entry-{encounter}-{mode}-{int(hold_a)}.png'))
    c.word(0xfe02,1)
    # This fixture checks menu/retry ownership, not unassisted survival. Keep
    # the same live-player protection used during the initial entry window.
    for _ in range(600):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
    assert c.byte(0xff8d)==encounter and c.word(0xfe10)==STAGES[encounter-1]
    owned_snapshot('retry')
    if os.environ.get('BOSS_MENU_CAPTURE')=='1':
        c.save_frame(str(ROOT/f'TEMPfolder/super-stars-boss-retry-{encounter}-{mode}-{int(hold_a)}.png'))
    # Exercise the existing paused exits through controller input as well as
    # checking that the selected encounter survives a native retry.
    tap(3)
    assert c.word(0xf63a),'Boss could not pause'
    exit_to_hub=os.environ.get('BOSS_MENU_EXIT_HUB')=='1'
    tap(1 if exit_to_hub else 0,600)
    if exit_to_hub:
        assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and not c.byte(0xff8d),'Paused A did not return to World Entrance'
    else:
        assert c.byte(0xf600)==4 and not c.byte(0xff8d),'Paused B did not return to title'
    result=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,row=row,mode=mode,real_menu_navigation=True,stage=hex(STAGES[encounter-1]),held_A_debug=hold_a,retry_preserves_encounter=True,owned_preview_required=expect_owned,owned_preview_checks=owned_checks,timing_not_established=True)
    result['paused_exit']='World Entrance'if exit_to_hub else'title'
    (ROOT/f'32x/generated/test-boss-level-select-{encounter}-{mode}{"-debug-off"if not hold_a else""}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),int(sys.argv[2]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
