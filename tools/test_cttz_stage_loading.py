"""Shipping-ROM entry, menu choices, retry/progression and baseline gameplay speed."""
import json,os,struct,sys,traceback,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def scenario(region):
    em.test_rom=lambda:Path(os.environ.get('CTTZ_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    def blank(a):
        for i in range(74):c.byte(a+i,0)
    def long(a,value):c.word(a,value>>16);c.word(a+2,value)
    def tap(button):c.buttons.add(button);c.run(2);c.buttons.clear();c.run(24)
    def menu():
        if c.byte(0xf600)!=4:c.word(0xfe02,0);c.byte(0xf600,4);c.run(480)
        tap(5);tap(5);tap(3);assert c.word(0xa822)==1
    c.run(720)
    assert [c.byte(0xffd8+i) for i in range(5)]==[2]*5
    results=[];metadata=json.loads((ROOT/'levels/cttz-import.json').read_text())['levels']
    for n in range(5):
        for time in range(0,8,2):
            menu();c.word(0xa820,24+n)
            for _ in range(((time-c.byte(0xffd8+n))&6)//2):tap(7)
            assert c.byte(0xffd8+n)==time
            tap(3);c.run(600)
            assert c.word(0xfe10)==0x600+n and c.word(0xffd6)==time,('Wrong menu entry',n,time,hex(c.word(0xfe10)))
            assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Failed stage entry',n,time,c.byte(0xfc44),c.byte(0xf600))
            b=metadata[n*2]['bounds']
            assert c.word(0xf72a)==b[4] and c.word(0xf72e)==b[6],('Camera bounds',n)
            base=c.word(0xfe04);c.run(120);updates=(c.word(0xfe04)-base)&65535
            assert updates>=119,('Entry gameplay timing/fault',n,time,updates,c.byte(0xfc44))
            c.word(0xfe02,1);c.run(600)
            assert c.word(0xfe10)==0x600+n and c.word(0xffd6)==time
            # Exercise the existing results handoff without requiring a route skip.
            c.byte(0xfe30,0);a=0xd000+23*74;blank(a);long(a,address('GotThroughCard'));c.byte(a+5,10);c.run(520)
            if n<4:assert c.word(0xfe10)==0x601+n and c.word(0xffd6)==time
            else:assert c.byte(0xf600)==4
            results.append(dict(level=n+1,time=time,entry_updates=updates))
            print('Checked',n+1,time,flush=True)
    image=em.test_rom()
    report=dict(region=region,rom_sha256=hashlib.sha256(image).hexdigest(),variants=results,menu=True,retry=True,progression=True)
    (ROOT/f'32x/generated/test-cttz-stage-loading-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
