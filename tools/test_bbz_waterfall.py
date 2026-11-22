"""Check all original waterfall phases in all five levels and four times."""
import json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def scenario(region):
    em.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
    c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
    c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
    ref=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes();results=[]
    for level in range(5):
      for time in range(4):
        c.word(0xff86,time*2);c.word(0xfe10,0x200+level);c.word(0xfe02,1);c.run(480)
        c.byte(0xf7c8,1);c.byte(0xf744,1)
        sequences=[]
        p=0x2b6c5e+time*2;q=p+struct.unpack_from('>h',ref,p)[0]
        for i in range(3):
          a=q+struct.unpack_from('>H',ref,q+i*2)[0];dest=struct.unpack_from('>H',ref,a)[0];a+=2;seq=[]
          while True:
            color=struct.unpack_from('>H',ref,a)[0];a+=2
            if color==0xffff:break
            duration=struct.unpack_from('>H',ref,a)[0];a+=2;seq.extend([color]*duration)
          sequences.append((dest,seq))
        seen=[set() for _ in range(3)]
        for tick in range(max(len(s) for _,s in sequences)+2):
          c.run(1)
          for i,(dest,seq) in enumerate(sequences):
            phase=c.word(0xf650+i*2);actual=c.word(0xfb00+dest)
            assert actual==seq[(phase-1)%len(seq)],(level,time,tick,i,phase,hex(actual))
            seen[i].add(actual)
        assert all(len(s)>=3 for s in seen)
        before=[c.word(0xf650+i*2) for i in range(3)]
        c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
        paused=[c.word(0xf650+i*2) for i in range(3)];c.run(20)
        assert paused==[c.word(0xf650+i*2) for i in range(3)]
        c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
        results.append(dict(level=level+1,time=time*2,unique_colors=list(map(len,seen))))
    report=dict(region=region,cases=results,original_sequences=True,pause=True)
    (ROOT/f'32x/generated/test-bbz-waterfall-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
if __name__=='__main__':
    try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
