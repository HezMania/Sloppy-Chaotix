"""Compare optimized collisions with the full native scan in an instrumented ROM."""
import hashlib,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'32x/generated'

def scenario(mode):
    base=0x7ff00
    hook=OUT/'collision-hook.asm'
    hook.write_text(f""" org ${base:X}
 tst.w ($FFFFCFD8).w
 beq.w done
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${address('BuildCollisionCandidates'):X}).l
 lea ($FFFFD000).w,a0
 tst.w ($FFFFCFDA).w
 beq.s actor
 lea ($FFFFD4A0).w,a0
actor:
 move.w ($FFFFCFDC).w,d0
 add.w d0,$10(a0)
 move.w ($FFFFCFDE).w,d0
 add.w d0,$14(a0)
 {'add.w #128,($FFFFA200).w' if mode!='fast' else 'nop'}
 {'add.w #128,($FFFFA204).w' if mode!='fast' else 'nop'}
 jsr (${address('ReactToItem'):X}).l
 clr.w ($FFFFCFD8).w
 movem.l (sp)+,d0-d7/a0-a6
done:
 rts
""")
    r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',f'{hook},{OUT/"collision-hook.bin"}'],capture_output=True)
    assert r.returncode==0,r.stdout+r.stderr
    rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());code=(OUT/'collision-hook.bin').read_bytes()
    assert len(code)<=256 and rom[base:base+256]==bytes([255])*256,'Test hook padding is occupied'
    rom[base:base+len(code)]=code
    if mode=='reference':
        start=address('ReactToItem');end=address('React_Monitor')
        pos=rom.find(bytes.fromhex('0c0000476700'),start,end)
        assert pos>=0,'Cannot locate the optimized ring dispatch'
        rom[pos+3]=0xff # the original general shape path, not the ring shortcut
    struct.pack_into(">H",rom,0x18e,sum(struct.unpack_from(">H",rom,i)[0] for i in range(0x200,len(rom),2))&65535)
    emulator.test_rom=lambda:bytes(rom)
    core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
    core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
    def long(a,v):core.word(a,v>>16);core.word(a+2,v)
    def blank(a):
        for i in range(0x4a):core.byte(a+i,0)
    ret=address('TTZ_Return');tails=0xd4a0
    for slot in range(128):blank(0xd000+slot*0x4a)
    for a in (0xd000,tails):long(a,ret)
    core.run(3)
    wrapper=0xd000+31*0x4a;long(wrapper,base)
    core.byte(0xf744,1);core.word(0xf700,0);core.word(0xf704,0)
    core.word(0xf76e,0);core.word(0xff84,1)
    rng=random.Random(818);results=[];duck=address('fr_Duck')&255
    for case in range(512):
        actor=tails if case&1 else 0xd000
        for a in (0xd000,tails):
            long(a,ret);core.word(a+16,512);core.word(a+20,1536)
            core.byte(a+5,2);core.byte(a+0x1e,(15,19,38)[case%3]);core.byte(a+0x1f,9)
            core.byte(a+0x2a,2);core.byte(a+0x22,duck if case%7==0 else 0)
            core.byte(a+0x20,2 if case%3==0 else 0);core.word(a+0x34,90 if case%11==0 else 0)
            core.word(a+0x18,0x100);core.word(a+0x1a,0x200)
        core.word(0xfe20,8);core.byte(0xfe2c,0);core.byte(0xfe2d,0)
        for j in range(32,128):
            a=0xd000+j*0x4a;blank(a);long(a,ret)
            core.byte(a+4,0x84);core.byte(a+0x28,0x47 if j%2 else 0x41+(j+case)%36);core.byte(a+5,2)
            core.word(a+16,512+rng.randint(-160,160));core.word(a+20,1536+rng.randint(-128,128))
        core.word(0xcfda,case&1);core.word(0xcfdc,(-33,-32,-1,0,1,32,33)[case%7]);core.word(0xcfde,(-33,-32,0,32,33)[case%5])
        core.word(0xcfd8,1)
        for _ in range(4):
            core.run(1)
            if not core.word(0xcfd8):break
        assert core.word(0xcfd8)==0,'Collision hook did not run'
        results.append([core.byte(0xd000+j*0x4a+5) for j in range(32,128)]+[core.word(actor+0x18),core.word(actor+0x1a),core.byte(actor+5)])
    (OUT/f'collision-{mode}.json').write_text(json.dumps(results))
    return dict(cases=len(results),digest=hashlib.sha256(json.dumps(results).encode()).hexdigest())

if __name__=='__main__':
    try:
        if len(sys.argv)>1:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
        report={}
        for mode in ('fast','scan','reference'):
            r=subprocess.run([sys.executable,__file__,mode],capture_output=True,text=True,cwd=ROOT)
            assert r.returncode==0,r.stdout+r.stderr
            report[mode]=json.loads(next(x[7:] for x in r.stdout.splitlines() if x.startswith('REPORT ')))
        assert len({x['digest'] for x in report.values()})==1,report
        print(json.dumps(dict(cases=512,dense_objects=96,characters=2,collision_shapes=36,teleport_fallback=True,full_scan_and_original_ring_path_match=True)))
    except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
