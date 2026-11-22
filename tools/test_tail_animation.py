"""Check Sonic 2 tail direction and animation timing in the running engine."""
import struct
import subprocess
import sys
import test_sound as em
import test_players as players
from test_objects import long, clear_dynamic


def main():
    original=em.test_rom
    base=em.hook_base()+0x1000
    (em.OUT/'tail-animation-hook.asm').write_text(f''' org ${base:X}
 jsr (${em.address('TailsTail'):X}).l
 addq.w #1,($FFFFF5B0).w
 rts
''')
    result=subprocess.run([str(em.ROOT/'asm68k.exe'),'/p','/o','ae-',
        'sound/s3k/generated/tail-animation-hook.asm,sound/s3k/generated/tail-animation-hook.bin'],cwd=em.ROOT,capture_output=True)
    assert result.returncode==0,result.stdout
    def rom():
        data=bytearray(original())
        data.extend(bytes(base-len(data)))
        data.extend((em.OUT/'tail-animation-hook.bin').read_bytes())
        struct.pack_into('>I',data,0x1a4,len(data)-1)
        struct.pack_into('>H',data,0x18e,sum(int.from_bytes(data[i:i+2],'big') for i in range(0x200,len(data),2))&65535)
        return bytes(data)
    em.test_rom=rom
    players.DLL=sys.argv[1]
    core=players.boot(2)
    parent=0xd000
    tail=parent+17*0x4a
    try:
        clear_dynamic(core)
        long(core,parent,em.address('TTZ_Return')) # Freeze the body for controlled velocity/status fixtures.
        long(core,tail,base)
        core.word(parent+0x14,0xd00)
        core.word(parent+0x18,0)
        core.word(parent+0x1a,0)
        core.byte(parent+0x2d,0)
        def step(count=1):
            for _ in range(count):
                before=core.word(0xf5b0)
                for _ in range(6):
                    core.run(1)
                    if core.word(0xf5b0)!=before:
                        break
                else:
                    raise AssertionError('Tail update did not execute')
                assert core.word(0xf5b0)==(before+1)&65535
        core.byte(parent+0x20,5) # Wait / idle.
        core.byte(parent+0x2a,0)
        core.byte(tail+0x30,255)
        step()
        assert core.byte(tail+0x22)==9 and core.byte(tail+0x24)==7
        step(7)
        assert core.byte(tail+0x22)==9
        step()
        assert core.byte(tail+0x22)==10 and core.byte(tail+0x24)==7
        print('Idle swish: eight updates per frame PASS')
        core.byte(parent+0x20,2) # Jump / rolling directional tails.
        for facing in (0,1):
            for vy in (-0x600,0x600):
                core.byte(parent+0x2a,facing|2)
                core.word(parent+0x1a,vy)
                step()
                expected=(3 if vy>0 else 0)^facing
                assert core.byte(tail+4)&3==expected, (facing,vy,core.byte(tail+4))
                assert 0x51<=core.byte(tail+0x22)<=0x54
                in_air=core.byte(tail+4)&3
                core.byte(parent+0x2a,facing)
                step()
                assert core.byte(tail+4)&3==in_air, 'Airborne status changed the tail flip'
        print('Up/down jump direction, both facings: PASS')
        core.save_frame('test-tails-jump-direction.png')
    finally:
        players.close(core)


if __name__=='__main__':main()
