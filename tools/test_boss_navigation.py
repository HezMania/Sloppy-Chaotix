"""Live encounter retry, Debug Mode ownership and paused exits.

Native-callback encounter requests isolate lifecycle checks from menu routing.
Actual controller inputs operate Debug Mode and pause; no boss AI is replaced.
"""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from test_level_entry import request_stage
ROOT=Path(__file__).resolve().parents[1]
STAGES=(0x504,0x204,0x304,0x404,0x604,0x800,0x800)

def main(encounter,mode):
    rom=Path(os.environ['ENGINE_TEST_ROM']);image=rom.read_bytes();em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    def tap(key,after=2):
        c.buttons.add(key);c.run(2);c.buttons.clear();c.run(after)
    def ptr(a):return c.word(a)<<16|c.word(a+2)
    def wait_event(predicate,label,limit=240):
        for _ in range(limit):
            if predicate():return
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        raise AssertionError((label,encounter,mode,c.word(0xfe08),c.byte(0xf5af),c.word(0x7bac)))
    actor=address('EggBarrierActor' if encounter==1 else 'CB_Actor')
    def roots():
        return [a for a in range(0xd940,0xf500,74)if ptr(a)==actor and
                (encounter==1 and c.byte(a+8+0x24)==0 or
                 encounter==7 and c.word(a+8+6)==0x10 or
                 encounter not in(1,7) and c.word(a+8+6)==0x110 and c.byte(a+8+0x24)==0)]
    def settle():
        live=0
        for frame in range(1800):
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
            live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 and c.byte(0xff8d)==encounter else 0
            if live==120:
                if os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1':
                    assert c.word(0xf5aa)==0x4250 and c.word(0x7b82)==2 and c.word(0x7bda)==1 and c.byte(0x7d79)==1 and not c.byte(0xf5af) and not c.word(0x7bac) and ptr(0x7bb4)>0,('Preview ownership',encounter)
                return frame+1
        raise AssertionError(('No live encounter',encounter,c.byte(0xf600),c.byte(0xd005)))
    c.run(720);__import__('test_32x_sonic').wait_mapped_title(c);c.buttons={3,1};c.run(2);c.buttons.clear();c.run(480)
    assert c.byte(0xfffa)==1,'Held-A start did not enable debug'
    c.word(0xff84,0 if mode>=6 else mode);c.byte(0xff97,mode if mode>=6 else 0)
    c.byte(0xffe3,0);c.word(0xfff6,0)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    request_stage(c,STAGES[encounter-1],encounter=encounter);settle();print('ENTRY',encounter,roots(),flush=True)
    assert len(roots())==1,('Initial boss roots',roots())
    original=roots()[0]
    for repeat in range(3):
        print('DEBUG',encounter,repeat,flush=True)
        tap(0);wait_event(lambda:bool(c.word(0xfe08)),'B did not enter Debug Mode')
        c.run(8);tap(8);c.run(8)
        assert roots()==[original],('Debug placement duplicated/replaced root',repeat,roots(),original)
        tap(0);wait_event(lambda:not c.word(0xfe08),'B did not leave Debug Mode')
        assert roots()==[original]
        if os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1':
            # Debug flag clearance precedes cold renderer reconfiguration.
            # Issue the next fresh input only after active gameplay owns it.
            wait_event(lambda:c.word(0xf5aa)==0x4250 and c.word(0x7b82)==2 and not c.byte(0xf5af) and ptr(0x7bb4)>=20,'Debug ownership did not resume',600)
    print('RETRY',encounter,flush=True);request_stage(c,STAGES[encounter-1],encounter=encounter);settle();assert len(roots())==1
    tap(3);assert c.word(0xf63a)==1
    updates=c.word(0xfe04);c.run(10);assert c.word(0xfe04)==updates
    print('WORLD',encounter,flush=True);tap(1,480)
    assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and c.byte(0xff8d)==0,('Pause A',c.byte(0xf600),hex(c.word(0xfe10)),c.byte(0xff8d))
    assert not any(ptr(a)==actor for a in range(0xd940,0xf500,74))
    tap(3);assert c.word(0xf63a)==1;tap(0,240)
    assert c.byte(0xf600)==4 and not c.byte(0xff8d)
    result=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,mode=mode,debug_toggles_and_placements=3,one_root_preserved=True,retry=True,pause_A_world=True,pause_B_title=True,PicoDrive_only=True,automatic_preview_ownership=os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1',safe_native_callback_stage_request=True,async_debug_event_wait_no_retrigger=True,next_debug_input_after_owned_resume=True,NTSC_not_tested=True,scope='Direct-entry lifecycle with actual Debug/pause controls; menu, fight completion and timing are separate.')
    (ROOT/f'32x/generated/test-boss-navigation-{encounter}-{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),int(sys.argv[2]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
