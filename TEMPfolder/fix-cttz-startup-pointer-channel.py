from pathlib import Path
p=Path('32x/boot.asm');s=p.read_text();old='''        move.l #$02000000+CTTZ_32XBank,($A1512C).l ; transition-only native-resolved ROM pointer
        clr.l ($A15124).l ; release the slave startup handshake''';new='''        ; Replacing S_OK releases the slave; COMM4/6 cannot be overwritten by
        ; startup's COMM12/14 readiness markers before this stage is latched.
        move.l #$02000000+CTTZ_32XBank,($A15124).l''';assert old in s;s=s.replace(old,new);p.write_bytes(s.encode('ascii'))
p=Path('32x/sh2.asm');s=p.read_text();a=s.index('SlaveStageRead:\n');b=s.index('SlaveObjectsBulk:\n',a);block=s[a:b];assert '#$2000402C,r4' in block;block=block.replace('#$2000402C,r4','#$20004024,r4');s=s[:a]+block+s[b:];p.write_bytes(s.encode('ascii'))
