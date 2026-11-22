"""Exercise real pose-channel boundaries, full capacity, and dense/sparse changes."""
import json, os, re, struct, sys, traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
from test_ring_loss import RenderState

ROOT = Path(__file__).resolve().parents[1]


def scenario(region):
    emulator.test_rom = lambda: (ROOT/'sonic-engine.32x').read_bytes()
    c = emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll', region=region)
    def long(a,v): c.word(a,v>>16);c.word(a+2,v)
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    c.word(0xff84,0);long(0xd000,address('TTZ_Return'));c.run(4);c.byte(0xf744,1)
    for a in range(0xd04a,0xf500):c.byte(a,0)
    state=RenderState(c)
    listing=(ROOT/'32x/generated/sh2.lst').read_text()
    labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff
            for n in ('ObjectCommitted','ObjectCommittedCount')}
    def committed():
        state.sample();raw=state.buffer.raw;offset=12
        while offset+5<state.size:
            kind,size=struct.unpack_from('<BI',raw,offset);offset+=5
            if kind==36:
                data=raw[offset:offset+size];ram=bytearray(size)
                ram[::2]=data[1::2];ram[1::2]=data[::2]
                count=struct.unpack_from('>I',ram,labels['ObjectCommittedCount'])[0]
                return count,bytes(ram[labels['ObjectCommitted']:labels['ObjectCommitted']+count*6])
            offset+=size
        raise AssertionError('Missing committed object poses')
    failures=c.word(0xf59c);results=[]
    for generation,count in enumerate((15,16,17,17,31,32,127,128,128,8,0,16,1)):
        # A stationary callback submits the fixture via the regular frame
        # publisher. Offscreen positions isolate transfer capacity from fill rate.
        code=struct.pack('>HHHHHHHIHHIHH',0x31fc,count,0xf590,0x31fc,1,0xf594,
                         0x21fc,0xffffffff,0xcfd0,0x21fc,0xffffffff,0xcfd4,0x4e75)
        for i,b in enumerate(code):c.byte(0xf5c0+i,b)
        expected=b''.join(struct.pack('>HHH',500+generation*3+i,300+i,0x1801+(i%8)) for i in range(count))
        for i,b in enumerate(expected):c.byte(0xc800+i,b)
        long(0xd000,0xfff5c0);c.run(12)
        actual_count,actual=committed()
        padded=count if count>=16 else (count+1)&~1
        assert actual_count==padded,(count,actual_count)
        assert actual[:len(expected)]==expected,('Corrupt pose packet',count,generation)
        assert not any(actual[len(expected):]),('Nonzero padding pose',count)
        assert c.word(0xf59c)==failures,('Pose-channel timeout',count)
        results.append(dict(count=count,generation=generation,verified=True))
    report=dict(region=region,cases=results,transfer_failures=0)
    (ROOT/f'32x/generated/test-object-transfer-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


if __name__=='__main__':
    try:
        print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
