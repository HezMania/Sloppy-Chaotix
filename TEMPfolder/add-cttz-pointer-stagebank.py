from pathlib import Path
p=Path('32x/boot.asm');s=p.read_text();needle='''        move.l d2,($A15120).l
        clr.l ($A15124).l ; release the slave startup handshake''';new='''        move.l d2,($A15120).l
        move.l #$02000000+CTTZ_32XBank,($A1512C).l ; transition-only native-resolved ROM pointer
        clr.l ($A15124).l ; release the slave startup handshake''';assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
p=Path('32x/sh2.asm');s=p.read_text();needle='''        mov.l #$20000000+StageCommitted,r4
        mov.l r0,@r4
        bra SlaveHudAck''';new='''        mov.l #$20000000+StageCommitted,r4
        mov.l r0,@r4
        mov.l #$2000402C,r4
        mov.l @r4,r0
        mov.l #$20000000+CTTZResidentSource,r4
        mov.l r0,@r4
        bra SlaveHudAck''';assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
p=Path('32x/object-bank.asm');s=p.read_text();needle='''        and #15,r0
        cmp/eq #5,r0''';new='''        and #15,r0
        cmp/eq #6,r0
        bf ObjectCheckMMStage
        mov #6,r4
        bra ObjectBankSelected
        nop
ObjectCheckMMStage:
        cmp/eq #5,r0''';assert needle in s;s=s.replace(needle,new)
needle='''        mov r4,r0
        add #-2,r0
        shll2 r0
        mov.l #ObjectResidentSources,r1
        mov.l @(r0,r1),r1
        mov.l #BGPalette,r5''';new='''        mov r4,r0
        cmp/eq #6,r0
        bf ObjectFixedResidentSource
        mov.l #$20000000+CTTZResidentSource,r1
        mov.l @r1,r1
        bra ObjectResidentSourceReady
        nop
ObjectFixedResidentSource:
        add #-2,r0
        shll2 r0
        mov.l #ObjectResidentSources,r1
        mov.l @(r0,r1),r1
ObjectResidentSourceReady:
        mov.l #BGPalette,r5''';assert needle in s;s=s.replace(needle,new);s+='\n; Written by the slave at stage exchange, read uncached by the master.\nCTTZResidentSource: dc.l 0\n';p.write_bytes(s.encode('ascii'))
