; Global common-art codecs 5 byte-LZ4 and 6 palette-pair-LZ4.
; Both decode only resident SDRAM streams into the existing bounded pose caches.
CommonLZDecode:
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r9,@-r15
        mov #0,r12
        cmp/eq #6,r0
        bf CommonLZPrepared
        mov r7,r12
        add #16,r7
        shlr r2
CommonLZPrepared:
        sts.l pr,@-r15
        bsr CommonLZToken
        nop
        lds.l @r15+,pr
        mov.l @r15+,r9
        mov.l @r15+,r4
        mov.l @r15+,r3
        tst r12,r12
        bf CommonLZExpand
        bra SSZDecodedFinish
        nop
CommonLZExpand:
        mov r11,r2
        sub r8,r2
        mov r11,r10
        add r2,r10
        bra SSZExpandPairs
        nop
        lits
CommonLZToken:
        mov.b @r7+,r0
        extu.b r0,r0
        mov r0,r3
        and #15,r0
        mov r0,r4
        shlr2 r3
        shlr2 r3
        mov r3,r0
        cmp/eq #15,r0
        bf CommonLZLiteralReady
        mov.w #255,r5
CommonLZLiteralExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r3
        cmp/eq r5,r0
        bt CommonLZLiteralExtend
CommonLZLiteralReady:
        sub r3,r2
        tst r3,r3
        bt CommonLZAfterLiteral
CommonLZLiteral:
        mov.b @r7+,r0
        mov.b r0,@r11
        add #1,r11
        dt r3
        bf CommonLZLiteral
CommonLZAfterLiteral:
        tst r2,r2
        bt CommonLZDone
        mov.b @r7+,r0
        extu.b r0,r5
        mov.b @r7+,r0
        extu.b r0,r0
        shll8 r0
        or r0,r5
        mov r11,r9
        sub r5,r9
        mov r4,r0
        cmp/eq #15,r0
        bf CommonLZMatchReady
        mov.w #255,r5
CommonLZMatchExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r4
        cmp/eq r5,r0
        bt CommonLZMatchExtend
CommonLZMatchReady:
        add #4,r4
        sub r4,r2
CommonLZMatch:
        mov.b @r9+,r0
        mov.b r0,@r11
        add #1,r11
        dt r4
        bf CommonLZMatch
        tst r2,r2
        bf CommonLZContinue
CommonLZDone:
        rts
        mov r8,r9
CommonLZContinue:
        bra CommonLZToken
        nop
        lits

