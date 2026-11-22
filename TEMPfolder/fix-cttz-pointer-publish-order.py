from pathlib import Path
p=Path('32x/sh2.asm');s=p.read_text();old='''SlaveStageRead:
        mov.l #$20004020,r4
        mov.l @r4,r0
        mov.l #$20000000+StageCommitted,r4
        mov.l r0,@r4
        mov.l #$2000402C,r4
        mov.l @r4,r0
        mov.l #$20000000+CTTZResidentSource,r4
        mov.l r0,@r4
        bra SlaveHudAck''';new='''SlaveStageRead:
        ; The master can observe StageCommitted before the native ACK returns.
        ; Publish the dependent resident pointer before the stage identity.
        mov.l #$2000402C,r4
        mov.l @r4,r0
        mov.l #$20000000+CTTZResidentSource,r4
        mov.l r0,@r4
        mov.l #$20004020,r4
        mov.l @r4,r0
        mov.l #$20000000+StageCommitted,r4
        mov.l r0,@r4
        bra SlaveHudAck''';assert old in s;s=s.replace(old,new);p.write_bytes(s.encode('ascii'))
