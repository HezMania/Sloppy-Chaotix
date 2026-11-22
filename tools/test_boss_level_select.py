"""Select the published boss rows with actual menu/controller navigation."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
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
    def tap(button,settle=2):
        c.buttons.add(button);c.run(2);c.buttons.clear();c.run(settle)
    c.run(720);c.word(0xff84,0 if mode>=6 else mode);c.byte(0xff97,mode if mode>=6 else 0)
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
    c.word(0xfe02,1);c.run(600)
    assert c.byte(0xff8d)==encounter and c.word(0xfe10)==STAGES[encounter-1]
    result=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,row=row,mode=mode,real_menu_navigation=True,stage=hex(STAGES[encounter-1]),held_A_debug=hold_a,retry_preserves_encounter=True,timing_not_established=True)
    (ROOT/f'32x/generated/test-boss-level-select-{encounter}-{mode}{"-debug-off"if not hold_a else""}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),int(sys.argv[2]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
