"""Use normal movement to exercise standalone arena sides and floor safety."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
STAGES={2:0x204,3:0x304,4:0x404,5:0x604}

def main(encounter,mode):
    rom=Path(os.environ['ENGINE_TEST_ROM']);image=rom.read_bytes();em.test_rom=lambda:image
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,mode)
    for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
    c.byte(0xffcd,0);c.word(0xff00,0);c.byte(0xff8d,encounter)
    c.word(0xfe10,STAGES[encounter]);c.word(0xfe02,1)
    live=0
    for _ in range(1800):
        c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
        live=live+1 if c.byte(0xf600)==12 and c.byte(0xd005)==2 else 0
        if live==120:break
    assert live==120
    limits={n:address(n)&65535 for n in('v_limitleft2','v_limitright2')}
    rows=[]
    for direction in(7,6):
        minimum=65535;maximum=0;c.buttons={direction}
        for frame in range(600):
            c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
            assert c.byte(0xff8d)==encounter and c.byte(0xd005)==2,('Death or encounter exit at edge',encounter,direction,frame,c.byte(0xd005))
            if frame%120==0:print('PROBE',direction,frame,[c.word(a)for a in(0xd010,0xd014,0xd018,0xd01a,0xd01c)],'flags',[c.byte(a)for a in(0xd02a,0xd033,0xd024,0xa287,0xa2a5)],'proxyvel',[c.word(a)for a in(0xa298,0xa29a,0xa29c,0xa29e)],flush=True)
            x=c.word(0xd010);minimum=min(minimum,x);maximum=max(maximum,x)
            left=c.word(limits['v_limitleft2']);right=c.word(limits['v_limitright2'])+320
            assert left<=x<=right,('Escaped arena',encounter,direction,frame,x,left,right)
        c.buttons.clear();rows.append(dict(direction='right'if direction==7 else'left',frames=600,x_min=minimum,x_max=maximum,no_death=True))
    (ROOT/"TEMPfolder/ssz-left-blocked-native.ram").write_bytes(bytes(c.byte(i)for i in range(65536)))
    c.buttons={6,8};c.run(2);c.buttons={6};c.run(180);c.buttons.clear()
    print('JUMP_LEFT',c.word(0xd010),c.word(0xd014),c.byte(0xd02a),c.byte(0xd033),flush=True)
    c.save_frame(str(ROOT/"TEMPfolder/ssz-left-blocked.png"))
    result=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=encounter,mode=mode,real_directional_input=True,damage_protection=True,position_not_pinned=True,sides=rows,timing_and_defeat_not_established=True)
    (ROOT/f'32x/generated/test-boss-arena-edges-{encounter}-{mode}.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

if __name__=='__main__':
    try:main(int(sys.argv[1]),int(sys.argv[2]));sys.stdout.flush();os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
