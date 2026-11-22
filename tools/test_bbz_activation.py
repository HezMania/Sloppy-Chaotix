"""Exercise vertical placement return routes and progression through all five acts."""
import json,os,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
    emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    rings={address('Rings'),address('RingsRegular')}
    respawn=address('obRespawnNo')&65535
    visits=0
    for act in range(5):
        core.word(0xfe10,0x200+act);core.word(0xfe02,1);core.run(480)
        core.byte(0xf744,1)
        for slot in (0,16):long(0xd000+slot*0x4a,address('TTZ_Return'))
        # Traverse two floors, leave horizontally, and return to the original floor.
        for x,y in ((64,1408),(64,0),(64,2304),(1088,2304),(64,1408),(64,0)):
            core.word(0xf700,x);core.word(0xf704,y)
            for slot in (0,16):
                a=0xd000+slot*0x4a;core.word(a+16,x+160);core.word(a+20,y+100)
            core.run(12)
            identities=set();positions=set()
            for slot in range(32,128):
                a=0xd000+slot*0x4a;fn=core.word(a)<<16|core.word(a+2)
                # Read the engine's actual respawn field (the S3K memory format).
                identity=core.byte(a+respawn)
                if not fn or not identity:continue
                if fn in rings:
                    key=(identity,core.word(a+16),core.word(a+20))
                    assert key not in positions,('Duplicate ring on return',act,key)
                    positions.add(key)
                else:
                    assert identity not in identities,('Duplicate placement',act,identity)
                    identities.add(identity)
            visits+=1
        # Invoke the normal results transition, keeping bonus-stage flags clear.
        core.byte(0xfe30,0);a=0xd000+23*0x4a
        for i in range(0x4a):core.byte(a+i,0)
        long(a,address('GotThroughCard'));core.byte(a+5,10)
        core.run(520)
        if act<4:
            assert core.word(0xfe10)==0x201+act and core.byte(0xf600)==12,('Progression',act,hex(core.word(0xfe10)),core.byte(0xf600))
        else:assert core.byte(0xf600)==4,'Final level did not return to title'
    return dict(vertical_return_visits=visits,no_duplicate_placements=True,all_five_results_transitions=True)

if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
