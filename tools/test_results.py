"""Results-card graphics must coexist with both players and the HUD."""
import struct
import subprocess
import sys
import test_sound as em
from test_players import boot, close
import test_players


def main():
    test_players.DLL=sys.argv[1]
    original=em.test_rom
    base=em.hook_base()+0x1000
    (em.OUT/'results-hook.asm').write_text(f''' org ${base:X}
 tst.b ($FFFFF5B0).w
 beq.s done
 clr.b ($FFFFF5B0).w
 jsr (${em.address('GotThroughAct'):X}).l
done:
 jmp (${em.hook_base():X}).l
''')
    result=subprocess.run([str(em.ROOT/'asm68k.exe'),'/p','/o','ae-',
        'sound/s3k/generated/results-hook.asm,sound/s3k/generated/results-hook.bin'],cwd=em.ROOT,capture_output=True)
    assert result.returncode==0,result.stdout
    def rom():
        data=bytearray(original())
        data.extend(bytes(base-len(data)))
        data.extend((em.OUT/'results-hook.bin').read_bytes())
        struct.pack_into('>I',data,em.address('VBla_Music')+2,base)
        struct.pack_into('>I',data,0x1a4,len(data)-1)
        struct.pack_into('>H',data,0x18e,sum(int.from_bytes(data[i:i+2],'big') for i in range(0x200,len(data),2))&65535)
        return bytes(data)
    em.test_rom=rom
    for mode in (0,1,2,3):
        core=boot(mode,0x100)
        try:
            core.byte(0xf5b0,1)
            core.run(100)
            obj=0xd000+23*0x4a
            assert core.byte(obj+0x22)==(9 if mode>=2 else 0)
            assert core.word(obj+0xa)==0x8400
            assert core.byte(0xf600)==12
            core.save_frame(f'test-results-player-{mode}.png')
            print(f'Mode {mode}: results card and player graphics PASS')
        finally:
            close(core)


if __name__=='__main__':main()
